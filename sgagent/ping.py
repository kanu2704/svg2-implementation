"""Does the model answer, see several pictures in the right order, and write JSON? Two calls.

  python -m sgagent.ping --model agy/gemini-4-hydrogen-low
"""
import argparse
import base64
import tempfile

import cv2
import numpy as np

from . import agent, models

COLOURS = {"red": (0, 0, 255), "green": (0, 200, 0), "blue": (255, 0, 0), "yellow": (0, 255, 255)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--thinking", choices=["off", "low", "medium", "xhigh"], default="low")
    ap.add_argument("--aditi_repo", default="../scenegraphgeneration-reactframework")
    a = ap.parse_args()
    want = [list(COLOURS)[i] for i in np.random.default_rng().integers(0, 4, 16)]
    pics = [base64.b64encode(cv2.imencode(".jpg", np.full((224, 224, 3), COLOURS[c], np.uint8))[1]).decode() for c in want]
    with tempfile.TemporaryDirectory() as tmp:
        m = models.make(a.model, tmp, a.aditi_repo, a.thinking)
        m.tries = 1
        ok = True
        try:
            for n in (1, 16):                        # 16 = the most the agent sends in one call
                r = m.ask("You name colours. Reply with one JSON object and nothing else.",
                          f'There are {n} plain pictures. Name the colour of each, in order, from: {", ".join(COLOURS)}. '
                          'Format: {"frames": ["red", "..."]}', pics[:n])
                got = (agent.parse(r["text"]) or {}).get("frames")
                ok &= got == want[:n]
                print(f"{n} picture(s): {'OK' if got == want[:n] else 'WRONG'} in {r['seconds']} s, usage {r['usage']}")
                if got != want[:n]:
                    print("  expected", want[:n], "\n  got     ", r["text"][:600])
        except models.CallFailed as e:
            ok = False
            print("FAILED:", e)
        finally:
            m.close()
    print("ready to run Stage 1" if ok else "not ready: do not start Stage 1 yet")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
