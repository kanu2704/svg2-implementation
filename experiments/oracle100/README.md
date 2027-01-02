# Oracle comparison on 100 PVSG training videos (no model calls)

**Question:** if the model read every frame perfectly, which way of choosing frames gives the best scene graph?
**Answer:** nothing clearly beat evenly spaced frames at 16, 32 or 48 frames, so even frames are the default of `sgagent/`.

- 100 PVSG *train* videos outside dev80 and val (60 VidOR, 20 EPIC, 20 Ego4D; `videos100.json`), 1,091 relations, 227 short actions (longest piece 1-4 s).
- The real version 7.1 notebook code builds the spans (`lib/notebook.py`, frozen copy). Every method gets exactly the same number of frames.
- Labels are in `gt100.json`, the three change signals (pixel, CLIP, optical flow; one value per second) in `sig/`.

| File | What it gives |
|---|---|
| `results/f1_by_method.txt` | F1 (all relations / short actions) per method, difference from even frames with a 95% range over videos |
| `results/peak_to_edge.txt` | share of true action edges with a peak within 1 s, against random times |
| `results/perfect_signal.txt` | the same test when the peaks sit exactly on the true action edges; also F1 by video length |
| `results/per_relation.json` | every relation: action, short, seen, right |

```bash
pip install numpy
python3 oracle.py 16,32,48 | tee results/f1_by_method.txt
python3 peak_to_edge.py    | tee results/peak_to_edge.txt
python3 perfect.py         | tee results/perfect_signal.txt
```

`get_videos.py` and `make_signals.py` are only needed to rebuild `sig/` (they need the videos, opencv, onnxruntime and
`clip.onnx` = `Xenova/clip-vit-base-patch32/onnx/vision_model.onnx`).

**Limits:** perfect reading, so it shows the ceiling of a frame choice, not what a real model will score.
The 3/4 rows are a sensitivity check: 3/4 of the frames even instead of 1/2.
