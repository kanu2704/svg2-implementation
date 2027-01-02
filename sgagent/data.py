"""Datasets: every video becomes one record, each dataset keeps its own word lists (vocab/<dataset>.json).

Record: {"dataset", "id", "duration", "objects": {id: category}, "relations": [(sub, predicate, obj, [[start, end], ...])],
         "labelled": None or [[start, end], ...]}          times in seconds
"labelled" is only set for VidVRD training videos: people labelled only some 30-frame windows of them, so a
prediction outside those windows is neither right nor wrong and is not scored.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATASETS = ("vidor", "vidvrd", "pvsg")


def norm(word) -> str:
    return re.sub(r"[_\-\s]+", " ", str(word or "")).strip().lower()


def merge(spans):
    out = []
    for a, b in sorted((float(a), float(b)) for a, b in spans if b > a):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def clip(spans, windows):
    """The parts of spans inside windows (everything when windows is None)."""
    if windows is None:
        return merge(spans)
    return merge([max(a, c), min(b, d)] for a, b in spans for c, d in windows if min(b, d) > max(a, c))


class Vocab:
    def __init__(self, dataset):
        v = json.loads((HERE / "vocab" / f"{dataset}.json").read_text())
        self.dataset, self.objects, self.states, self.actions = dataset, v["objects"], v["states"], v["actions"]
        self._pred = {norm(p): p for p in self.states + self.actions}
        self._obj = {norm(o): o for o in self.objects}
        self._states = set(self.states)

    def predicate(self, word):
        """(the dataset's own spelling, True), or (the word as given, False) when it is not in the list."""
        w = norm(word)
        return (self._pred[w], True) if w in self._pred else (w, False)

    def category(self, word):
        w = norm(word)
        return (self._obj[w], True) if w in self._obj else (w, False)

    def kind(self, predicate):
        return "state" if self.predicate(predicate)[0] in self._states else "action"


def stage_ids(stage, dataset):
    return json.loads((HERE / "splits.json").read_text())["stages"][str(stage)][dataset]


def file_id(video_id):
    return video_id.replace("/", "_")          # VidOR "0001/2401075277" -> "0001_2401075277"


def _pvsg(root, ids):
    gt = {d["video_id"]: d for d in json.loads((root / "pvsg" / "pvsg.json").read_text())["data"]}
    for i in ids:
        d = gt[i]
        fps = float(d["meta"]["fps"])
        rel = {}
        for s, o, p, spans in d["relations"]:  # PVSG end frames are inclusive
            rel.setdefault((s, norm(p), o), []).extend([a / fps, (b + 1) / fps] for a, b in spans)
        yield i, d["meta"]["num_frames"] / fps, {o["object_id"]: o["category"] for o in d["objects"]}, rel, None


def _vid(dataset, root, ids):
    for i in ids:
        d = json.loads((root / dataset / "annotations" / f"{file_id(i)}.json").read_text())
        fps, rel = float(d["fps"]), {}
        for r in d["relation_instances"]:      # VidOR / VidVRD end frames are exclusive
            rel.setdefault((r["subject_tid"], r["predicate"], r["object_tid"]), []).append(
                [r["begin_fid"] / fps, r["end_fid"] / fps])
        windows = merge(x for spans in rel.values() for x in spans) if dataset == "vidvrd" else None
        yield i, d["frame_count"] / fps, {o["tid"]: o["category"] for o in d["subject/objects"]}, rel, windows


def load(dataset, data_dir, stage):
    root, ids = Path(data_dir), stage_ids(stage, dataset)
    rows = _pvsg(root, ids) if dataset == "pvsg" else _vid(dataset, root, ids)
    return [{"dataset": dataset, "id": i, "duration": dur, "objects": obj, "labelled": win,
             "relations": [(s, p, o, merge(sp)) for (s, p, o), sp in rel.items() if merge(sp)]}
            for i, dur, obj, rel, win in rows]


def video_path(data_dir, record):
    return Path(data_dir) / record["dataset"] / "videos" / f"{file_id(record['id'])}.mp4"
