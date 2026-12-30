# S8: learned frame scorer

Plan and reasons: `notes/harness_plan_v2/S8_frame_scorer_data_and_features.pdf`.

**The model we train** is the *frame scorer*:
- **Input:** features of each second of a video (CLIP, motion, objects, hands, cuts, position).
- **Output:** three scores for each second:
  - "a relation starts or ends here",
  - "a short action is happening here",
  - "an action is happening here".
- **How the agent uses it:** it puts its photos on the high-scoring seconds.
- **What is frozen, not trained:** the feature models (CLIP, optical flow, detectors) and the agent's VLM.

## Step 1: the split (every video gets exactly one role)

```bash
python s8/build_splits.py --pvsg_json "datasets/PVSG dataset.json" --dev80 tools/harness/dev80_videos.json \
    --vidor_ann data/vidor/annotation --vidvrd_ann data/vidvrd/annotations \
    --epic_dir data/epic-kitchens-100-annotations --svg2_index data/svg2/train_index.csv \
    --svg2test data/svg2/svg2test_ids.csv --out s8_out/splits
CUDA_VISIBLE_DEVICES=1 python s8/dedup.py --manifest s8_out/splits/manifest.csv \
    --root pvsg=datasets --root vidor=data/vidor/video --root vidvrd=data/vidvrd/videos \
    --root epic=data/EPIC-KITCHENS --root svg2=data/svg2/videos --root svg2test=data/svg2test/videos \
    --cache s8_out/dedup_cache
```

`build_splits.py` applies the overlap rules by video id:
- PVSG's third-person videos are removed from every VidOR split.
- PVSG's EPIC videos are removed, and so is every EPIC video of the people in dev80 or PVSG val.
- SVG2test's videos are removed from SVG2 train.
- The tuning slices and the agent's fixed test subsets are picked here, with a fixed seed.

It also records **which VidOR split each PVSG video came from** (`found_in`).

`dedup.py` then finds overlaps that names do not show:
- **How:** CLIP features of 3 photos per video, compared across roles.
- **What it removes:** the training or tuning copy; a test video is never removed.

Output: `manifest_final.csv` (dataset, video_id, role, reason, agent_tune, agent_test), `lists.json`, `summary.md`, `duplicates.csv`.

| Role | Used for |
|---|---|
| `s8_train` | training the frame scorer |
| `tune` | every decision: S8 features and model; Aditi's agent runs where `agent_tune=1` |
| `test` | once, at the very end; the agent's fixed test subset is `agent_test=1` |
| `removed` | overlap (reason given) |
| `not_used` | outside the plan |

Test (no GPU, no downloads): `python s8/tests/test_splits.py` (synthetic ids), or with real PVSG ids:
`python s8/tests/test_splits.py <pvsg train run dir> <pvsg val run dir> <dev80_videos.json>`.
