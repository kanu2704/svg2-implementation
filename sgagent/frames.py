"""Which frames to look at: the budget by video length, even frames, and the change map (ablation only)."""
import base64

import cv2
import numpy as np

FRAMES_PER_LOOK = 16
MAX_FRAMES = 64                # 4 looks x 16 frames
# (up to this many seconds, frames)
BUDGET = {
    "pvsg": [(60, 32), (120, 48), (float("inf"), 64)],
    "vidor": [(15, 8), (30, 16), (float("inf"), 24)],
    "vidvrd": [(15, 8), (30, 16), (float("inf"), 24)],
}


def budget(dataset, duration):
    return min(MAX_FRAMES, next(n for limit, n in BUDGET[dataset] if duration <= limit))


class Video:
    def __init__(self, path, max_side=768):
        cap = cv2.VideoCapture(str(path))
        self.path, self.max_side = str(path), max_side
        self.fps = cap.get(cv2.CAP_PROP_FPS) or 0
        self.n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        cap.release()
        if self.n < 1 or self.fps <= 0:
            raise ValueError(f"cannot read video {path}")
        self.duration = self.n / self.fps
        self.last = (self.n - 1) / self.fps

    def read(self, times, size=None):
        """The frames at these times, read in one forward pass. Fails loudly if one is unreadable."""
        want = sorted({min(self.n - 1, max(0, round(t * self.fps))) for t in times})
        cap, out, i, last = cv2.VideoCapture(self.path), {}, 0, None
        for k in want:
            while i <= k and cap.grab():
                i += 1
                if i == k + 1:
                    ok, last = cap.retrieve()
                    if ok:
                        out[k] = cv2.resize(last, size, interpolation=cv2.INTER_AREA) if size else last
        cap.release()
        missing = [k for k in want if k not in out]
        # Some files promise a few more frames than they hold: use the last real one for those only.
        if missing and (not out or self.n - min(missing) > max(5, self.fps)):
            raise ValueError(f"{self.path}: frames {missing[:5]} of {self.n} are unreadable")
        for k in missing:
            out[k] = out[max(x for x in out if x < k)]
        return [out[min(self.n - 1, max(0, round(t * self.fps)))] for t in times]

    def jpegs(self, times):
        """Base64 JPEGs, longest side max_side, with the time written on a strip above the picture."""
        out = []
        for t, f in zip(times, self.read(times)):
            h, w = f.shape[:2]
            s = min(1.0, self.max_side / max(h, w))
            f = cv2.resize(f, (max(2, round(w * s)), max(2, round(h * s))), interpolation=cv2.INTER_AREA)
            f = cv2.copyMakeBorder(f, 28, 0, 0, 0, cv2.BORDER_CONSTANT, value=(0, 0, 0))
            cv2.putText(f, f"t = {t:.2f} s", (6, 21), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 2, cv2.LINE_AA)
            out.append(base64.b64encode(cv2.imencode(".jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 88])[1]).decode())
        return out


def even(last, n):
    return [round(float(t), 2) for t in np.linspace(0, last, n)]


def change_peaks(video):
    """Change map without a model: one small picture per second, change = distance to its neighbours,
    peaks = local maxima above mean + 0.5 standard deviations, strongest first, at least 2 s apart."""
    times = np.arange(0, video.last + 1e-6, 1.0)
    if len(times) < 3:
        return []
    x = []
    for f in video.read(times, (32, 32)):
        g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (16, 16), interpolation=cv2.INTER_AREA).astype(float).ravel() / 255
        hist = np.concatenate([np.histogram(f[..., c], 8, (0, 255))[0] for c in range(3)]) / (3 * 32 * 32)
        v = np.concatenate([g - g.mean(), 4 * hist])
        x.append(v / max(np.linalg.norm(v), 1e-8))
    x = np.array(x)
    sim = np.r_[1.0, (x[1:] * x[:-1]).sum(1), 1.0]
    busy = 1 - (sim[:-1] + sim[1:]) / 2
    limit, n = busy.mean() + 0.5 * busy.std(), len(busy)
    top = [(busy[i], times[i]) for i in range(n) if busy[i] > limit
           and (i == 0 or busy[i] >= busy[i - 1]) and (i == n - 1 or busy[i] >= busy[i + 1])]
    out = []
    for _, t in sorted(top, reverse=True):
        if all(abs(t - u) >= 2 for u in out):
            out.append(float(t))
    return out


def with_peaks(last, n, peaks):
    """Half the frames even, then 0.5 s before and after each peak, then the widest gaps. Always n frames,
    unless the video is too short to hold n different ones."""
    times = even(last, max(2, n // 2))
    for p in peaks:
        for t in (p - 0.5, p + 0.5):
            if len(times) < n and 0 <= t <= last and all(abs(t - u) >= 0.25 for u in times):
                times.append(round(t, 2))
    while len(times) < n:
        xs = sorted(times)
        gap, a = max((b - a, a) for a, b in zip(xs, xs[1:]))
        if gap < 0.05:
            break
        times.append(round(a + gap / 2, 2))
    return sorted(times)
