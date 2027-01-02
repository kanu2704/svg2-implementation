"""The notebook: one mark per relation per frame, and one rule that turns marks into time spans. No model.

Marks
    yes      the model listed the relation in this frame
    no       not listed, although both things are visible
    unclear  listed as unclear, or one of the two is not visible

Rule (the same for states and actions, with no fixed number of seconds)
    A piece is a run of "yes" with no "no" in between. It reaches half-way to the nearest "no" on each side;
    with no "no" on that side, half-way to the nearest frame; with no frame there, to the end of the video.
"""
SIGN = {"yes": "✓", "no": "✗", "unclear": "?"}


class Notebook:
    def __init__(self, duration, vocab):
        self.duration, self.vocab = float(duration), vocab
        self.entities = {}      # "E1" -> {"category", "looks"}
        self.visible = {}       # time -> set of entity ids, or None when the model skipped the frame
        self.marks = {}         # (subject, predicate, object) -> {time: mark}
        self.problems = []      # everything in a reply the code could not use

    # ------------------------------------------------------------ filling
    def add_look(self, reply, sent):
        """File one reply. sent = the frame times that were shown. Returns the number of frames reported."""
        for e in _dicts(reply.get("new_entities")):
            eid, (cat, known) = _eid(e.get("id")), self.vocab.category(e.get("category"))
            if not eid or not cat:
                self.problems.append({"what": "entity without id or category", "item": e})
            elif eid in self.entities:
                if self.entities[eid]["category"] != cat:
                    self.problems.append({"what": "entity id used twice", "item": e})
            else:
                self.entities[eid] = {"category": cat, "looks": str(e.get("looks") or "")[:200]}
                if not known:
                    self.problems.append({"what": "category not in the word list", "item": cat})
        seen = {}
        for f in _dicts(reply.get("frames")):
            t = nearest(f.get("t"), sent)
            if t is None or t in seen:
                self.problems.append({"what": "frame time not shown, or given twice", "item": f.get("t")})
                continue
            vis = {x for x in map(_eid, _list(f.get("visible"))) if x}
            yes = [k for k in (self._triplet(x) for x in _list(f.get("relations"))) if k]
            unclear = [k for k in (self._triplet(x) for x in _list(f.get("unclear"))) if k]
            for k in yes:
                vis |= {k[0], k[2]}
            seen[t] = (vis, yes, [k for k in unclear if k not in yes])
        for t in sent:
            vis, yes, unclear = seen.get(t, (None, [], []))
            self.visible[t] = vis
            for ks, mark in ((unclear, "unclear"), (yes, "yes")):
                for k in ks:
                    self.marks.setdefault(k, {})[t] = mark
        self._fill()
        return len(seen)

    def _triplet(self, x):
        if not isinstance(x, (list, tuple)) or len(x) != 3:
            self.problems.append({"what": "not a triplet", "item": x})
            return None
        s, o, (p, known) = _eid(x[0]), _eid(x[2]), self.vocab.predicate(x[1])
        if s not in self.entities or o not in self.entities or not p or s == o:
            self.problems.append({"what": "triplet with an unknown entity", "item": list(x)})
            return None
        if not known:
            self.problems.append({"what": "predicate not in the word list", "item": p})
        return s, p, o

    def _fill(self):
        """Frames that do not list a known relation: "no" if both things are visible, else "unclear"."""
        for (s, _, o), m in self.marks.items():
            for t, vis in self.visible.items():
                if t not in m:
                    m[t] = "no" if vis is not None and s in vis and o in vis else "unclear"

    # ------------------------------------------------------------ double-check
    def questions(self):
        """{time: [relation, ...]}: both frames at every place where a relation turns on or off.
        Asking about the "yes" side as well as the "no" side keeps the check from only ever adding time."""
        ask = {}
        for k, m in self.marks.items():
            judged = [(t, m[t]) for t in sorted(m) if m[t] != "unclear"]
            for (t1, a), (t2, b) in zip(judged, judged[1:]):
                if a != b:
                    for t in (t1, t2):
                        if k not in ask.setdefault(t, []):
                            ask[t].append(k)
        return dict(sorted(ask.items()))

    def recheck(self, k, t, mark):
        """Two answers that disagree make the frame "unclear": it then neither cuts a piece nor makes one longer.
        (In simulations this beat letting the second answer win.) An unclear second answer changes nothing."""
        before = self.marks[k][t]
        if mark in ("yes", "no") and mark != before:
            self.marks[k][t] = "unclear"
        return {"t": t, "relation": k, "before": before, "answer": mark, "after": self.marks[k][t]}

    # ------------------------------------------------------------ reading
    def pieces(self, k):
        m, times, runs, run = self.marks[k], sorted(self.visible), [], []
        for t in sorted(m):
            if m[t] == "yes":
                run.append(t)
            elif m[t] == "no" and run:
                runs.append(run)
                run = []
        if run:
            runs.append(run)
        no = [t for t in times if m.get(t) == "no"]
        out = []
        for r in runs:
            a, b = r[0], r[-1]
            left = max([t for t in no if t < a] or [t for t in times if t < a], default=None)
            right = min([t for t in no if t > b] or [t for t in times if t > b], default=None)
            start = 0.0 if left is None else (left + a) / 2
            end = self.duration if right is None else (b + right) / 2
            # settled: most of the written span was really seen, so the true span cannot be very different
            out.append({"start": round(start, 3), "end": round(end, 3), "seen": r,
                        "settled": end > start and (b - a) / (end - start) >= 0.5})
        return out

    def graph(self):
        rel = []
        for s, p, o in self.marks:
            spans = [[x["start"], x["end"]] for x in self.pieces((s, p, o)) if x["end"] > x["start"]]
            if spans:
                rel.append({"subject": s, "predicate": p, "object": o, "kind": self.vocab.kind(p), "spans": spans})
        return {"objects": {e: v["category"] for e, v in self.entities.items()}, "relations": rel}

    def text(self):
        """What the next look is told: who is who, and which relations were reported (never when or how often)."""
        ent = [f"{e} = {v['category']}" + (f" ({v['looks']})" if v["looks"] else "") for e, v in self.entities.items()]
        return "People, animals and things so far:\n" + ("\n".join(ent) or "(none)") + \
            "\nRelations reported so far:\n" + ("\n".join(" ".join(k) for k in self.marks) or "(none)")

    def timeline(self):
        """{"E1 holding E2": "✓✓✗?"}, one sign per frame in time order."""
        return {" ".join(k): "".join(SIGN[m[t]] for t in sorted(m)) for k, m in self.marks.items()}


def nearest(t, times):
    """The shown time this reported time means: the closest one, if it is within 0.06 s (rounding)."""
    try:
        t = float(t)
    except (TypeError, ValueError):
        return None
    best = min(times, key=lambda x: abs(x - t), default=None)
    return best if best is not None and abs(best - t) <= 0.06 else None


def _eid(x):
    s = str(x or "").strip().upper()
    return s if s[:1] == "E" and s[1:].isdigit() else None


def _list(x):
    return x if isinstance(x, list) else []


def _dicts(x):
    return [d for d in _list(x) if isinstance(d, dict)]
