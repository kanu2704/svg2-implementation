"""Why is each relation right or wrong? One reason per true relation and per prediction, plus two controls:
the perfect-reading ceiling (same frames, same notebook, true labels) and whether each double-check doubt was justified."""
from .data import clip, merge, norm
from .notebook import Notebook
from .score import match, tiou

MISSED = {
    "right": "right",
    "never_seen": "no frame fell inside it (frame choice)",
    "no_entity": "a frame fell inside it, but the person or thing was never registered (model)",
    "other_word": "the pair was reported at that time, but with another relation word (model / word list)",
    "not_reported": "a frame fell inside it, both things were registered, never reported (model)",
    "split_ids": "right once the same words under different IDs are joined (the model changed the ID)",
    "wrong_times": "right words, but tIoU under 0.5 (times)",
    "already_used": "right words and times, but that prediction already paid for another true relation",
}
EXTRA = {
    "right": "right",
    "wrong_times": "right words, wrong times",
    "duplicate": "right words and times, but the true relation was already matched",
    "no_such_relation": "these words are never true in this video (invented, or not labelled)",
}


def why(gt, pred, pairs, frames, entities):
    have = {norm(e["category"]) for e in entities.values()}
    missed, extra = [], []
    for i, g in enumerate(gt):
        same = [p for p in pred if p[:3] == g[:3]]
        if i in pairs:
            r = "right"
        elif any(tiou(g[3], p[3]) >= 0.5 for p in same):
            r = "already_used"
        elif len(same) > 1 and tiou(g[3], merge(x for p in same for x in p[3])) >= 0.5:
            r = "split_ids"
        elif same:
            r = "wrong_times"
        elif not any(a <= t <= b for t in frames for a, b in g[3]):
            r = "never_seen"
        elif g[0] not in have or g[2] not in have:
            r = "no_entity"
        elif any(p[0] == g[0] and p[2] == g[2] and tiou(g[3], p[3]) > 0 for p in pred):
            r = "other_word"
        else:
            r = "not_reported"
        missed.append(r)
    used = set(pairs.values())
    for j, p in enumerate(pred):
        same = [g for g in gt if g[:3] == p[:3]]
        extra.append("right" if j in used else "no_such_relation" if not same
                     else "duplicate" if any(tiou(g[3], p[3]) >= 0.5 for g in same) else "wrong_times")
    return missed, extra


def ceiling(record, result, vocab):
    """Predicted rows if the model had read exactly these frames perfectly."""
    nb = Notebook(result["duration"], vocab)
    ids = {o: f"E{i + 1}" for i, o in enumerate(record["objects"])}
    nb.add_look({"new_entities": [{"id": ids[o], "category": c} for o, c in record["objects"].items()],
                 "frames": [{"t": t, "visible": list(ids.values()),
                             "relations": [[ids[s], p, ids[o]] for s, p, o, sp in record["relations"] if any(a <= t <= b for a, b in sp)]}
                            for t in result["frames"]]}, result["frames"])
    return {"graph": nb.graph()}


def check_quality(result, record):
    """Of the marks the double-check put in doubt (and the labels can judge): (really wrong, were right after all)."""
    ent, good, bad = result["notebook"]["entities"], 0, 0
    for c in result["checks"]:
        if c["before"] == c["after"]:
            continue
        s, p, o = c["relation"]
        t, win = c["t"], record["labelled"]
        if win is not None and not any(a <= t <= b for a, b in win):
            continue
        words = (norm(ent[s]["category"]), norm(p), norm(ent[o]["category"]))
        true = [sp for a, q, b, sp in record["relations"] if (norm(record["objects"][a]), norm(q), norm(record["objects"][b])) == words]
        if not true:
            continue                                 # words never true in this video: says nothing about this frame
        on = any(a <= t <= b for sp in true for a, b in sp)
        good, bad = (good + 1, bad) if on != (c["before"] == "yes") else (good, bad + 1)
    return good, bad


def page(result, record, gt, pred, pairs, missed, extra):
    """The whole video as one readable page."""
    nb, sp = result["notebook"], lambda s: ", ".join(f"{a:.1f}-{b:.1f}" for a, b in s) or "-"
    words = lambda r: f"{r[0]} **{r[1]}** {r[2]}"  # noqa: E731
    out = [f"# {result['dataset']} {result['id']}: {result['method']}, {result['model']['model']}", "",
           f"{result['duration']:.1f} s, {result['cost']['frames']} frames, {result['cost']['images_sent']} images sent, {result['cost']['calls']} calls. "
           f"Right: {len(pairs)} of {len(gt)} true relations, {len(pred)} predicted.", "", "## Frames (s)", "",
           " ".join(f"{t:g}" for t in result["frames"])]
    if result["change_peaks"] is not None:
        out += ["", "Change peaks: " + (" ".join(f"{t:g}" for t in sorted(result["change_peaks"])) or "none")]
    out += ["", "## Who is who", ""] + [f"- {e}: {v['category']}. {v['looks']}" for e, v in nb["entities"].items()]
    out += ["", "## Notebook (one sign per frame: ✓ seen, ✗ not there, ? cannot tell)", "", "```"]
    for k, line in nb["timeline"].items():
        out.append(f"{line}  {k}")
        if nb["timeline_first"].get(k) != line:
            out.append(f"{nb['timeline_first'].get(k)}    before the double-check")
    out += ["```"]
    changed = [c for c in result["checks"] if c["before"] != c["after"]]
    if result["checks"]:
        out += ["", f"## Double-check: {len(result['checks'])} questions, {len(changed)} disagreements (now ?)", ""]
        out += [f"- {c['t']:g} s, {' '.join(c['relation'])}: first {c['before']}, then {c['answer']}" for c in changed]
    out += ["", "## True relations", "", "| relation | true (s) | predicted (s) | tIoU | result |", "|---|---|---|---|---|"]
    for i, g in enumerate(gt):
        best = pred[pairs[i]] if i in pairs else max((p for p in pred if p[:3] == g[:3]), key=lambda p: tiou(g[3], p[3]), default=None)
        out.append(f"| {words(g)}{' (short)' if g[4] else ''} | {sp(g[3])} | {sp(best[3]) if best else '-'} | "
                   f"{tiou(g[3], best[3]) if best else 0:.2f} | {MISSED[missed[i]]} |")
    wrong = [(p, e) for p, e in zip(pred, extra) if e != "right"]
    out += ["", "## Predictions that did not count", ""] + [f"- {words(p)} at {sp(p[3])} s: {EXTRA[e]}" for p, e in wrong]
    if nb["problems"]:
        out += ["", "## Reply parts the code could not use, or words not in the list", ""]
        out += [f"- {x['what']}: {x['item']}" for x in nb["problems"][:60]]
    return "\n".join(out) + "\n"
