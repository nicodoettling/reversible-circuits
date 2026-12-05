# Public-program decoder attack plan

Date: 2026-12-05. Target: the public noisy local-rewrite code at n>=4,
m=2n^2, T=m^2, t=floor(m/16), with the exact frozen b-bit offset rule.
Products act rightmost first. Source C is uniform over the distinct NCT
alphabet, the clean source is C reverse(C), and t distinct coordinates are
replaced independently by uniform symbols (coincident replacements allowed).
The public program is half-lazy with uniform r in {2,3,4,5}, uniform feasible
nonwrapping window and cyclic local-fiber rank shifts.

Attacks: (1) diagnose inverse-palindrome mismatch as a repair objective,
including actual one-error removals and random-coordinate changes; (2) use
semantic meet-in-the-middle to enumerate up to three gate substitutions that
restore identity, then test every candidate by the public inverse and return
only an actual codeword. This is a fixed-error finite baseline, explicitly not
an asymptotic attack on t=Theta(n^2). Its role is to determine whether the
public codebook membership condition blocks elementary small-instance repair.

Finite backend: the existing exact NCT Core uses 2^n permutation tables.
Diagnostics at n=4 and n=5 are therefore exponential-wire implementations.
No SAT solver or external dependency is used. Seeded instances and search
budgets, source commit, Python version and command are recorded in raw JSON.
Check public inversion/product preservation for each generated sample and
validate every recovered witness by re-encoding and measuring actual Hamming
distance. Keep midpoint and final reports. No edits outside this role.
