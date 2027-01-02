"""Download only the tuning videos and their labels from the public copies on Hugging Face (about 0.5 GB for Stage 1).

  python -m sgagent.prepare --stage 1
Reads single files out of the big zips, so nothing else is downloaded. Safe to run again.
"""
import argparse
import io
import json
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import data

HF = "https://huggingface.co/datasets/"
PVSG = {"vidor": "VidOR/vidor_videos.zip", "epic_kitchen": "EpicKitchen/epic_kitchen_videos.zip", "ego4d": "Ego4D/ego4d_videos.zip"}
VIDEO = (".mp4", ".avi", ".mov")


class Remote(io.RawIOBase):
    """A file on the web that can be read in pieces."""

    def __init__(self, url):
        self.url, self.pos = url, 0
        self.size = int(self._get("bytes=0-0")[1])

    def _get(self, span):
        for n in range(6):
            try:
                with urllib.request.urlopen(urllib.request.Request(self.url, headers={"Range": span}), timeout=120) as f:
                    return f.read(), f.headers["Content-Range"].split("/")[1]
            except Exception:
                if n == 5:
                    raise
                time.sleep(2 ** n)

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = offset + (0, self.pos, self.size)[whence]
        return self.pos

    def readinto(self, b):
        if self.pos >= self.size or not len(b):
            return 0
        d = self._get(f"bytes={self.pos}-{min(self.size, self.pos + len(b)) - 1}")[0]
        b[:len(d)] = d
        self.pos += len(d)
        return len(d)


def open_zip(url, buffer=1 << 20):
    return zipfile.ZipFile(io.BufferedReader(Remote(url), buffer))


def save(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".part")
    tmp.write_bytes(content)
    tmp.replace(path)


def fetch(urls, want, workers=4):
    """want: {file name without ending: target path}. Finds each one in the zips and saves it."""
    want = {k: p for k, p in want.items() if not p.is_file()}
    jobs = []
    for u in urls:
        if len(jobs) == len(want):
            break
        for n in open_zip(u).namelist():
            stem, _, end = n.rsplit("/", 1)[-1].rpartition(".")
            if stem in want and ("." + end.lower()) in VIDEO + (".json",):
                jobs.append((u, n, want[stem]))

    def one(j):
        save(j[2], open_zip(j[0], 8 << 20).read(j[1]))
        print(f"  {j[2].name}", flush=True)
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, jobs))
    gone = [str(p) for p in want.values() if not p.is_file()]
    if gone:
        raise SystemExit(f"not found: {gone}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stage", choices=["1", "2"], default="1")
    ap.add_argument("--datasets", default=",".join(data.DATASETS))
    ap.add_argument("--data", default="data/sgagent")
    args = ap.parse_args()
    root = Path(args.data)
    root.mkdir(parents=True, exist_ok=True)
    (root / ".gitignore").write_text("*\n")          # videos never go into git, whichever repo this runs in
    for ds in args.datasets.split(","):
        ids = data.stage_ids(args.stage, ds)
        print(f"{ds}: {len(ids)} videos", flush=True)
        if ds == "pvsg":
            gt = root / "pvsg" / "pvsg.json"
            if not gt.is_file():
                with urllib.request.urlopen(HF + "Jingkang/PVSG/resolve/main/pvsg.json", timeout=300) as f:
                    save(gt, f.read())
            split = json.loads(gt.read_text())["split"]
            for src, z in PVSG.items():
                mine = [i for i in ids if i in split[src]["train"]]
                fetch([HF + "Jingkang/PVSG/resolve/main/" + z], {i: root / ds / "videos" / f"{i}.mp4" for i in mine})
            continue
        base = HF + ("shangxd/vidor" if ds == "vidor" else "shangxd/imagenet-vidvrd") + "/resolve/main/"
        ann = "training-annotation.zip" if ds == "vidor" else "vidvrd-annotations.zip"
        parts = [f"training-video-part{k}.zip" for k in range(1, 9)] if ds == "vidor" else [f"vidvrd-videos-part{k}.zip" for k in (1, 2)]
        stem = {i.rsplit("/", 1)[-1]: data.file_id(i) for i in ids}
        fetch([base + ann], {s: root / ds / "annotations" / f"{f}.json" for s, f in stem.items()})
        fetch([base + p for p in parts], {s: root / ds / "videos" / f"{f}.mp4" for s, f in stem.items()})
    print("done")


if __name__ == "__main__":
    main()
