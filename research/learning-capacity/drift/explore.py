"""Exploratory, written after the D77 run: why does freezing beat continued learning?

Replays the same histories with the sequential controller (trace mode) and counts,
for each arm, the pulses that used a probe and how often a probe pulse answered "no".
From research/learning-capacity:  python3 -B -m drift.explore [OUT.json]
"""
import json
import sys
from pathlib import Path

from drift.run import POST, WARM, world
from machine import DESIGNED, Machine, renew

SEEDS = 1024


def arm_stats(w, mu, seeds=SEEDS):
    out = {}
    for arm in ("keep", "freeze", "designer"):
        probe = probe_no = single = solved = rounds = 0
        for seed in range(seeds):
            regions, plates = world(w, mu, seed)
            s = Machine()
            for r in range(WARM):
                s, _, _, _ = renew(s, plates[r])
            s, fixed = {"keep": (s, False), "freeze": (s, True),
                        "designer": (Machine(s.generation, DESIGNED), True)}[arm]
            for t in range(41, POST + 1):  # late block only
                r = WARM + t - 1
                s, found, _, log = renew(s, plates[r], fixed=fixed, trace=True)
                rounds += 1
                solved += found is not None
                for test, yes, _ in log:
                    if len(test) == 2:
                        probe += 1
                        probe_no += 1 - yes
                    else:
                        single += 1
        out[arm] = dict(solved_per_round=solved / rounds, probe_pulses_per_round=probe / rounds,
                        probe_answer_no=probe_no / max(1, probe), single_pulses_per_round=single / rounds)
    return out


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "data" / "explore.json"
    res = {f"w={w}, mu={mu}": arm_stats(w, mu) for w, mu in ((6, 0.0), (6, 0.05), (12, 0.05))}
    res["note"] = "exploratory, after the run; late block, first 1,024 histories"
    out.write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
