"""python -m pytest sgagent/tests -q     (no model calls, no downloads; the Aditi checks are skipped without her repo)"""
import json
import os
import random
from pathlib import Path

import pytest

from sgagent import agent, data, explain, frames, models, score
from sgagent.notebook import Notebook

ADITI = Path(os.environ.get("ADITI_REPO", "../scenegraphgeneration-reactframework"))
V = {d: data.Vocab(d) for d in data.DATASETS}


def book(times, yes, no=(), duration=10.0):
    nb = Notebook(duration, V["pvsg"])
    ent = [{"id": "E1", "category": "adult"}, {"id": "E2", "category": "ball"}]
    nb.add_look({"new_entities": ent, "frames": [
        {"t": t, "visible": ["E1", "E2"] if t in yes or t in no else ["E1"], "relations": [["E1", "holding", "E2"]] if t in yes else []} for t in times]}, times)
    return nb, ("E1", "holding", "E2")


def record(ds="pvsg", duration=50.0, labelled=None):
    return {"dataset": ds, "id": "x", "duration": duration, "labelled": labelled, "objects": {1: "adult", 2: "ball", 3: "floor"} if ds == "pvsg" else {1: "dog", 2: "person", 3: "car"},
            "relations": [(1, "holding", 2, [[5, 20]]), (1, "standing on", 3, [[0, duration]]), (1, "kicking", 2, [[30, 33]])] if ds == "pvsg"
            else [(1, "touch", 2, [[5, 20]]), (1, "next_to", 3, [[0, duration]])]}


def test_spans():
    nb, k = book([0, 2, 4, 6, 8], yes=[2, 4], no=[0, 6, 8])
    assert [(p["start"], p["end"]) for p in nb.pieces(k)] == [(1, 5)]
    nb, k = book([0, 2, 4, 6, 8], yes=[0, 8], no=[2, 4, 6])              # to the video edges; time 0 counts as a frame
    assert [(p["start"], p["end"]) for p in nb.pieces(k)] == [(0, 1), (7, 10)]
    nb, k = book([0, 2, 4, 6, 8], yes=[2, 6], no=[0, 8])                 # unclear (4) does not break a piece
    assert [(p["start"], p["end"]) for p in nb.pieces(k)] == [(1, 7)]
    nb, k = book([0, 2, 4, 6, 8], yes=[4], no=[0])                       # nearest "no" on the left, nearest frame on the right
    assert [(p["start"], p["end"]) for p in nb.pieces(k)] == [(2, 5)]


def test_settled_means_right():
    """If most of a span was seen and no frame contradicts it, tIoU with the truth is at least 0.5."""
    rng = random.Random(0)
    for _ in range(3000):
        D = rng.uniform(5, 100)
        times = sorted({round(rng.uniform(0, D), 2) for _ in range(rng.randint(3, 20))})
        a, b = sorted(rng.uniform(0, D) for _ in range(2))
        yes = [t for t in times if a <= t <= b]
        if yes:
            nb, k = book(times, yes, [t for t in times if t not in yes], D)
            p, = nb.pieces(k)
            if p["settled"]:
                assert score.tiou([[p["start"], p["end"]]], [[a, b]]) >= 0.5 - 1e-3


def test_double_check_asks_both_sides_and_can_go_both_ways():
    nb, k = book([0, 2, 4, 6, 8], yes=[2, 4], no=[0, 6, 8])
    assert nb.questions() == {0: [k], 2: [k], 4: [k], 6: [k]}            # not 8: no turning point there
    nb.recheck(k, 2, "no"), nb.recheck(k, 6, "yes"), nb.recheck(k, 4, "unclear")
    assert nb.timeline() == {"E1 holding E2": "✗?✓?✗"}


def test_bad_replies_are_logged_not_fatal():
    nb = Notebook(10, V["pvsg"])
    nb.add_look({"new_entities": [{"id": "E1", "category": "adult"}, {"id": "zz"}, 3, {"id": "E2", "category": "spaceship"}],
                 "frames": [{"t": 1, "visible": ["E1"], "relations": [["E1", "holding"], ["E1", "holding", "E9"], ["E1", "zapping", "E2"]]}, {"t": 7}, "x", {"t": None}]}, [1, 2])
    assert nb.visible[2] is None and len(nb.problems) >= 7 and ("E1", "zapping", "E2") in nb.marks
    assert agent.parse("```json\n{\"frames\": []}\n```") == {"frames": []} and agent.parse("no") is None and agent.parse('{"a": 1}') is None


def test_budget():
    b = frames.budget
    assert [b("pvsg", x) for x in (10, 60, 61, 120, 121, 900)] == [32, 32, 48, 48, 64, 64]
    assert [b(d, x) for d in ("vidor", "vidvrd") for x in (15, 16, 31)] == [8, 16, 24] * 2
    assert [len(c) for c in agent.chunks(list(range(64)))] == [16] * 4 and [len(c) for c in agent.chunks(list(range(24)))] == [12, 12]
    for n in (8, 32, 64):
        for peaks in ([], [3.0], [float(x) for x in range(2, 190, 3)]):
            t = frames.with_peaks(200, n, peaks)
            assert len(set(t)) == n and t == sorted(t) and t[0] == 0 and t[-1] == 200


def test_word_lists_are_separate():
    for d, v in V.items():
        assert not set(v.states) & set(v.actions)
    assert V["vidor"].predicate("in front of") == ("in_front_of", True) and V["vidvrd"].predicate("in_front_of")[1] is False
    assert V["pvsg"].kind("lying_on") == "state" and V["vidvrd"].kind("walk_left") == "action" and V["vidvrd"].kind("sit_left") == "state"
    from sgagent import prompts
    assert "lean_on" in prompts.look_system(V["vidor"]) and "lean_on" not in prompts.look_system(V["pvsg"])


def test_no_test_videos():
    s = json.loads((data.HERE / "splits.json").read_text())["stages"]
    assert {k: len(v) for k, v in s["1"].items()} == {"vidor": 15, "vidvrd": 10, "pvsg": 15}
    assert {k: len(v) for k, v in s["2"].items()} == {"vidor": 40, "vidvrd": 40, "pvsg": 80}
    assert all(set(s["1"][d]) <= set(s["2"][d]) and len(set(s["2"][d])) == len(s["2"][d]) for d in s["1"])


@pytest.mark.parametrize("ds", data.DATASETS)
def test_whole_run_with_a_perfect_reader(ds, tmp_path):
    rec, out = record(ds), {}
    for m in ("base", "double_check"):
        r = out[m] = agent.run(rec, None, models.make("sim", tmp_path), m, V[ds])
        gt, pred = score.rows(r, rec, V[ds])
        pairs = score.match(gt, pred)
        assert len(pairs) == len(gt) == len(pred), (gt, pred)
        missed, extra = explain.why(gt, pred, pairs, r["frames"], r["notebook"]["entities"])
        assert set(missed + extra) == {"right"} and explain.check_quality(r, rec) == (0, 0)
        assert "True relations" in explain.page(r, rec, gt, pred, pairs, missed, extra)
        assert explain.ceiling(rec, r, V[ds])["graph"]["relations"] == r["graph"]["relations"] or m
    assert out["base"]["graph"] == out["double_check"]["graph"] and out["double_check"]["checks"]


def test_reasons():
    rec = record()
    gt = score.rows({"graph": {"objects": {}, "relations": []}}, rec, V["pvsg"])[0]
    ent = {"E1": {"category": "adult"}, "E2": {"category": "ball"}}
    P = lambda p, sp, s="adult", o="ball": [s, p, o, sp, False, "E1", "E2"]  # noqa: E731

    def reasons(pred, times):
        return explain.why(gt, pred, score.match(gt, pred), times, ent)
    assert reasons([], [1, 10, 40])[0] == ["not_reported", "no_entity", "never_seen"]
    assert reasons([P("holding", [[18, 40]]), P("kicking", [[30, 33]]), P("biting", [[1, 2]])], [1, 31]) == (["wrong_times", "no_entity", "right"], ["wrong_times", "right", "no_such_relation"])
    assert reasons([P("holding", [[5, 11]]), P("holding", [[12, 19]])], [10])[0][0] == "split_ids"
    assert reasons([P("touching", [[5, 11]])], [10])[0][0] == "other_word"


def test_labelled_windows():
    rec = record("vidvrd", 20.0, labelled=[[0, 5], [10, 15]])
    res = {"graph": {"objects": {"E1": "dog", "E2": "person"}, "relations": [
        {"subject": "E1", "predicate": "touch", "object": "E2", "kind": "action", "spans": [[6, 9]]},
        {"subject": "E1", "predicate": "chase", "object": "E2", "kind": "action", "spans": [[4, 11]]}]}}
    gt, pred = score.rows(res, rec, V["vidvrd"])
    assert len(pred) == 1 and pred[0][3] == [[4, 5], [10, 11]] and gt[0][3] == [[10, 15]]


def test_cache_shares_the_first_reading(tmp_path):
    class Count:
        settings, n = {"model": "fake"}, 0

        def ask(self, *a):
            self.n += 1
            if self.n == 1:
                raise RuntimeError("HTTP 503")
            return {"text": f"answer {self.n}", "usage": {}}
    import sgagent.models as M
    real, M.time.sleep = M.time.sleep, lambda s: None
    try:
        c = Count()
        m = M.Cached(c, tmp_path)
        a, b = m.ask("s", "u", ["img"]), m.ask("s", "u", ["img"])
        assert a["text"] == b["text"] == "answer 2" and b["cached"] and not a["cached"] and m.ask("s", "u", ["other"])["text"] == "answer 3"
    finally:
        M.time.sleep = real


def test_guide_and_blocked_calls(tmp_path):
    from sgagent import prompts
    for d, v in V.items():
        a, b = prompts.look_system(v), prompts.look_system(v, True)
        assert prompts.GUIDE[d] in b and prompts.GUIDE[d] not in a and b.replace(prompts.GUIDE[d] + "\n\n", "") == a

    class Refuses:
        settings, n = {"model": "fake"}, 0

        def ask(self, *a):
            self.n += 1
            return {"text": "The response was blocked by content safety filters.", "usage": {}}
    c, log = Refuses(), []
    reply, entry = agent.ask(models.Cached(c, tmp_path), "s", "u", ["i"], {"kind": "look", "times": [1]}, log)
    assert reply == {} and entry["blocked"] and c.n == 2 and not list(tmp_path.rglob("*.json"))


def test_quota_notice_is_never_an_answer(tmp_path):
    note, good = "\u26a0 Individual quota reached. Resets in 2h8m28s.", '{"frames": []}'

    class Model:
        settings, n, text = {"model": "fake"}, 0, good

        def ask(self, *a):
            self.n += 1
            return {"text": self.text, "usage": {}}
    m = Model()
    models.Cached(m, tmp_path).ask("s", "u", ["i"])
    stored = next(tmp_path.rglob("*.json"))
    stored.write_text(json.dumps({"text": note}))                      # what earlier code stored
    m.text, c = note, models.Cached(m, tmp_path)
    for u in ("u", "other"):
        with pytest.raises(models.QuotaReached):
            c.ask("s", u, ["i"])
    assert m.n == 2 and len(list(tmp_path.rglob("*.json"))) == 1       # asked once, then stopped; nothing new stored
    m.text = good
    assert models.Cached(m, tmp_path).ask("s", "u", ["i"])["text"] == good and json.loads(stored.read_text())["text"] == good


def test_run_stops_on_quota_and_redoes_damaged_videos(tmp_path, monkeypatch, capsys):
    from sgagent import run
    if not (Path("data/sgagent/pvsg/pvsg.json")).is_file():
        pytest.skip("videos not downloaded")
    args = ["--model", "sim", "--datasets", "pvsg", "--limit", "3", "--methods", "base", "--workers", "1", "--out", str(tmp_path)]
    assert run.main(args) == 0
    files = sorted(tmp_path.rglob("base/pvsg/*.json"))
    whole = [f.read_text() for f in files]
    d = json.loads(whole[1])
    d["log"][0]["reply"] = "\u26a0 Individual quota reached."
    files[1].write_text(json.dumps(d))
    real = models.make

    def spent(*a, **k):
        m = real(*a, **k)

        def ask(*x):
            m.quota = "Individual quota reached"
            raise models.QuotaReached(m.quota)
        m.ask = ask
        return m
    monkeypatch.setattr(models, "make", spent)
    assert run.main(args) == 2 and "2 of 3 videos are finished" in capsys.readouterr().out
    monkeypatch.setattr(models, "make", real)
    assert run.main(args) == 0
    assert json.loads(files[1].read_text())["graph"] == json.loads(whole[1])["graph"] and "quota" not in files[1].read_text()


@pytest.mark.skipif(not (ADITI / "evaluate_scenegraph.py").is_file(), reason="Aditi's repo not found")
def test_same_scores_as_aditis_evaluator(tmp_path):
    class Fake:                                       # a judge that calls "ball" and "toy" synonyms, all else a mismatch
        settings = {"model": "fake"}

        def ask(self, system, user, images, info):
            assert "pairwise lexical semantic matcher" in system
            ps = json.loads(user.split("\n\nRespond")[0])["pairs"]
            return {"text": json.dumps({"matches": [{"id": p["id"], "class": "Synonym" if {p["ground_truth"], p["prediction"]} == {"ball", "toy"} else "Mismatch"} for p in ps]})}
    judge = score.WordJudge(Fake(), ADITI, tmp_path / "j.json")
    rng, differ = random.Random(1), 0
    for _ in range(150):
        def rel():
            sp = data.merge([sorted((rng.uniform(0, 30), rng.uniform(0, 30))) for _ in range(rng.randint(1, 3))])
            return [rng.choice(["adult", "child"]), rng.choice(["holding", "on"]), rng.choice(["ball", "toy", "floor"]), sp, False, "a", "b"]
        gt, pred = [rel() for _ in range(rng.randint(1, 8))], [rel() for _ in range(rng.randint(1, 8))]
        al = judge(gt, pred)
        t = lambda rs: [(r[0], r[1], r[2], [tuple(x) for x in r[3]]) for r in rs]  # noqa: E731
        for a in (None, al):
            assert len(score.match(gt, pred, a)) == judge.code._score_relation_matches(t(pred), t(gt), 0.5, a)
        differ += len(score.match(gt, pred)) != len(score.match(gt, pred, al))
    assert differ > 5
