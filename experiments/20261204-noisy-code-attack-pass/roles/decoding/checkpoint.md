# Halfway checkpoint: decoding attacks

Recorded during the dedicated pass, approximately 2026-12-04 10:43 UTC.

Completed: exact nearest-codeword scans at n=16,24,32,48,64 for three circuit
seeds (613,941,1249), each with 128 real/null training and 256 real/null held-out
queries. At n=64 the held-out advantages are 0.98046875,1,1. These runs enumerate
all 65,536 secrets and cost about 5.8 seconds per public circuit in this setup.
They demonstrate practical insecurity of toy parameters, not a polynomial
asymptotic break. Identity controls and radius-2 inverse search on the same
small grid completed. The overlapping larger-radius-2 process was stopped at
the coordinator's request after two n=80 seeds; partial raw output is retained.

Independent validation compares bounded-radius inverse outputs with explicit
forward codebooks: 2,112 queries passed; another 512 bit-sliced exact nearest
queries matched scalar enumeration. The streaming decoder also runs 36
additional small comparisons at startup.

Running: n=80 full 2^20-secret scans (three seeds); n=96 full 2^24-secret
enumeration with 2^20-sized streaming chunks, seed613, 16+16 training and
32+32 held-out queries. The n=96 job's script writes each chunk's elapsed time
and memory usage to exact96.jsonl, with a finite total of 16 chunks; it is not
an open-ended search. It should finish before the pass minimum end.

Also running: known sampled-codebook coverage at several Q values, on
n=64,80,96 with two seeds and 512 held-out queries of each class; and a
multi-challenge repeated-secret birthday test on n=64,80,96, three seeds,
24 independent datasets per seed. The birthday experiment is explicitly a
different many-challenge game. Self-generating known samples does not give
the same birthday speedup for a single unknown challenge.

Analytic limitation: inverse membership alone has advantage at least
(15/16)^n - 2^(k-n) for every public U. Radius b gives a binomial-tail lower
bound minus the exact Hamming-ball union bound. At n=512,k=128 the zero-error
term alone is about 2^-47.7. Thus k is not a concrete security-bit estimate.
These fixed-radius advantages decay exponentially as n grows and do not
refute the stated asymptotic conjecture.
