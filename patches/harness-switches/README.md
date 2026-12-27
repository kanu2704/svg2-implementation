# Patches for Aditi's repo: branch `claude/harness-switches`

Commits on top of `301dfbf` (Adeti1705/SceneGraphGeneration-ReActFramework): 0001-0002 code, 0003 the 80-video dev set.
Plan: `notes/harness_plan/harness_plan.pdf`. Inside the patches: `docs/HARNESS_RUNBOOK.md`.

Apply (in Aditi's repo, on branch `claude/harness-switches` created from `301dfbf`):
    git am /path/to/svg2-implementation/patches/harness-switches/*.patch
    git push -u origin claude/harness-switches
Then check: `python -m tests.test_harness_smoke` must end with ALL SMOKE TESTS PASSED.

If 0001-0002 are already applied, apply only the new one:
    git am /path/to/svg2-implementation/patches/harness-switches/0003-*.patch
