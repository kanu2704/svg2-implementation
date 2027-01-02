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

# How the annotators of each dataset label. Measured on training videos that are NOT among our tuning videos
# (share of pairs labelled in both directions, words per pair, combined words, relations per video).
GUIDE = {
    "vidor": """How this dataset is labelled
- Judge every pair of listed people, animals and things that are near each other or interact.
- Give the position of BOTH: when E1 is next_to E2, also list E2 next_to E1; when E1 is in_front_of E2, also say where E2 is relative to E1.
- An action does not replace the position. List both, for example ride and above, or hold and next_to.
- "watch" counts too: list it when someone clearly looks at another.""",
    "vidvrd": """How this dataset is labelled
- Positions are almost always joined with what the subject is doing: stand_left, walk_behind, sit_right, move_front, stop_left, fly_with. Use the plain words (left, right, front, behind, above, beneath) only when no joined word in the list fits.
- "stop_" words are for vehicles and other things that stand still.
- Judge every pair in BOTH directions: when E1 is stand_left of E2, also say how E2 is placed relative to E1.
- A pair often has two words at once, for example stand_left and stand_behind, or larger and taller. List all that fit.""",
    "pvsg": """How this dataset is labelled
- Only the main relations are labelled, about 10 in a whole video. Most of them are about a person or an animal: what they hold, touch, use, open, look at, and what they sit, stand, walk or lie on.
- Give ONE word per pair, the most exact one, in one direction only.
- Between two things without a person, list only what matters to what is going on (a candle on a cake, a plate on the table in use). Skip the other things standing around in the room.
- Do register the ground or furniture people are on (floor, grass, mat, chair, sofa), and each copy of a thing that is used (two books = two IDs).""",
}

CHECK = """You check single frames of one video. For each frame you get a few relations. Say for each one whether it holds in THAT frame, from that picture alone. Yes and no are equally likely; do not assume the frames agree with each other.

Reply with one JSON object and nothing else, with every frame and every question:
{"frames": [{"t": 1.25, "yes": ["R1"], "no": ["R2"], "unclear": []}]}"""

REPAIR = "Your last reply was not one complete JSON object. Send the same content again as one valid JSON object and nothing else.\n\nYour last reply:\n"


def look_system(vocab, guide=False):
    text = LOOK.format(objects=", ".join(vocab.objects), states=", ".join(vocab.states),
                       actions=", ".join(vocab.actions), example=vocab.actions[0])
    return text.replace("\n\nReply with one", f"\n\n{GUIDE[vocab.dataset]}\n\nReply with one", 1) if guide else text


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
