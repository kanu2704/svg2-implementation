"""Add the interpretability video set as a new split to a copy of the PVSG dataset JSON, so Aditi's runner can
run exactly those videos with `--split interp40` (no change to her code).

    python -m tools.agent_interp.make_interp_split \
        --gt_file "<Aditi repo>/datasets/PVSG dataset.json" \
        --videos results/agent_interp/interp40/videos.json \
        --out "<Aditi repo>/datasets/PVSG interp.json"

The copy is identical except for split[<source>]["interp40"]. Use it as --gt_file for running AND for scoring.
"""
import argparse
import json


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gt_file", required=True)
    ap.add_argument("--videos", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    gt = json.load(open(a.gt_file, encoding="utf-8"))
    sel = json.load(open(a.videos, encoding="utf-8"))
    name = sel["name"]
    for src, ids in sel["videos"].items():
        known = set(gt["split"][src].get(sel["from_split"], []))
        missing = [i for i in ids if i not in known]
        if missing:
            raise SystemExit(f"{src}: {len(missing)} video(s) not in the {sel['from_split']} split: {missing[:3]}")
        gt["split"][src][name] = ids
        print(f"{src}: {len(ids)} videos in split '{name}'")
    json.dump(gt, open(a.out, "w", encoding="utf-8"))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
