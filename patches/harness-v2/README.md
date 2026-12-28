# Patch for Aditi's repo: branch `claude/harness-v2`

One commit on top of `claude/harness-switches` (`1011a8f`) in Adeti1705/SceneGraphGeneration-ReActFramework.
It is a NEW branch: `claude/harness-switches` (the Exp 1 code) and `main` stay as they are.
Plan: `docs/HARNESS_V2_PLAN.md` inside the patch (also `notes/harness_plan_v2/` here, with a PDF).
How to run: `docs/HARNESS_RUNBOOK.md` and `scripts/run_harness_v2.sh` inside the patch.

Apply and push (in your clone of Aditi's repo):

    git fetch origin
    git checkout -b claude/harness-v2 origin/claude/harness-switches
    curl -fsSL -o /tmp/harness-v2.patch https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v2/0001-harness-v2.patch
    git am /tmp/harness-v2.patch
    git push -u origin claude/harness-v2

Check: `python -m tests.test_harness_smoke` must end with ALL SMOKE TESTS PASSED (no API calls).
Tested here: the patch applies cleanly on `1011a8f` and gives exactly the tested code.
