# Grokking at prime and composite moduli

**Status:** pre-registered pilot, run by the assistant, not independent (December 2026). See [DIALOGUE.md](../../DIALOGUE.md), D60.

The question: does the divisor arithmetic of D58 and D59 leave a mark on how a neural network learns? Networks trained on addition modulo n learn rotations at a few frequencies. A frequency that shares a divisor with n splits the residues into exact groups; at a prime n no frequency does. This pilot asks whether networks generalise sooner, later or equally soon at the primes 107, 109 and 113 than at the composites between 107 and 116.

- [PLAN.md](PLAN.md): the pre-registration, committed before any run of the study moduli.
- [grokking.py](grokking.py): the trainer (numpy only).
- `tuning.jsonl`: the tuning runs at n = 96 and n = 97, outside the study set.
