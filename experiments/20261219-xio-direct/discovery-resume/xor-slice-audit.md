# Q215: audit and two reductions of the check

21 December 2026 on 146675c with direct drafts.
[Checkpoint](xor-slice-checkpoint.md), [Q215](../xor-slice.md),
[contract](../plan.md), [parallel alternative](pair-walk.md).

**Verdict: no blocking error in Sections 1-6 as read.** This
is a conditional construction, not a proof of the required
issuer. I checked the author argument and arithmetic against
the stated interfaces of Q110, Q134 and Q24; this is not
a recertification of all their dependencies. Only positive
compilation. Use the Q215 positive NOT/CNOT/Toffoli convention,
n wires, distinct wires, rightmost gate first, N=2^n. Recall

    e=floor(alpha n/10^7), rho=2^-e, p=2^(-8e), t=e+5,
    16(e+1)<=Kp<32(e+1), E=floor(N^(1-alpha)),
    J=2^floor(alpha n/8), H=N/J, q=2^(2e), 0<alpha<=1/4.

## 1. Scope and probability

* In (215.1) the exceptional set is for the marginal probability
  over both d and A, not an average over all N inputs. In
  particular E/H<=N^(-7 alpha/8); restriction to one specified
  slot loses only that fraction of rows. A full-input average
  alone would not ensure (215.2). Off the H 2^t reserved addresses
  the target never moves from P. Independent full-seed draws
  miss a promised such input with probability <=exp(-2^e).
  There is no need to change the query of A to a seed-dependent
  inverse address. The discarded fraction is
  <=N^(-alpha)+2^(e+5)/J<=2^(-7e) eventually.
* Conditional on the switches' accepted columns and everything
  but their independent fair coins, the sum is uniform on a
  translate of their span. Its largest atom is 2^(-rank).
  A blank can only lower the score. After bounding by this
  quantity one may integrate OUT the issued word before
  averaging the matrices. For fixed u the K addresses are
  independent uniform and a nonzero output difference paired
  with an independent uniform matrix gives a uniform column.
  Averaging the fraction of annihilating binary rows gives
  exactly

      2^-t + (1-2^-t)(1-p/2)^K
      <= rho/32 + exp(-8(e+1)) <= rho/16.

  This also handles rank zero, independent repeated samples,
  even blank rates depending on d, and absorptions of y_i
  into P(x_j) at other positions. Conditional uniformity of
  the matrices given A is neither true in general nor used.
* The switch drop is p/2 times gain. For fixed x after
  acceptance, b_i is uniform and determines u, c_i=x_low,
  M_i is fresh, and the other seed entries are independent
  of these. The prefix switches at that u have the right law;
  no independence over different evaluations of the vote
  is needed. The average gain is at least
  2(rho/2-rho/16)/(Kp)=7 rho/(8Kp). The claimed trial
  probability follows even for gains in [-1,1].

## 2. Comparison and full cost

* For fixed i and public history, let B_j denote the bundle
  with the first j entries generated on the second spelling.
  Conditional on c_i=v of the fresh joint challenge (zero-based
  v), the two experiments supply B_v and B_(v+1), averaged
  over the SAME distribution of all remaining seed entries.
  Forget the challenge index, or retain it only in the reduction.
  Summing the signed differences gives the endpoint difference
  divided by J. All other coins are fresh. This uses precisely
  the ability in Section 1 to run the issuer GIVEN d. A joint
  sampler with no given-seed interface would not automatically
  support the simulation. The same proof works when the
  current distribution has been selected using previous votes;
  replace calls before applying any test for success. Honest
  fallback costs are separate, as stated.
* L=q p N=N 2^(-6e) is integral eventually. There are >L
  positive risks in the nontrivial case. Clipping is on risks,
  not collapsed addresses. Thus D_X<=q/L, and a comparator
  uniform on L losing risks is admissible. Summing the displayed
  entropy decrement saves at least 3 S gamma^2/16 for this
  comparator, greater than ln(Nq). The cap update leaves
  some unclipped mass; multiplying the common numerator by
  the small integer factors and summing adds O(n+log(1/gamma))
  bits. Independent rational draws with the bounded rejection
  convention are sufficient.
* The conditional triple for each fixed v uses a full
  translation, gated on the original slot, preserving the
  injection into the probe. For each fixed a the other
  lookup can already include the entire C(u), since it
  does not depend on v. H 2^t is paid outside the J-way
  mux. Both truth and rival evaluations at generation use
  the same realized high-block table. In the printer only
  the cover candidate z is needed. By the carry-save and
  depth check in [menu-price-check](menu-price-check.md),
  replacing the number of contenders by q and including the
  2^t selector is within the stated 1024 log bound.
  The largest high-table exponent loss is (4096+1)e+o(n)
  bits since log2 S<=2e+O(log n); this fits with margin.
  The sort saves alpha(1/10-5/1024)-o(1)>alpha/12.
  In a low conjugate the q factor on the sort costs only
  2e bits. The boundary cost saves b-2e-d0-O(1)>e bits,
  the sparse repair costs O(N 2^(-6e)) points, and
  floor(e/2)>=50d0. Thus the assembly with d0=floor(e/100)
  fits 2^floor(n-e/1000) with padding slack. This uses the
  actual Q110 count, not a depth assertion for A itself.
* Revised Section 6 supersedes the earlier approximate F3
  implementation. The map u -> (u+b_i,c_i) really IS injective
  on the n-r context bits. Its full affine completion can be
  used before the literal word in Q134; no assumptions about
  the initial r local bits. Skip zero rows. The 2^(t-1)
  transpositions pair since t>=2. Two triples per pair give
  the conditional toggle with no action off the data labels.
  The multiplicity K t 2^t=2^(9e+O(log n)) is explicit;
  Q134 adds 2^O(sqrt(n) log(n+2)), once per parallel term,
  not compounded through the K layer sequence. The probes
  always refer to Z, not to the evolving word for F_d.
  Therefore the implementation is exact and the polynomial
  original fits 2^(10e) after enlargement. Ordinary pointwise
  success at each fixed seed could have a seed-dependent
  exceptional set. For the (215.1) interpretation one must
  still check the marginal threshold; see below.
* The converse is correct. Given B, the one compared exact
  Z has length Theta(N^(1-epsilon0)) for the original bound.
  For rational alpha<=epsilon0/2 as specified,
  epsilon0-alpha-9 alpha/10^7>0. Thus the price fits E,
  including the final copy of Z. Sampling d independently and
  performing (215.6) uses Z and no private source data. The
  question gets perfect utility, and comparison follows by
  applying this common bounded processing to a single output.
  The resulting equivalence is in existence across exponent
  choices; no success or comparison is inferred for the
  private implementation used in the forward direction.

**Threshold clarification for Section 6, first bullet.**
Pointwise coverage off E addresses for every fixed W_d
suffices for B, as claimed. By itself it bounds the marginal
per-address hit below by rho times the probability of avoiding
that seed's exceptional set. This does not immediately give
the literal threshold rho in (215.1) off a common E exceptions.
One can always use the split task: average slice success is
>=rho(1-E/H), and obtain the cover directly on R. This
needs no assertion that exceptional sets for different
ordinary inputs can be aligned.

## 3. Fixed rank-one schedule; still a one-sided whole-word task

**Proved alternative transfer.** In Section 1 one can replace
all random matrices by

    M_i z = v_i z_1,    v_i = binary t-bit expansion of i mod 2^t.

Use the same promise on all input words up to s+O(n^2) and
the same parameter values. Only the b_i,c_i are random seed
entries. This is a different sufficient issuance task; it is
not deduced by conditioning the original task on special masks.
Obtain the cover using R. For each reached D choose a single
nonzero row a with

    c=Pr_D[a P(x)!=a y]>=1/2

by scanning the N rows (the average is 1/2). Give the issuer
the source L R for L an invertible linear output map with
first row a, using elimination. The two spellings are changed
in the same way. The scalar term now uses a P(x_i), and the
outer lookup is L P. Switch to a y_i on replacements. For a
nonzero character h of the labels, exactly K/2 indices have
h v_i=1 because 2^t divides K. At these positions the probability
of an accepted separating pair is p c, independently given u.
Thus the kernel-fraction expectation is

    2^-t + (1-2^-t)(1-p c)^(K/2)
       <= rho/32 + exp(-Kp/4) <= rho/16.

All of (215.5) follows including its factors. In (215.4) use
L P(u,C(u)+v_i a z). Only TWO high tables are now needed
for one live test, for a z=0 and 1. Comparison applies to the
common transformed source before each fresh seed is drawn;
uniform nonuniform-size comparison permits the fixed history,
including L and both original words, as advice. Neither the
price law nor its hard addresses are supplied to the issuer.
This keeps a one-sided statement with no choice among wrong
answers.

## 4. With the cover: a plain XOR of one bit

**Proved alternative transfer.** Keep Q215's separate ordinary
cover. For any supplied spelling up to s+O(n^2) let f be its
first output bit. For independently sampled uniform shifts
(b_j,c_j) seek a compared n-wire word of length E with one
designated bit (or blank), such that

    E_(seed,word) |E_u g(u) (-1)^(sum_j f(u+b_j,c_j))| >= rho,

where g is the sign of that bit at (u,0), zero for blank.
The same uniform joint comparison and given-seed interface
as in Q215 suffice. There is NO mask in this question and
no assertion for any fixed u. Orient g by its actual table
correlation at generation separately for each seed and word.
This is common processing using the table. Use f=a P from
Section 3, with c>=1/2. Test equality of the oriented bit
and the XOR, treating blanks as abstention. Use exactly the
same word and orientation throughout the hybrid.

The initial expected signed correlation is >=rho. After all
switches, a single accepted separating pair kills the conditional
correlation by a fair flip. Thus the final correlation is at
most (1-p c)^K<=exp(-Kp/2)<=rho/16. The hit drop is at
least 15 rho/32: the nonblank mass in the two hit probabilities
is identical and cancels. In (215.4) the test now compares
the oriented bit at (u,0) with C(u)+a z, where C is just
ONE bit per high block. This gives at least the gain in
(215.5), with only J(E+1)+H in the leaf budget. The hybrid
for joint comparison includes the orientation and abstention
as common postprocessing. All other prices decrease.

The short spelling is directly relevant: for each term Q134
on the indicated slice supplies a conditional triple, hence
by fixed relabelings two such triples give the same conditional
double swap on four labels. Choose the double swap to flip
the designated bit on the first four labels. Concatenation
XORs the controls without any initialized wires. The resulting
private n-wire word costs K(s+poly(n)) 2^o(n) and has zero
bit error on the queried slice by Q134. It is
well below E and its utility is immediate. Its **literal
comparison does not follow**. This last distinction applies
also to the alternative below using a state-dependent address.

**First gap:** issue a compared word with the stated success,
not just a short spelling with that functionality. None of the
above evaluates a cryptographic premise or uses a table-only
reconstruction guarantee.
