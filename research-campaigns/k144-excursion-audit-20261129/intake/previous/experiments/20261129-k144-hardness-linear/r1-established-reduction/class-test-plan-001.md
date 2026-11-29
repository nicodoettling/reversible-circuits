# R1.J full-conjugacy decoder plan 1

Use coordinator bounded helper, 180 wall seconds, 1 GiB, standard-library Python, no stochastic steps. Output JSON records the interpreter, actual s=15 symbols, exact counts and grammar depth.

    python3 -B experiments/20261129-k144-hardness-linear/r1-established-reduction/class_checks_001.py

Two faithful restrictions give an independent direct normal-form conjugacy oracle. With three B marks on different physical axes and no J, the relative group is the free product of three C2; with one I shear a, same-axis noncommuting B mark b and other-axis B mark c, the relative group is (C2(a)×C2(c))*C2(b). The K144 group itself additionally commutes b and c, hence (bc)^2 is a genuine nontrivial kernel class. Exhaust all literal words through eight and seven respectively, classify with independent free-product syllable rotation, compare grammar counts for the identity/two geometric classes, and require that all integer ranks output each virtual endpoint with exactly its brute-force literal multiplicity. Check nonempty stem levels, high-multiplicity group vertices, finite phase/edge weighting and empty length or class. Failure is preserved as raw output before any new version.
