#!/usr/bin/env python3
"""Build the S8 split: every video of every dataset gets exactly ONE role.

Roles
  s8_train  : used to train the frame scorer
  tune      : used for every decision (S8 features/model, and Aditi's agent runs: agent_tune=1)
  test      : final test, used once at the very end (agent_test=1 = the agent's fixed test subset)
  removed   : dropped because of an overlap (the reason is written next to it)
  not_used  : exists in the dataset but is not part of the plan (for example EPIC val, rest of SVG2)

Overlap rules (all in code below, all logged in manifest.csv):
  R1 PVSG: train minus dev80 -> s8_train; dev80 -> tune; val -> test.
  R2 PVSG's third-person videos ARE VidOR videos ("0018_3057666738" = VidOR "0018/3057666738"):
     removed from every VidOR split (train, tuning slice, val).
  R3 VidOR: train minus R2 -> fixed tuning slice (seeded) + s8_train; val minus R2 -> test,
     with a fixed random agent test subset chosen here, before anything runs.
  R4 VidVRD: train -> fixed tuning slice + s8_train; test -> test.
  R5 EPIC-KITCHENS-100: remove PVSG's EPIC videos, AND every video of the people (participant ids)
     who appear in dev80 or PVSG val (same person = same kitchen). EPIC val is not used.
  R6 SVG2: remove SVG2test videos from the SVG2 training pool; sample the SA-V / PE-Video subsets
     (seeded); a tuning slice for S8 only (machine-made labels: never used to judge the agent).
  R7 Every (dataset, video) has exactly one role; tuning and test never touch training.
Unknown overlaps (for example videos shared under other names) are caught afterwards by
s8/dedup.py (near-duplicate check on CLIP features), which removes the training/tuning copy.

Inputs are the datasets' own annotation files (any can be left out; that dataset is skipped):
  --pvsg_json   PVSG dataset.json                 (split -> {vidor, epic_kitchen, ego4d} -> {train, val})
  --dev80       dev80_videos.json                 (Aditi's repo: tools/harness/dev80_videos.json)
  --vidor_ann   VidOR annotation root             (training/<folder>/<id>.json, validation/<folder>/<id>.json)
  --vidvrd_ann  VidVRD annotation root            (train/<id>.json, test/<id>.json)
  --epic_dir    EPIC-KITCHENS-100 annotations     (EPIC_100_train.csv, EPIC_100_validation.csv)
  --svg2_index  SVG2 train list (CSV: video_id,source[,sav_id]; source = sa-v or pvd)
  --svg2test    SVG2test list  (CSV: video_id[,sav_id]); sav_id = the SA-V id when known

Example:
  python s8/build_splits.py --pvsg_json "datasets/PVSG dataset.json" --dev80 tools/harness/dev80_videos.json \
      --vidor_ann data/vidor/annotation --vidvrd_ann data/vidvrd/annotations \
      --epic_dir data/epic-kitchens-100-annotations --svg2_index data/svg2/train_index.csv \
      --svg2test data/svg2/svg2test_ids.csv --out s8_out/splits
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROLES = ("s8_train", "tune", "test", "removed", "not_used")


class Manifest:
    def __init__(self):
        self.rows = {}  # (dataset, video_id) -> dict

    def set(self, dataset, video_id, role, reason="", agent_tune=False, agent_test=False, **extra):
        assert role in ROLES, role
        key = (dataset, str(video_id))
        if key in self.rows:
            old = self.rows[key]
            # a removal always wins; anything else means a bug in the rules (R7)
            if role == "removed" and old["role"] != "removed":
                pass
            elif old["role"] == "removed":
                return
            else:
                raise ValueError(f"{key} would get two roles: {old['role']} and {role}")
        row = {"dataset": dataset, "video_id": str(video_id), "role": role, "reason": reason,
               "agent_tune": int(bool(agent_tune)), "agent_test": int(bool(agent_test))}
        row.update({k: ("" if v is None else v) for k, v in extra.items()})
        self.rows[key] = row

    def role(self, dataset, video_id):
        r = self.rows.get((dataset, str(video_id)))
        return r["role"] if r else None

    def write(self, out: Path):
        out.mkdir(parents=True, exist_ok=True)
        cols = ["dataset", "video_id", "role", "reason", "agent_tune", "agent_test", "source", "participant", "found_in"]
        with open(out / "manifest.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            for k in sorted(self.rows):
                w.writerow({c: self.rows[k].get(c, "") for c in cols})
        lists = defaultdict(list)
        for (ds, vid), r in sorted(self.rows.items()):
            lists[f"{ds}.{r['role']}"].append(vid)
            if r["agent_tune"]:
                lists[f"{ds}.agent_tune"].append(vid)
            if r["agent_test"]:
                lists[f"{ds}.agent_test"].append(vid)
        (out / "lists.json").write_text(json.dumps(lists, indent=1))
        return out / "manifest.csv"

    def summary(self):
        c = Counter((r["dataset"], r["role"]) for r in self.rows.values())
        at = Counter(r["dataset"] for r in self.rows.values() if r["agent_tune"])
        ae = Counter(r["dataset"] for r in self.rows.values() if r["agent_test"])
        reasons = Counter((r["dataset"], r["reason"]) for r in self.rows.values() if r["role"] == "removed")
        ds_all = sorted({d for d, _ in c})
        lines = ["| dataset | s8_train | tune (agent) | test (agent) | removed | not_used |", "|---|---|---|---|---|---|"]
        for d in ds_all:
            lines.append(f"| {d} | {c[(d, 's8_train')]} | {c[(d, 'tune')]} ({at[d]}) | {c[(d, 'test')]} ({ae[d]}) | "
                         f"{c[(d, 'removed')]} | {c[(d, 'not_used')]} |")
        lines.append("")
        lines.append("Removed, by reason:")
        for (d, why), n in sorted(reasons.items()):
            lines.append(f"- {d}: {n} x {why}")
        return "\n".join(lines)


def seeded(items, seed, salt):
    items = sorted(items)
    random.Random(f"{seed}:{salt}").shuffle(items)
    return items


# ---------------------------------------------------------------- PVSG (R1)
def add_pvsg(m: Manifest, pvsg_json: Path, dev80_json: Path):
    gt = json.loads(Path(pvsg_json).read_text(encoding="utf-8"))
    dev = json.loads(Path(dev80_json).read_text(encoding="utf-8"))
    dev_ids = {v for ids in dev["videos"].values() for v in ids}
    pv = {"train": {}, "val": {}}
    for src, splits in gt.get("split", {}).items():
        for sp in ("train", "val"):
            for v in splits.get(sp, []) or []:
                pv[sp][v] = src
    missing = dev_ids - set(pv["train"])
    if missing:
        raise SystemExit(f"dev80 videos not in PVSG train: {sorted(missing)[:5]}")
    for v, src in pv["train"].items():
        if v in dev_ids:
            m.set("pvsg", v, "tune", "dev80", agent_tune=True, source=src)
        else:
            m.set("pvsg", v, "s8_train", "", source=src)
    for v, src in pv["val"].items():
        m.set("pvsg", v, "test", "PVSG val", agent_test=True, source=src)
    return pv, dev_ids


def pvsg_vidor_ids(pv):
    """PVSG '0018_3057666738' -> VidOR '0018/3057666738'."""
    out = {}
    for sp in ("train", "val"):
        for v, src in pv[sp].items():
            if src == "vidor":
                mm = re.fullmatch(r"(\d{4})_(\d+)", v)
                if mm:
                    out[f"{mm.group(1)}/{mm.group(2)}"] = (v, sp)
    return out


def epic_people(pv, dev_ids):
    """Participants (P01 ...) of PVSG's EPIC videos that are in dev80 or PVSG val."""
    people = set()
    for sp in ("train", "val"):
        for v, src in pv[sp].items():
            if src == "epic_kitchen" and (sp == "val" or v in dev_ids):
                people.add(v.split("_")[0])
    return people


# ---------------------------------------------------------------- VidOR (R2, R3)
def vidor_ids(ann_root: Path, split_dir: str):
    d = Path(ann_root) / split_dir
    return sorted(f"{p.parent.name}/{p.stem}" for p in d.glob("*/*.json"))


def add_vidor(m, ann_root, pvsg_vidor, seed, n_tune, n_agent_tune, n_agent_test):
    found = {}
    for split_dir, role in (("training", "train"), ("validation", "val")):
        ids = vidor_ids(ann_root, split_dir)
        if not ids:
            print(f"warning: no VidOR {split_dir} annotations under {ann_root}", file=sys.stderr)
        keep = []
        for vid in ids:
            if vid in pvsg_vidor:
                pv_id, pv_split = pvsg_vidor[vid]
                found[pv_id] = f"vidor_{role}"
                m.set("vidor", vid, "removed", f"is PVSG {pv_split} video {pv_id}", found_in=f"vidor_{role}")
            else:
                keep.append(vid)
        if role == "train":
            order = seeded(keep, seed, "vidor_tune")
            tune, train = order[:n_tune], order[n_tune:]
            agent = set(seeded(tune, seed, "vidor_agent_tune")[:n_agent_tune])
            for v in tune:
                m.set("vidor", v, "tune", "held out of VidOR train", agent_tune=v in agent)
            for v in train:
                m.set("vidor", v, "s8_train")
        else:
            agent = set(seeded(keep, seed, "vidor_agent_test")[:n_agent_test])
            for v in keep:
                m.set("vidor", v, "test", "VidOR val", agent_test=v in agent)
    return found


# ---------------------------------------------------------------- VidVRD (R4)
def add_vidvrd(m, ann_root, seed, n_tune, n_agent_tune):
    train = sorted(p.stem for p in (Path(ann_root) / "train").glob("*.json"))
    test = sorted(p.stem for p in (Path(ann_root) / "test").glob("*.json"))
    if not train and not test:
        print(f"warning: no VidVRD annotations under {ann_root}", file=sys.stderr)
    order = seeded(train, seed, "vidvrd_tune")
    tune, rest = order[:n_tune], order[n_tune:]
    agent = set(seeded(tune, seed, "vidvrd_agent_tune")[:n_agent_tune])
    for v in tune:
        m.set("vidvrd", v, "tune", "held out of VidVRD train", agent_tune=v in agent)
    for v in rest:
        m.set("vidvrd", v, "s8_train")
    for v in test:
        m.set("vidvrd", v, "test", "VidVRD test", agent_test=True)


# ---------------------------------------------------------------- EPIC (R5)
def epic_videos(csv_path: Path):
    vids = {}
    if not Path(csv_path).is_file():
        return vids
    with open(csv_path, newline="") as f:
        for row in csv.DictReader(f):
            vids[row["video_id"]] = row.get("participant_id") or row["video_id"].split("_")[0]
    return vids


def add_epic(m, epic_dir, pvsg_epic_ids, blocked_people):
    train = epic_videos(Path(epic_dir) / "EPIC_100_train.csv")
    val = epic_videos(Path(epic_dir) / "EPIC_100_validation.csv")
    if not train:
        print(f"warning: no EPIC_100_train.csv under {epic_dir}", file=sys.stderr)
    for split, vids, default_role in (("train", train, "s8_train"), ("val", val, "not_used")):
        for v, person in sorted(vids.items()):
            if v in pvsg_epic_ids:
                m.set("epic", v, "removed", "is a PVSG video", participant=person, found_in=f"epic_{split}")
            elif person in blocked_people:
                m.set("epic", v, "removed", "same person as a dev80 / PVSG-val video", participant=person,
                      found_in=f"epic_{split}")
            else:
                m.set("epic", v, default_role, "" if default_role == "s8_train" else "EPIC val (not in plan)",
                      participant=person)


# ---------------------------------------------------------------- SVG2 (R6)
def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def add_svg2(m, index_csv, svg2test_csv, seed, n_sav, n_pvd, n_tune):
    test_rows = read_rows(svg2test_csv) if svg2test_csv else []
    test_ids = {r["video_id"] for r in test_rows}
    test_sav = {r.get("sav_id") for r in test_rows if r.get("sav_id")}
    for v in sorted(test_ids):
        m.set("svg2test", v, "test", "SVG2test", agent_test=True)
    if not index_csv:
        return
    rows = read_rows(index_csv)
    pool = {"sa-v": [], "pvd": []}
    for r in rows:
        v, src = r["video_id"], (r.get("source") or "").lower()
        sav = r.get("sav_id") or (v if src == "sa-v" else "")
        if v in test_ids or (sav and sav in test_sav):
            m.set("svg2", v, "removed", "is an SVG2test video", source=src)
        elif src in pool:
            pool[src].append(v)
    chosen = seeded(pool["sa-v"], seed, "svg2_sav")[:n_sav] + seeded(pool["pvd"], seed, "svg2_pvd")[:n_pvd]
    order = seeded(chosen, seed, "svg2_tune")
    tune, train = set(order[:n_tune]), set(order[n_tune:])
    for src, vids in pool.items():
        for v in vids:
            if v in tune:
                m.set("svg2", v, "tune", "held out of the SVG2 subset (S8 only)", source=src)
            elif v in train:
                m.set("svg2", v, "s8_train", "", source=src)
            else:
                m.set("svg2", v, "not_used", "outside the sampled subset", source=src)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pvsg_json", required=True)
    ap.add_argument("--dev80", required=True)
    ap.add_argument("--vidor_ann")
    ap.add_argument("--vidvrd_ann")
    ap.add_argument("--epic_dir")
    ap.add_argument("--svg2_index")
    ap.add_argument("--svg2test")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--vidor_tune", type=int, default=300)
    ap.add_argument("--vidor_agent_tune", type=int, default=40)
    ap.add_argument("--vidor_agent_test", type=int, default=200)
    ap.add_argument("--vidvrd_tune", type=int, default=100)
    ap.add_argument("--vidvrd_agent_tune", type=int, default=40)
    ap.add_argument("--svg2_sav", type=int, default=10000)
    ap.add_argument("--svg2_pvd", type=int, default=10000)
    ap.add_argument("--svg2_tune", type=int, default=500)
    a = ap.parse_args(argv)

    m = Manifest()
    pv, dev_ids = add_pvsg(m, a.pvsg_json, a.dev80)
    report = {"seed": a.seed}
    pvsg_vidor = pvsg_vidor_ids(pv)
    if a.vidor_ann:
        found = add_vidor(m, a.vidor_ann, pvsg_vidor, a.seed, a.vidor_tune, a.vidor_agent_tune, a.vidor_agent_test)
        # answer the open question: which VidOR split each PVSG video comes from
        for v, where in found.items():
            m.rows[("pvsg", v)]["found_in"] = where
        report["pvsg_vidor_found_in"] = Counter(found.values())
        report["pvsg_vidor_not_found"] = sorted(set(x for x, _ in pvsg_vidor.values()) - set(found))
    if a.vidvrd_ann:
        add_vidvrd(m, a.vidvrd_ann, a.seed, a.vidvrd_tune, a.vidvrd_agent_tune)
    people = epic_people(pv, dev_ids)
    report["epic_blocked_people"] = sorted(people)
    if a.epic_dir:
        pvsg_epic = {v for sp in ("train", "val") for v, src in pv[sp].items() if src == "epic_kitchen"}
        add_epic(m, a.epic_dir, pvsg_epic, people)
    if a.svg2_index or a.svg2test:
        add_svg2(m, a.svg2_index, a.svg2test, a.seed, a.svg2_sav, a.svg2_pvd, a.svg2_tune)

    out = Path(a.out)
    m.write(out)
    s = m.summary()
    report = {k: (dict(v) if isinstance(v, Counter) else v) for k, v in report.items()}
    (out / "summary.md").write_text(s + "\n\n```\n" + json.dumps(report, indent=1) + "\n```\n")
    (out / "report.json").write_text(json.dumps(report, indent=1))
    print(s)
    print(json.dumps(report, indent=1))
    print(f"wrote {out}/manifest.csv, lists.json, summary.md. Next: python s8/dedup.py --manifest {out}/manifest.csv ...")
    return m


if __name__ == "__main__":
    main()
