"""The two prompts. Word lists come from the dataset; nothing else differs between datasets."""

LOOK = """You read frames of one video and report exactly what each frame shows. Code turns your reports into a scene graph: which relations (subject, predicate, object) hold, and when.

Rules
- Report EVERY frame you are shown, with its time t exactly as labelled.
- For each frame list "visible" (IDs you can see), and "relations": every relation that holds in THAT frame. If both things are visible and you do not list a relation, code takes it as NOT happening in that frame. So list it again in every frame where it holds.
- If you cannot judge a relation in a frame (hidden, blurred), put it under "unclear".
- Give each person, animal and thing that takes part in a relation an ID (E1, E2, ...) in "new_entities", with its category and a few words on its looks. Keep the same ID for the same one in all frames; reuse the IDs you are given.
- Put the one acting, or the one being placed, first: ["E1", "{example}", "E2"].
- Use only the words in the lists below, spelled the same way.
- Do not guess beyond the picture.

Object categories: {objects}
States (where things are, often long): {states}
Actions (what someone does, often short): {actions}

Reply with one JSON object and nothing else:
{{"new_entities": [{{"id": "E1", "category": "...", "looks": "..."}}],
 "frames": [{{"t": 1.25, "visible": ["E1", "E2"], "relations": [["E1", "{example}", "E2"]], "unclear": []}}]}}"""

CHECK = """You check single frames of one video. For each frame you get a few relations. Say for each one whether it holds in THAT frame, from that picture alone. Yes and no are equally likely; do not assume the frames agree with each other.

Reply with one JSON object and nothing else, with every frame and every question:
{"frames": [{"t": 1.25, "yes": ["R1"], "no": ["R2"], "unclear": []}]}"""

REPAIR = "Your last reply was not one complete JSON object. Send the same content again as one valid JSON object and nothing else.\n\nYour last reply:\n"


def look_system(vocab):
    return LOOK.format(objects=", ".join(vocab.objects), states=", ".join(vocab.states),
                       actions=", ".join(vocab.actions), example=vocab.actions[0])


def look_user(n, total, times, notebook_text):
    return (f"Part {n} of {total} of the video, {len(times)} frames in time order.\n\n{notebook_text}\n\n"
            f"Frame times: {', '.join(f'{t:.2f}' for t in times)}")


def check_user(entities, questions, rid):
    """questions: {time: [relation]}, rid: relation -> "R1"."""
    used = {e for ks in questions.values() for k in ks for e in (k[0], k[2])}
    who = "\n".join(f"{e} = {v['category']} ({v['looks']})" for e, v in entities.items() if e in used)
    rels = {rid[k]: k for ks in questions.values() for k in ks}
    return (f"{who}\n\nRelations:\n" + "\n".join(f"{r}: {' '.join(k)}" for r, k in sorted(rels.items(), key=lambda x: int(x[0][1:])))
            + "\n\nQuestions:\n" + "\n".join(f"t = {t:.2f}: {', '.join(rid[k] for k in ks)}" for t, ks in questions.items()))
