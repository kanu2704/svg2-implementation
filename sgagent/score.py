"""Scoring, the same rules as Aditi's evaluator: a predicted relation is right when its three words match and
tIoU >= 0.5, one prediction per true relation, as many pairs as possible.
strict: the same words. lenient: her word judge calls them the same or close (her prompt, run through our model code)."""
import importlib
import sys
import types
from pathlib import Path

from .data import clip, norm


def length(spans):
    return sum(b - a for a, b in spans)


def tiou(a, b):
    """Of two merged span lists."""
    inter = sum(max(0.0, min(x[1], y[1]) - max(x[0], y[0])) for x in a for y in b)
    union = length(a) + length(b) - inter
    return inter / union if union > 0 else 0.0


def is_short(kind, spans):
    """Short action: its longest piece lasts 1 to 4 seconds."""
    return kind == "action" and 1 - 1e-3 <= max(b - a for a, b in spans) <= 4 + 1e-3


def rows(result, record, vocab):
    """(true, predicted) relations as [subject word, predicate, object word, spans, short, subject id, object id]."""
    win, obj = record["labelled"], record["objects"]
    gt = [[norm(obj[s]), norm(p), norm(obj[o]), clip(sp, win), is_short(vocab.kind(p), sp), s, o] for s, p, o, sp in record["relations"]]
    names = result["graph"]["objects"]
    pred = [[norm(names[r["subject"]]), norm(r["predicate"]), norm(names[r["object"]]), clip(r["spans"], win),
             is_short(r["kind"], r["spans"]), r["subject"], r["object"]] for r in result["graph"]["relations"]]
    return gt, [p for p in pred if p[3]]             # a prediction only outside the labelled windows is not scored


def same_words(g, p, judge=None):
    if judge is None:
        return g[:3] == p[:3]
    return all(a == b or judge.get((kind, a, b), "mismatch") != "mismatch"
               for kind, a, b in zip(("object", "predicate", "object"), g[:3], p[:3]))


def match(gt, pred, judge=None, limit=0.5):
    """{true index: predicted index}, as many pairs as possible."""
    near = [[j for _, j in sorted(((tiou(g[3], p[3]), j) for j, p in enumerate(pred) if same_words(g, p, judge)
                                   and tiou(g[3], p[3]) >= limit), reverse=True)] for g in gt]
    owner = {}

    def give(i, tried):
        for j in near[i]:
            if j not in tried:
                tried.add(j)
                if j not in owner or give(owner[j], tried):
                    owner[j] = i
                    return True
        return False
    for i in range(len(gt)):
        give(i, set())
    return {i: j for j, i in owner.items()}


def counts(gt, pred, pairs):
    """[true, predicted, right] for all relations, then [true, found, predicted, right] for short actions."""
    back = {j for j in pairs.values()}
    return [len(gt), len(pred), len(pairs),
            sum(g[4] for g in gt), sum(gt[i][4] for i in pairs), sum(p[4] for p in pred), sum(pred[j][4] for j in back)]


def rates(c):
    """Percentages from summed counts."""
    div = lambda a, b: 100 * a / b if b else 0.0  # noqa: E731
    f1 = lambda p, r: 2 * p * r / (p + r) if p + r else 0.0  # noqa: E731
    p, r, sr, sp = div(c[2], c[1]), div(c[2], c[0]), div(c[4], c[3]), div(c[6], c[5])
    return {"precision": p, "recall": r, "f1": f1(p, r), "short_recall": sr, "short_precision": sp, "short_f1": f1(sp, sr)}


class WordJudge:
    """Aditi's build_semantic_alignment (evaluate_scenegraph.py), unchanged; only the model call goes through ours."""

    def __init__(self, model, aditi_repo, cache):
        names = ("config", "videoseek", "videoseek.interpretability_log", "videoseek.scenegraph_agent", "videoseek.tools",
                 "videoseek.tools.scenegraph_tools", "videoseek.utils")
        saved = {n: sys.modules.get(n) for n in names}
        nothing = lambda *a, **k: None  # noqa: E731

        def call(messages, **_):
            return model.ask(messages[0]["content"], messages[1]["content"] + "\n\nRespond with valid raw JSON only.", [], {"kind": "judge"})
        for n in names:
            sys.modules[n] = types.ModuleType(n)
        sys.modules["config"].general_config = {}
        for a in ("JUDGE_PROMPT_VERSION", "append_log_errors", "build_video_info", "safe_write_json", "sanitize_config_for_log"):
            setattr(sys.modules["videoseek.interpretability_log"], a, nothing)
        sys.modules["videoseek.scenegraph_agent"].SceneGraphAgent = object
        for a in ("to_pvsg_graph", "repair_and_parse_scenegraph_json"):
            setattr(sys.modules["videoseek.tools.scenegraph_tools"], a, nothing)
        sys.modules["videoseek.utils"].call_llm_api = call
        sys.modules["videoseek.utils"].get_message_content = lambda r: r["text"]
        sys.path.insert(0, str(Path(aditi_repo).resolve()))
        try:
            self.code = importlib.import_module("evaluate_scenegraph")
        finally:                                     # the stand-ins were only needed for the import
            sys.path.pop(0)
            for n, m in saved.items():
                sys.modules.pop(n, None)
                if m is not None:
                    sys.modules[n] = m
        self.cache, self.name = Path(cache), model.settings["model"]

    def __call__(self, gt, pred):
        def graph(rs):
            return {"objects": [], "relationships": [{"subject": r[0], "predicate": r[1], "object": r[2], "segments": r[3]} for r in rs]}
        return self.code.build_semantic_alignment(graph(pred), graph(gt), {"model_name": self.name, "api_base": None}, cache_path=self.cache)
