# Full-bank nonlinear decoder checkpoint

Use the full-bank version of private-bank.md: with integer row
mixing C=P Q the bank update cancels every error contribution
including those at other requesting rows. With half-modulus
signals alone this gives only parity. A short linear hash can
separate all <=M observed row patterns, but the literal lookup
of T bits for each pattern can still cost T M.

Next method: fit the common truth table directly by convex
mixtures of bilinear scores times public row/address templates,
then round to a short list of address tables and a nonlinear
majority. No recognition of formulas or search over descriptions
is intended. The issue is the uniform margin for the genuine
shallow family, not the applicability of the bank equality
to arbitrary integer factors. See full-bank.md.
