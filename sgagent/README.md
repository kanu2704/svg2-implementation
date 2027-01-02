# sgagent: even frames + notebook + double-check

1. **Frames:** evenly spaced over the video; the number depends on its length.
2. **Read:** the model sees 16 frames per call, in time order, and lists every relation in every frame.
3. **Notebook:** code marks each relation in each frame as ✓ (seen), ✗ (not there) or ? (cannot tell). A piece is a run of ✓ with no ✗ inside; it reaches half-way to the next ✗. No fixed number of seconds anywhere.
4. **Double-check:** wherever a relation turns on or off, both frames are asked about once more. If the two answers disagree, the mark becomes `?`.

| Method | What it is |
|---|---|
| `base` | steps 1-3 |
| `double_check` | steps 1-4, **the method** |
| `change_map` | steps 1-3, but half of the frames go 0.5 s before/after moments where the picture changes; only for the ablation table |

All three look at the same number of different frames. `double_check` shows part of them a second time (up to twice the images; the report lists it).

| Frames by video length | | | |
|---|---|---|---|
| PVSG | up to 60 s: 32 | up to 120 s: 48 | longer: 64 |
| VidOR, VidVRD | up to 15 s: 8 | up to 30 s: 16 | longer: 24 |

Change them in `frames.py` (`BUDGET`).

## Run Stage 1 (40 videos)

Run everything from the top folder of this repo. Aditi's repo is expected next to it
(`../scenegraphgeneration-reactframework`; otherwise add `--aditi_repo <folder>`). It is used for `agy` and the word judge.

```bash
pip install numpy opencv-python-headless
```
```bash
python -m sgagent.prepare --stage 1
```
Gemini Hydrogen:
```bash
python -m sgagent.ping --model agy/gemini-4-hydrogen-low
```
```bash
python -m sgagent.run --stage 1 --model agy/gemini-4-hydrogen-low --judge agy/gemini-helium-low
```
Qwen3.8-27B, on any server that speaks the OpenAI chat format (set the address and, if it needs one, the key first):
```bash
export QWEN_BASE_URL=http://localhost:8000/v1
```
```bash
python -m sgagent.ping --model Qwen/Qwen3.8-27B
```
```bash
python -m sgagent.run --stage 1 --model Qwen/Qwen3.8-27B --judge agy/gemini-helium-low
```
Or hosted by Hugging Face (needs a token with "inference providers" permission; `:deepinfra` fixes the host, so every call runs on the same copy of the model):
```bash
export QWEN_BASE_URL=https://router.huggingface.co/v1
```
```bash
read -s QWEN_API_KEY && export QWEN_API_KEY
```
```bash
python -m sgagent.ping --model Qwen/Qwen3.8-27B:deepinfra
```
```bash
python -m sgagent.run --stage 1 --model Qwen/Qwen3.8-27B:deepinfra --judge agy/gemini-helium-low
```
Your own GPU server for it:
```bash
vllm serve Qwen/Qwen3.8-27B --max-model-len 65536 --limit-mm-per-prompt '{"image": 16}'
```

Try-out with 1 video per dataset: add `--limit 1`. One switch only: `--methods base`. Only the strict score: leave out `--judge`.
Without any model: `--model sim` (perfect reader) or `--model sim:0.3:0.03` (misses 30%, invents 3%).
Stop and restart at any time: finished videos and calls are kept. After changing the code, use a new `--out` folder.

## What you get: `runs/sgagent/<model>/stage1/`

- `report.md`: per dataset, F1 / precision / recall / short-action F1 with the difference to `base` and its 95% range; the perfect-reading ceiling; why relations were missed (frame choice, model, times, changed IDs, other word) and why predictions did not count; whether the double-check's doubts were justified.
- `<method>/<dataset>/<video>.md`: one readable page per video: frames, entities, the ✓✗? timeline before and after the check, every true relation with its reason.
- `<method>/<dataset>/<video>.json`: everything, with every prompt and raw reply.

## Labelling guide and comparing two runs

`--guide on` (default) adds a few lines on how each dataset is labelled (`prompts.GUIDE`), measured on training videos outside our tuning videos; `--guide off` is the first Stage 1 run.
Results go to a folder ending in `_guide`, so the two never mix. Compare them video by video:
```bash
python -m sgagent.compare runs/sgagent/agy_gemini-4-hydrogen-low/stage1 runs/sgagent/agy_gemini-4-hydrogen-low_guide/stage1
```
In the paper: say that the guide exists, and give it to every method that is compared.

## All versions on the 80 PVSG tuning videos

```bash
python -m sgagent.versions --aditi_repo ../scenegraphgeneration-reactframework --ours runs/sgagent/agy_gemini-4-hydrogen-low/stage2
```
Strict and lenient F1, precision, recall at three time limits, short actions, actions, states, objects, for every earlier version and ours. No model calls.

## Good to know

- **No test video can be reached:** `splits.json` holds tuning videos only. VidOR and VidVRD are the 40 + 40 of Aditi's `build_splits.py` (seed 0). The PVSG Stage 1 videos leave out the 40 used to design version 7.
- **Each dataset keeps its own words** (`vocab/`). VidVRD has no official state/action split; ours is written in its file.
- **VidVRD training videos are labelled only in some 30-frame windows**, so they are scored only inside those, and short actions are not reported.
- PVSG labels use 8 relation words that are missing from its own word list (for example "climbing"); they are not shown to the model. Stage 1 has one such relation.
- `double_check` reads some frames twice. A reviewer may ask for `base` with the same number of images; Stage 2 should include that.

Tests (no model calls): `python -m pytest sgagent/tests -q`
