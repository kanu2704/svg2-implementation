"""Compare two finished runs on the videos both have.   python -m sgagent.compare <old run folder> <new run folder> [method]"""
import json
import sys
from pathlib import Path

import numpy as np

from .run import difference
from .score import rates


def main(old, new, method="double_check"):
    a, b = (json.loads((Path(p) / "per_video.json").read_text()) for p in (old, new))
    print(f"{method}: old = {old}, new = {new}\n\n| dataset | videos | words | score | old | new | difference [95% range] |\n|---|---|---|---|---|---|---|")
    for ds in ("vidor", "vidvrd", "pvsg"):
        keys = [k for k in a if k in b and k.startswith(ds + " ") and k.endswith(" " + method)]
        for kind in ("strict", "lenient"):
            if not keys or any(kind not in x[k] for x in (a, b) for k in keys):
                continue
            x, y = ([t[k][kind] for k in keys] for t in (a, b))
            for s in ("f1", "precision", "recall") + (("short_f1",) if ds != "vidvrd" else ()):
                print(f"| {ds} | {len(keys)} | {kind} | {s} | {rates(np.sum(x, 0))[s]:.1f} | {rates(np.sum(y, 0))[s]:.1f} | {difference(x, y, s)} |")


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
