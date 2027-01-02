# Patches for Aditi's repo: new branch `claude/harness-v5`

Repo: Adeti1705/SceneGraphGeneration-ReActFramework. Both patches go on top of `claude/harness-v2` (`9e44827`, already on GitHub).

| Patch | What |
|---|---|
| `0003-harness-v5.patch` | **Version 5** (`--base_v5`): no secretary call, no time rule, overview 8 photos, direction line in the answer prompt (S5 as prompt only), honest focus, never-seen-together check. S4 with the new rules. Photo choice from score files (`--frame_select scores`) for S7 and S8. Action P/R/F1 + spatial recall in `compare_runs.py`. VidOR/VidVRD converter. Any `--split` name. Run script `scripts/run_harness_v5.sh`. Runbook `docs/HARNESS_RUNBOOK.md` |
| `0005-dedup-opencv.patch` | **Fix, on top of the pushed branch:** the near-duplicate check now reads videos with OpenCV (decord is not installed on the server, so before this fix it compared nothing) |
| `0006-features-early-stop.patch` | **Fix, after 0005:** `scipy` added to the S8 install line (OWLv2 needs it); a feature shard now stops when its first 3 videos fail with the same error, and the progress line counts failed videos |
| `0007-svg2test-final-and-overview-test.patch` | **After 0006:** SVG2test added to the final agent test (open vocabulary, `datasets/svg2test_gt.json`); S8 reads SVG2test labels from that file; `--overview_frames 6` and run steps `v5_ov6`, `compare5_overview` for the version 5 overview test |
| `0008-version7-informed-agent-pilot40.patch` | **After 0007: version 7, the informed agent** (`--v7`, folder `videoseek/v7/`): code keeps a change map, a notebook and a budget; ONE call per look sees the frames and decides the next look; code builds the graph (rules 1-3). 40-video pilot list `scripts/v7_pilot40.txt`; run steps `setup7`, `v7`, `compare7`, `report7`, `publish7`; `tools/v7/steps_report.py` writes every step of every video to `results/v7_pilot40/`; `tests/test_v7.py` (no API calls) |
| `0009-v7-results-every-3rd-video.patch` | **After 0008 (already on `claude/harness-v5` as `30522c2`):** the full record (steps.md, every prompt, question, reply and notebook) for every 3rd pilot video plus 1155 and 1011 (16 videos); only the score files for the other 24; `publish7` pushes them |
| `0010-v7-plain-half-way-rule.patch` | **After 0009 (already on GitHub as `1fa8f60`):** action spans back to the plain half-way rule (no 3 s limit); the limit stays as an option `--v7_action_cap`, off |
| `0011-v7-1-labelled-peaks-timestamps-grader.patch` | **After the V7 pilot results (`25f9a46`): version 7.1** (`--v7 --v7_1`): peaks labelled against the notebook before each look, exact timestamps, an agentic grader call before each look (`--v7_no_grader` for the ablation); run steps `v71`, `v71_nograder`, `compare71`, `report71`, `publish71`; `tests/test_v71.py`. Explained in `notes/harness_plan_v2/Version7_1_explained.pdf` |
| `0004-s8-frame-scorer.patch` | New folder **`s8_frame_scorer/`**: splits, near-duplicates, labels, sharded features, staged training (weights at 50% and 100% of each dataset), checks, photo tests, score files for Aditi. Run script `s8_frame_scorer/run_s8.sh`, `s8_frame_scorer/README.md` |

Tested here: both apply cleanly on `9e44827` and give exactly the tested code. All three test suites pass:
- `python -m tests.test_harness_smoke` (no API calls);
- `python s8_frame_scorer/tests/test_s8.py` (needs torch);
- `python s8_frame_scorer/tests/test_splits.py`.

## Push (on your Mac, in your clone of Aditi's repo)

    cd <your clone of SceneGraphGeneration-ReActFramework>
    git status                      # must be clean; if not, commit or stash first
    git fetch origin
    git checkout -b claude/harness-v5 origin/claude/harness-v2
    git log --oneline -1            # must show 9e44827 Harness v2: ...
    B=https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v5
    curl -fsSL -o /tmp/0003-harness-v5.patch "$B/0003-harness-v5.patch"
    curl -fsSL -o /tmp/0004-s8-frame-scorer.patch "$B/0004-s8-frame-scorer.patch"
    git am /tmp/0003-harness-v5.patch /tmp/0004-s8-frame-scorer.patch
    git log --oneline -3            # the two new commits on top of 9e44827
    git push -u origin claude/harness-v5

- If `git checkout -b` says the branch exists, use `git checkout claude/harness-v5`, then `git reset --hard origin/claude/harness-v2` (this only resets your local copy of that branch).
- If `git am` stops with an error, run `git am --abort` and send the message.
- Nothing changes on `claude/harness-v2` or `main`.
- The old `0002-harness-v4.patch` (in `patches/harness-v2/`) must **not** be pushed: version 5 replaces it.

## Fixes 0005 and 0006 (after 0003 and 0004 are pushed)

On your Mac, in the same repo folder:

    git checkout claude/harness-v5
    git pull
    B=https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v5
    curl -fsSL -o /tmp/0005-dedup-opencv.patch "$B/0005-dedup-opencv.patch"
    curl -fsSL -o /tmp/0006-features-early-stop.patch "$B/0006-features-early-stop.patch"
    git am /tmp/0005-dedup-opencv.patch /tmp/0006-features-early-stop.patch
    git push

Then on research2: `cd /media/nas_mount/kanupriya/sgg && git pull`.

## Patch 0007 (after 0006)

On your Mac, in the same repo folder:

    git checkout claude/harness-v5
    git pull
    curl -fsSL -o /tmp/0007.patch "https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v5/0007-svg2test-final-and-overview-test.patch"
    git am /tmp/0007.patch
    git push

On research2, only after the S8 queue says ALL DONE: `cd /media/nas_mount/kanupriya/sgg && git pull`.

## Patch 0008: version 7 (after 0007)

Tested here: applies cleanly on `07b5e63` (0007, the current `claude/harness-v5`); `python -m tests.test_v7` and
`python -m tests.test_harness_smoke` pass (no API calls).

On your Mac, in the same repo folder:

    git checkout claude/harness-v5
    git pull
    git log --oneline -1            # must show 07b5e63 SVG2test in the final test; ...
    curl -fsSL -o /tmp/0008.patch "https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v5/0008-version7-informed-agent-pilot40.patch"
    git am /tmp/0008.patch
    git log --oneline -2            # the version 7 commit on top of 07b5e63
    git push

Then the run (on the machine that runs the agent, in the repo folder; Aditi's setup):

    git checkout claude/harness-v5 && git pull
    bash scripts/run_harness_v5.sh setup7                 # tests, no API calls
    bash scripts/run_harness_v5.sh v7 compare7 report7    # 40 videos: run, score, compare, write results/v7_pilot40
    bash scripts/run_harness_v5.sh publish7               # commit + push results/v7_pilot40 to GitHub

If the model refuses many images in one call, run with fewer per call (delete `output/dev7/v7` first):
`V7_MAX=24 bash scripts/run_harness_v5.sh v7 compare7 report7`.

## Patch 0009 (after 0008, which is already on GitHub as `30522c2`)

Tested here on top of `30522c2`: `python -m tests.test_v7` and `python -m tests.test_harness_smoke` pass.

On your Mac, in the same repo folder:

    git checkout claude/harness-v5
    git pull
    git log --oneline -1            # must show 30522c2 Version 7, the informed agent ...
    curl -fsSL -o /tmp/0009.patch "https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v5/0009-v7-results-every-3rd-video.patch"
    git am /tmp/0009.patch
    git push

(To let Claude push to Aditi's repo directly next time, Aditi installs the Claude GitHub App on her repo from
https://claude.ai/connect-github.)

## Patch 0010 (after 0009, which is already on GitHub as `1fa8f60`)

Tested here on top of `1fa8f60`: `python -m tests.test_v7` and `python -m tests.test_harness_smoke` pass.

On your Mac, in the same repo folder:

    git checkout claude/harness-v5
    git pull
    git log --oneline -1            # must show 1fa8f60 Version 7 results: full record ...
    curl -fsSL -o /tmp/0010.patch "https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v5/0010-v7-plain-half-way-rule.patch"
    git am /tmp/0010.patch
    git push

## Patch 0011: version 7.1 (after `25f9a46`, the V7 pilot results)

Tested here on top of `25f9a46`: applies cleanly and gives exactly the tested code; `python -m tests.test_v71`,
`python -m tests.test_v7` and `python -m tests.test_harness_smoke` pass (no API calls).

On your Mac, in your clone of Aditi's repo:

    git checkout claude/harness-v5
    git pull
    git log --oneline -1            # must show 25f9a46 Version 7 pilot results: 40 dev80 videos ...
    curl -fsSL -o /tmp/0011.patch "https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v5/0011-v7-1-labelled-peaks-timestamps-grader.patch"
    git am /tmp/0011.patch
    curl -fsSL -o /tmp/0012.patch "https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v5/0012-v7-1-object-to-object-states.patch"
    git am /tmp/0012.patch          # 0012: V7.1 also asks for object-to-object states
    git push

Then Aditi runs (results go straight to GitHub):

    git checkout claude/harness-v5 && git pull
    bash scripts/run_harness_v5.sh setup7
    bash scripts/run_harness_v5.sh v71 compare71 report71 publish71
    bash scripts/run_harness_v5.sh v71_nograder         # optional: the ablation without the grader
