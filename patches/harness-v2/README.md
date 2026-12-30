# Patches for Aditi's repo: branch `claude/harness-v2`

**Superseded (30 Dec): use `patches/harness-v5/` (new branch `claude/harness-v5`). Do NOT push 0002 below:**
version 4 was replaced by version 5 before it was run. 0001 is already on GitHub (`9e44827`).

Adeti1705/SceneGraphGeneration-ReActFramework. The explainer of every version and result:
`notes/harness_plan_v2/Scene_graph_agent_versions_explained.pdf` (here).
How to run: `docs/HARNESS_RUNBOOK.md` inside the patches, and `notes/harness_plan_v2/HARNESS_V2_HOW_TO_RUN.pdf` here.

| Patch | On top of | What |
|---|---|---|
| `0001-harness-v2.patch` | `claude/harness-switches` (`1011a8f`) | version 3 (`--base_v2`), switches S1-S10, replay tool, run script. Already pushed (`9e44827`). |
| `0002-harness-v4.patch` | `claude/harness-v2` (`9e44827`) | version 4 (`--base_v4`): no per-reply extraction call, frame-gap time rule (no fixed 2 s), honest focus; S9 as time-based skim photos; F1 + flip-test keep rule. Version 3 stays as it was. |

Apply 0002 and push (in your clone of Aditi's repo):

    git fetch origin
    git checkout claude/harness-v2
    git pull
    curl -fsSL -o /tmp/harness-v4.patch https://raw.githubusercontent.com/kanu2704/svg2-implementation/claude/traser-implementation-guide-xlshit/patches/harness-v2/0002-harness-v4.patch
    git am /tmp/harness-v4.patch
    git push origin claude/harness-v2

Check: `python -m tests.test_harness_smoke` must end with ALL SMOKE TESTS PASSED (no API calls).
Tested here: 0002 applies cleanly on `9e44827` and gives exactly the tested code.
If `git am` stops with an error, run `git am --abort` and send the message.
