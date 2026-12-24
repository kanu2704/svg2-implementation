"""Shared loading and matching for the agent interpretability tests (tests 1-5).

Works on the output folders of Aditi's VideoSeek scene-graph agent
(github.com/Adeti1705/SceneGraphGeneration-ReActFramework): one folder per run, one sub-folder per video with

    trajectory.json            every step: thought, action {function, parameters}, observation
    scenegraph_raw.json        final answer: objects [{object_id, category}], relations_seconds [[s, o, pred, spans]]
    relation_diagnostics.json  the human relations of the video, in seconds
    semantic_alignment.json    the judge's verdict for every (kind, human label, predicted label) pair
    error.txt                  only when the answer step failed

and, once the new logging is in (see README.md, "Logging the tests need"), per step:

    frame_times      seconds of the frames the tool really sent (otherwise estimated from the window)
    reply_triplets   the tool reply turned into [subject, predicate, object, start, end] (otherwise word matching)
    catalog_after    the entity-anchored catalog after this step

Everything here reads files only: no model calls.
"""
import collections
import json
import random
import re
from dataclasses import dataclass, field
from pathlib import Path

# --------------------------------------------------------------------------- matching levels
# The judge puts every (human, predicted) label pair in one of five classes. A level says which classes count.
LEVELS = {
    "strict": set(),                                                   # exact text only
    "middle": {"identical", "synonym", "hypernym/hyponym"},            # no "semantic overlap"
    "paper": {"identical", "synonym", "hypernym/hyponym", "semantic overlap"},  # SVG2 paper: all but mismatch
}
DEFAULT_LEVEL = "middle"
THRESHOLDS = (0.1, 0.3, 0.5)

# PVSG "stuff" classes (background regions). Everything else in PVSG is a "thing".
PVSG_STUFF = {"ceiling", "floor", "grass", "ground", "rock", "sand", "sky", "snow", "tree", "wall", "water"}
# Position / support predicates; everything else counts as an action.
SPATIAL = {"on", "in", "beside", "next to", "in front of", "behind", "above", "below", "under", "over",
           "sitting on", "standing on", "lying on", "leaning on", "near", "inside", "attached to", "hanging from"}


def norm_label(text):
    """Lowercase, single spaces, and drop what the VLM adds to a name: instance numbers ("Adult 1", "cup_2",
    "child #3"), a description in brackets ("adult (camera wearer)") and markdown ("**cup**")."""
    t = re.sub(r"\([^)]*\)|\[[^\]]*\]|[*`]", " ", str(text or ""))
    t = re.sub(r"[_\s]+", " ", t).strip().lower()
    return re.sub(r"\s*(#\s*)?\d+$", "", t).strip() or t


def norm_pred(text):
    return re.sub(r"[_\-\s]+", " ", str(text or "")).strip().lower()


class Matcher:
    """Label matching at one level, from the judge's saved verdicts. A pair the judge never saw is a mismatch."""

    def __init__(self, alignment, level=DEFAULT_LEVEL):
        self.level = level
        self.ok_classes = LEVELS[level]
        self.alignment = alignment
        self.unjudged = 0

    def cls(self, kind, gt, pred):
        gt, pred = (norm_pred if kind == "predicate" else norm_label)(gt), (norm_pred if kind == "predicate" else norm_label)(pred)
        if gt == pred:
            return "identical"
        c = self.alignment.get((kind, gt, pred))
        if c is None:
            self.unjudged += 1
            return "mismatch"
        return c

    def ok(self, kind, gt, pred):
        gt_n = (norm_pred if kind == "predicate" else norm_label)(gt)
        pred_n = (norm_pred if kind == "predicate" else norm_label)(pred)
        if gt_n == pred_n:
            return True
        return self.cls(kind, gt, pred) in self.ok_classes


# --------------------------------------------------------------------------- time
def merge_spans(spans):
    out = []
    for a, b in sorted((float(a), float(b)) for a, b in spans if a is not None and b is not None and float(b) > float(a)):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def tiou(s1, s2):
    A, B = merge_spans(s1), merge_spans(s2)
    inter = sum(max(0.0, min(ea, eb) - max(sa, sb)) for sa, ea in A for sb, eb in B)
    union = sum(e - s for s, e in A) + sum(e - s for s, e in B) - inter
    return inter / union if union > 0 else 0.0


def triplet_time_ok(spans, t, pad=1.0):
    """Does a logged reply triplet [s, p, o, start, end] fall in the relation's time? Missing times, or the
    [0, 0] the overview writes when it gives no time, count as 'any time'. A single moment [x, x] is
    widened by `pad` seconds, since a frame stands for the time around it."""
    if len(t) < 5 or t[3] is None or t[4] is None:
        return True
    a, b = float(t[3]), float(t[4])
    if a == 0.0 and b == 0.0:
        return True
    if b - a < 2 * pad:
        a, b = a - pad, b + pad
    return overlaps(spans, [[a, b]])


def overlaps(s1, s2):
    return any(min(ea, eb) > max(sa, sb) for sa, ea in merge_spans(s1) for sb, eb in merge_spans(s2))


def span_length(spans):
    return sum(e - s for s, e in merge_spans(spans))


def inside(t, spans):
    return any(a <= t <= b for a, b in spans)


# --------------------------------------------------------------------------- frames (estimate when not logged)
def estimate_frame_times(tool, params, duration):
    """Same rules as videoseek/tools/scenegraph_tools.py for multi-image models (frame_sampling_factor 1)."""
    def lin(s, e, n):
        return [s + (e - s) * i / (n - 1) for i in range(n)] if n > 1 else [s]
    if tool == "overview":
        return lin(0.0, duration, 6 if duration > 15.0 else 4)
    s = float(params.get("start_time", 0.0) or 0.0)
    e = float(params.get("end_time", duration) or duration)
    s = min(max(s, 0.0), duration)
    e = min(max(e, s), duration)
    if tool == "skim":
        L = e - s
        return lin(s, e, 4 if L <= 6 else 6 if L <= 12 else 8)
    if tool == "focus":
        e = min(e, s + 4.0)                     # the tool silently cuts focus windows to 4 s
        L = e - s
        return lin(s, e, 4 if L <= 1.5 else 6 if L <= 3 else 8)
    return []


# --------------------------------------------------------------------------- one video
@dataclass
class Step:
    index: int
    tool: str
    params: dict
    thought: str
    reply: str
    frame_times: list
    frames_estimated: bool
    reply_triplets: list = None          # [[s, p, o, start, end], ...] when logged
    catalog_after: list = None           # [{"object_id", "category"}, ...] when logged
    requested_window: tuple = None
    used_window: tuple = None
    model_calls: list = None             # [{"purpose", "model", "tokens_in", ...}] when logged
    catalog_update_input_chars: int = None


@dataclass
class Video:
    run: str
    key: str                              # e.g. "vidor/0001_4164158586"
    source: str
    duration: float
    answered: bool                        # final answer has at least one relation
    failed_answer: bool                   # error.txt present (answer step crashed)
    pred_objects: dict                    # id -> label
    pred_relations: list                  # [(subj_label, pred, obj_label, spans, subj_id, obj_id)]
    gt_relations: list                    # [{"subject","predicate","object","spans"}]
    gt_object_labels: list                # labels, with repeats when instances are known
    gt_objects_are_instances: bool
    alignment: dict
    steps: list = field(default_factory=list)

    def matcher(self, level=DEFAULT_LEVEL):
        return Matcher(self.alignment, level)

    def tool_steps(self):
        return [s for s in self.steps if s.tool in ("overview", "skim", "focus")]


def _load_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return default


def load_gt_file(path):
    """Optional: a PVSG-format ground-truth file (pvsg.json / svg2test_gt.json) for object instances.
    Returns {video_id: [object labels, one per instance]}."""
    data = _load_json(path, {})
    out = {}
    for rec in data.get("data", []):
        out[str(rec.get("video_id"))] = [norm_label(o.get("category")) for o in rec.get("objects", [])]
    return out


def load_video(run_name, run_dir, vdir, gt_objects=None):
    vdir = Path(vdir)
    key = str(vdir.relative_to(run_dir))
    parts = Path(key).parts
    source = parts[0] if len(parts) > 1 else Path(run_dir).name
    graph = _load_json(vdir / "scenegraph_raw.json", {}) or {}
    traj = _load_json(vdir / "trajectory.json", {}) or {}
    diag = _load_json(vdir / "relation_diagnostics.json", []) or []
    align_rows = _load_json(vdir / "semantic_alignment.json", []) or []

    alignment = {}
    for r in align_rows if isinstance(align_rows, list) else []:
        kind = r.get("element_type")
        f = norm_pred if kind == "predicate" else norm_label
        alignment[(kind, f(r.get("ground_truth")), f(r.get("prediction")))] = str(r.get("class", "mismatch")).lower()

    duration = float((graph.get("meta") or {}).get("duration") or 0.0)
    steps_raw = traj.get("steps", []) or []
    if not duration:   # crashed video: take the furthest point any tool asked for
        duration = max([float((s.get("action") or {}).get("parameters", {}).get("end_time", 0) or 0) for s in steps_raw] + [1.0])

    objs = {o.get("object_id"): norm_label(o.get("category")) for o in graph.get("objects", []) if isinstance(o, dict)}
    rels = []
    for r in graph.get("relations_seconds", []) or []:
        if isinstance(r, (list, tuple)) and len(r) >= 4:
            s, o, p, sp = r[:4]
            rels.append((objs.get(s, norm_label(s)), norm_pred(p), objs.get(o, norm_label(o)), sp, s, o))

    gts = [d["ground_truth"] for d in diag if isinstance(d, dict) and "ground_truth" in d]
    for g in gts:
        g["subject"], g["object"], g["predicate"] = norm_label(g["subject"]), norm_label(g["object"]), norm_pred(g["predicate"])

    vid_id = Path(key).name
    if gt_objects and vid_id in gt_objects:
        gt_obj_labels, inst = gt_objects[vid_id], True
    else:   # kinds only: every human object label the judge was asked about
        gt_obj_labels = sorted({k[1] for k in alignment if k[0] == "object"} |
                               {g["subject"] for g in gts} | {g["object"] for g in gts})
        inst = False

    steps = []
    for i, s in enumerate(steps_raw):
        a = s.get("action") or {}
        tool = a.get("function", "")
        params = a.get("parameters", {}) or {}
        logged = s.get("frame_times")
        ft = [float(t) for t in logged] if logged else estimate_frame_times(tool, params, duration)
        if s.get("requested_window"):          # logged by the agent (Dec 2026 logging)
            req = tuple(s["requested_window"])
        else:
            req = (params.get("start_time"), params.get("end_time")) if tool in ("skim", "focus") else None
        if s.get("used_window") and tool in ("skim", "focus"):
            used = tuple(s["used_window"])
        else:
            used = (ft[0], ft[-1]) if ft and tool in ("skim", "focus") else None
        steps.append(Step(index=i + 1, tool=tool, params=params, thought=str(s.get("thought", "")),
                          reply=str(s.get("observation", "")), frame_times=ft, frames_estimated=not logged,
                          reply_triplets=s.get("reply_triplets"), catalog_after=s.get("catalog_after"),
                          requested_window=req, used_window=used, model_calls=s.get("model_calls"),
                          catalog_update_input_chars=s.get("catalog_update_input_chars")))

    return Video(run=run_name, key=key, source=source, duration=duration,
                 answered=bool(rels), failed_answer=(vdir / "error.txt").exists(),
                 pred_objects=objs, pred_relations=rels, gt_relations=gts,
                 gt_object_labels=gt_obj_labels, gt_objects_are_instances=inst,
                 alignment=alignment, steps=steps)


def load_run(run_dir, name=None, gt_file=None):
    """All videos of one run folder (any depth). A video folder is one that holds trajectory.json."""
    run_dir = Path(run_dir)
    gt_objects = load_gt_file(gt_file) if gt_file else None
    name = name or run_dir.name
    vids = []
    for t in sorted(run_dir.rglob("trajectory.json")):
        vids.append(load_video(name, run_dir, t.parent, gt_objects))
    return vids


def parse_run_args(values):
    """'Ctrl=path' (or just 'path') -> list of (name, path). Several paths with the same name = several seeds."""
    out = []
    for v in values:
        name, _, path = v.partition("=") if "=" in v else (Path(v).name, "", v)
        out.append((name, path))
    return out


def load_runs(run_args, gt_file=None):
    """{name: [videos of seed 1 + seed 2 + ...]} with video keys suffixed by #seed when a name repeats."""
    runs = collections.OrderedDict()
    seeds = collections.Counter()
    for name, path in parse_run_args(run_args):
        vids = load_run(path, name, gt_file)
        seeds[name] += 1
        if seeds[name] > 1:
            for v in vids:
                v.key = f"{v.key}#{seeds[name]}"
        runs.setdefault(name, []).extend(vids)
    return runs


# --------------------------------------------------------------------------- reply text helpers (fallback)
def mentions(text, words):
    text = text.lower()
    return any(re.search(r"\b" + re.escape(w) + r"(s|es)?\b", text) for w in words if w)


def label_words(video, gt_label, matcher):
    """Words that stand for a human label in this video: the label itself + predicted labels the judge accepts."""
    return {gt_label} | {p for p in set(video.pred_objects.values()) if matcher.ok("object", gt_label, p)}


# --------------------------------------------------------------------------- one-to-one matching + scores
def max_matching(adjacency, n_left):
    owner = {}

    def assign(i, seen):
        for j in adjacency.get(i, []):
            if j in seen:
                continue
            seen.add(j)
            if j not in owner or assign(owner[j], seen):
                owner[j] = i
                return True
        return False

    return sum(assign(i, set()) for i in range(n_left))


def relation_scores(video, level=DEFAULT_LEVEL, threshold=0.5):
    """Triplet recall / precision for one video (subject, predicate, object all match + tIoU), one-to-one."""
    m = video.matcher(level)
    adj = {}
    for gi, g in enumerate(video.gt_relations):
        adj[gi] = [pi for pi, (s, p, o, sp, *_) in enumerate(video.pred_relations)
                   if m.ok("object", g["subject"], s) and m.ok("predicate", g["predicate"], p)
                   and m.ok("object", g["object"], o) and tiou(g["spans"], sp) >= threshold]
    hit = max_matching(adj, len(video.gt_relations))
    rec = hit / len(video.gt_relations) if video.gt_relations else 0.0
    prec = hit / len(video.pred_relations) if video.pred_relations else 0.0
    return rec, prec


def object_scores(video, level=DEFAULT_LEVEL):
    m = video.matcher(level)
    preds = list(video.pred_objects.values())
    adj = {gi: [pi for pi, p in enumerate(preds) if m.ok("object", g, p)] for gi, g in enumerate(video.gt_object_labels)}
    hit = max_matching(adj, len(video.gt_object_labels))
    return (hit / len(video.gt_object_labels) if video.gt_object_labels else 0.0,
            hit / len(preds) if preds else 0.0)


# --------------------------------------------------------------------------- statistics
def bootstrap_share(groups, predicate, n=1000, seed=0):
    """groups: list of per-video lists of items. Share of items where predicate holds, with a 95% CI from
    resampling videos."""
    rng = random.Random(seed)
    flat = [x for g in groups for x in g]
    if not flat:
        return 0.0, 0.0, 0.0
    point = sum(map(predicate, flat)) / len(flat)
    vals = []
    for _ in range(n):
        sample = [groups[rng.randrange(len(groups))] for _ in groups]
        items = [x for g in sample for x in g]
        if items:
            vals.append(sum(map(predicate, items)) / len(items))
    vals.sort()
    return point, vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals)) - 1]


def paired_bootstrap_diff(a, b, n=1000, seed=0):
    """a, b: {video: value}. Mean of (b - a) over shared videos with a 95% CI."""
    keys = sorted(set(a) & set(b))
    if not keys:
        return 0.0, 0.0, 0.0, 0
    d = [b[k] - a[k] for k in keys]
    rng = random.Random(seed)
    vals = sorted(sum(d[rng.randrange(len(d))] for _ in d) / len(d) for _ in range(n))
    return sum(d) / len(d), vals[int(0.025 * n)], vals[int(0.975 * n) - 1], len(keys)


def pct(x):
    return f"{100 * x:.0f}%"


def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def write_csv(path, rows, fields):
    import csv
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
