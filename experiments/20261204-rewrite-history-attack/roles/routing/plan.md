# Plan: exact compact sampler and clean routing attacks

Start: 2026-12-04 12:50:32 UTC (coordinator attack pass). Frozen main: n=4,5;
m=2n²; T=m². Full NCT alphabet uniform over distinct instructions; half-lazy
uniform nonwrapping window lengths 2,3,4,5 and exact same-product replacement.
Target is the sampler-defined endpoint law from iid palindrome seeds. No
uniform-global or security claim is made.

Tasks: validate exact meet-in-the-middle block sampling; verify planted
certificates; blind clean attacks using commuting cancellation, exact local
fiber templates and bounded search. Every claimed recovery must provide a
legal fixed-length path to any palindrome using <=T updates. True history is
withheld from attack functions and serves only as a positive verifier control.
Independent fixed seeds and short-time controls are recorded. No installs.

Failure modes: finite n is not asymptotic evidence; commuting-only reductions
may miss valid NCT identities; routes exceeding T are not successes; heuristic
failure says nothing about security. Exhaustive local fibers must not be
replaced by heuristic proposals. Python stdlib only. Scripts, JSONL and report
remain in this role directory.
