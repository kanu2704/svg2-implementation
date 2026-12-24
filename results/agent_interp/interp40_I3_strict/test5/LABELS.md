# Label list

- `never_planned`: The agent never planned to look at that time (no tool call covers it).
- `too_coarse`: A tool covered the time, but with too few frames / too wide a window to see it.
- `wrong_query`: A tool looked there, but the query asked about something else.
- `seen_then_ignored`: A tool reply describes the relation (or both objects together), but later steps / the answer ignore it.
- `answered_early`: The agent answered while steps were left and parts of the video were unchecked.
- `renamed_or_merged`: The object was seen but given another name, or merged with another object / ID.
- `tool_mismatch`: The tool did not do what the agent thought (e.g. focus window silently cut to 4 s, wrong frames).
- `answer_step_broke`: The answer step dropped the relation or broke the output (bad JSON, empty graph).
- `vlm_wrong`: The VLM reply is wrong about the video (missed or misdescribed it when it should have seen it).
- `label_doubt`: The human label itself looks wrong or unclear.
- `other`: None of the above (say what in the note).

Watch the video at the relation's time, then read cases.jsonl for that case_id.
