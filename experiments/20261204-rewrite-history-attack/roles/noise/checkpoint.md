# Checkpoint (2026-12-04 12:58 UTC)

New rigorous exclusion: writing h=m/2 and a=h-t, minimum palindrome repair
distance is h minus the number of equal mirror pairs. Given a fixed corruption
mask, s>=ceil(t/2) mirror pairs contain fresh independent uniform gates; their
equality indicators are independent Bernoulli(1/d), irrespective of W or T.
Thus success is at least Pr[Bin(ceil(t/2),1/d)>=a]. Every fixed a and
t>=2a-1 gives success >=d^-a, refuting negligible hardness at t=h-O(1).

Implemented an O(m^3) minimum-edit noncrossing pair DP. Each output freely
reduces by aa cancellations and has a concrete same-product length-2/3 route
to the all-one-gate palindrome in <=h^2 updates. Exhaustive DP and route
checks passed all 4369 alphabet-4 words of even length <=6; additional 909
palindrome checks, 4096 conditional-noise checks, and 9270 tiny endpoint-repair
cases passed.

Main exact sampler schedule n4,m32,T1024,t2 and n5,m50,T2500,t3, 8 seeds each:
full-table endpoint repairs found actual W among first16 candidates in every
case. This alone is not a witness. Blinded repair plus routing worker attack
produced accepted certificates in 4/8 n4 and 2/8 n5 cases; failures retained.
The endpoint technique is exponential in n and currently supports <=3 faults.

64 independent clean seeds per n, eight t values each: simple palindrome and
free-repair DP both fail all main-rate samples. DP succeeds 51/64 at n4 t12,
64/64 at n4 t14, and 64/64 at n5 t21. These are finite exclusions, not an
asymptotic security assessment.

Remaining work: strengthen blinded routing attempts without using hidden W,
write precise bounds and limitations, preserve certificates and exact commands.
