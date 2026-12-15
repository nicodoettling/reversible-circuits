# Constructive role: audit and quadratic witness

Status: coordinator transcription of the worker's analytic final report.
Tools were unavailable; no worker-executed tests or checkpoint file exist.

**Verdict: reject global connectivity; keep sector connectivity unresolved.**

The even-copy splitting, its uniqueness over alternating subgroups, and
compatibility through five-wire unions are valid. Every proper-wire
identity relation consequently has lift +1. The combined support of two
b-slot blocks has size at most 6b, giving invariance at n>6b.

The initial unbalanced recursion U_k=ABAB, with A=C^(k-1)X_z and
B=T(z,x_k -> t), is correct using t as a borrowed wire for A. It gives
length 3*2^(k-2)-2 and therefore already an O(N)-length obstruction.

The worker supplied the stronger balanced recursion. Split controls into
C_1,C_2. Let A=C^|C_1| X_z borrow t, and let B=C^(|C_2|+1) X_t use controls
z,C_2 and borrow one member of C_1. Each macro restores its borrowed wire
for every input. Hence ABAB has target increment product(C_1) product(C_2)
and restores z. Balance |C_1|-1 and |C_2| to obtain

    F(1)=1, F(q)=2F(floor(q/2))+2F(ceil(q/2)).

The worker established F(q)<=(3q^2-q)/2, enough for an O(n^2) negative
identity witness. The coordinator and synthesis role subsequently checked
the exact solution and improved bound F(q)<=9q^2/8, used in the final proof.

No no-growth normalization proof for either Spin sector was found. The
role did not infer exactly two components from the binary invariant.
