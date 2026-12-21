# Q145. One-sided hits on a bundle of parities

21 December 2026. **Author proof of a constructive transfer; general
discovery open.** [Contract](plan.md), [random flat](flat-vote.md),
[threshold reader](prefix-laws.md), [same-wire probe](component-probes.md),
[routing](fixed-subcubes.md).

A predictor need only **contain the right answer on a small fraction
of questions**. There is no upper bound on the frequency of any
specific wrong answer. Unlike Q142 or Q144 this is a different target,
a table of parities of an output bit. In particular it would be
incorrect to apply this result to a list for the original permutation
alone. Each trial uses two membership tests in **the same** list.

## 1. Task

Use positive n-wire NOT/CNOT/Toffoli words (distinct wires, rightmost
first), N=2^n and an arbitrary fixed polynomial input bound s(n).
Fix rational 0<beta<=1/64 and 0<lambda<=1/4. Use Q135's notation

    r=floor(beta n),    J=2^r,          k=floor(n/2)-2r,
    l=k+r,              h=k-r,         H=2^h.
    K=2^floor(lambda r),    gamma=2^(-floor((1-2 lambda)r)).

Let f be the first bit of the endpoint P. As in Q135 allow s+3
on the input so that any bit of either direction can be requested.
Take a uniform affine injection F from k to n bits. For u of h bits
let a(u) be the column of J bits f(F(u,i)), i an r-bit index. Take
a uniform binary r by J matrix A, independent of F. The answer label
at u is

    B_A(u) = A a(u)       over the binary field.                 (145.1)

A proposal is a positive n-wire word Q of length <=L=2^(k-2r).
At address (u,z) with z of n-h bits read the first r output bits
XOR the first r bits of z. The XOR is only a convention: it makes
the full target a permutation, the shear

    (u,z) -> (u, z XOR (B_A(u),0)).

The specified r coordinates can equivalently be placed first by a
fixed rewiring. The proposal need not preserve the other coordinates.
A response is a list of <=K proposals (possibly empty). Write
C(u,z) for the set of their proposed labels. Repetitions are allowed.

**Sufficient algorithmic task.** From F,A and the source produce a
response in bounded poly(N,s) time, with

    Pr[B_A(u) in C(u,z)] >= gamma,                               (145.2)

averaged over uniform F,A,u,z and any response coins. Require
negligible-in-N comparison of the *joint* (F,A,entire response)
for each equivalent pair, given both spellings, uniformly against
nonuniform poly(N) tests. A table-only algorithm suffices and gives
identical laws. No conditioning on rare hits is required. This is
a problem to solve, not a premise about a proposed sampler.

For example, at lambda=1/8 the allowed list has J^(1/8) entries
up to rounding. It only has to hit on fraction about J^(-3/4).
A blind uniform label is covered on at most J^(-7/8). There is no
requirement that the hit identify which entry to use, and one
fixed wrong label can occur on **every** row. Nor must hit
probability be uniform across rows, inputs to the words, masks
or subspaces. The guarantee is for each source separately.

**Conclusion if supplied.** Full comparison B, exact on every
tape, same n wires, eventual common public positive word length
2^floor((1-lambda beta/2048)n), bounded poly(N,s) generation,
negligible complete-word gap including unequal lengths, known
inputs and poly(N) fresh calls. Even with table-only responses
the fallback must be charged, as explained below. The target
is not the uniform word law.

## 2. A hidden column and an exactly uniform alternative

Fix a slice F and draw a base mask A. Store the H reference
labels B_A(u) from the true table. For each slot i draw an
independent uniform r-bit column v_i, **including zero**, and
request a fresh list on

    A_i = A + v_i e_i^T.

Also draw an independent uniform shift c_i on n-h bits, not
shown to the responder. At a record x=F(u,i) take the list at
the address (u,z) with z as in Q135 (135.2): concatenate the
actual i, outer slice index t, and arbitrary n-l bits z0, then
XOR c_i. For this slot propose a vote for bit b exactly when

    B_A(u) + b v_i  belongs to C_i(u,z),   b in {0,1}.          (145.3)

Both bits can receive a vote, or neither. Use the difference
of their total counts in the final majority. In particular do
not index the list by the correct answer.

For fixed F,u,i,t,z0, the correct trial label is B_(A_i)(u)
by linearity. The other is B_(A_i)(u)+v_i. The pair (A_i,v_i)
is a uniform independent pair even after fixing the true bit,
and z is uniform independently. Conditional on A_i, the list
and z, the other label is exactly uniform. Therefore

    Pr[correct vote] = g(F,u),
    Pr[incorrect vote] <= K/J,

where g is the success probability in (145.2) with F,u fixed.
The same identities hold at either value of f(x), and even if
the responder uses the input spelling. They require a single
list at the changed mask, not a comparison of the outputs of
two independent responders. The procedure never reveals A or
v_i to that call separately. There is no independence between
different slots in a trial and no need for it.

## 3. Converting rare hits to simultaneous answers

Use exactly the trial geometry of Q135 Sections 2-4: a uniform
l-space S, an affine bijection (t,u,i) to each coset, and an
independent base matrix per slice t. Each fixed record x belongs
to one slice and one row in that trial. At fixed x,S let p(x,S)
be its mean correct vote, independent of z0. Write mu=E g>=gamma.
The Q135 incidence estimate, retaining the squared norm, gives

    E_(x,S) (p(x,S)-mu)^2 <= (1/J+2^(k-l)) E g^2
                            <= 2 mu / J.                         (145.4)

Indeed the first application averages through the uniform
r-flat F(u,*), with centered squared contraction <=1/J. The
second averages k-directions through x inside S, with centered
squared contraction <=2^(k-l). Conditional expectation onto the
respective flat or direction cannot increase the squared norm.
The two centered deviations are orthogonal by conditioning on x.
The last inequality uses 0<=g<=1. Thus the fraction with
p(x,S)<mu/2 is <=8/(J mu), **not** 8/(J mu^2). This distinction
is necessary for the example in Section 1.

At a fixed S,x,z0 with p>=mu/2, in

    T = ceil(256 (n+1)^2 / gamma)

independent trials the correct count exceeds T gamma/4 and the
incorrect count is less than T gamma/4 except with probability
exp(-Omega(T gamma)). For example for correct count C use
E[2^(-C)] <= exp(-T gamma/4), and for incorrect count D use
E[2^D] <= exp(T K/J) with K/J<=gamma/16 eventually. Markov's
inequality at the stated threshold proves the two claims.
The counts need not be independent of each other. In particular
the cost here is inverse **first** power of the hit probability.

As in Q135 take n^2 independent S per direction. By (145.4), the
union bound over bits and Markov, each S has probability at least
3/4 eventually of having <=N 2^(-floor(lambda r)) deficient
records for any bit combined. The probability of no such S, or
of any undesired trial failure on a nondeficient point across
all spaces, directions, bits and all z0, is exp(-Omega(n^2)).
Compute actual vote counts on every record for every z0 from
the tables. Choose the first S with at most that many records
wrong somewhere (count ties as wrong), and override all the bad
records exactly. There is no need to know g, mu or the set of
deficient records. Use the fallback of Section 5 on failure.

## 4. Literal cost

Use Q135 Section 5 with eta=lambda beta/8 in the Q32 chart.
The dimension l fits with slack. For a trial in one coset and
one fixed t, each of the two membership bits is an OR over the
K entries. For a given entry and bit of its proposed label,
multiplex the corresponding bit across the J slots by XORing
the predicates 'actual slot is i AND this bit is one'. A blank
entry has a separate presence bit; multiplex it as well.
These predicates use the bit of Q at the **actual** i,t,z0
with the fixed shift for that candidate slot, and the known
affine XOR on z. There is no noninjective pinning of the input
of Q. Q135 Section 5's completion of the external affine query
to an injection is common to all trials and all slots. Thus
Q134 gives cost J (L+1) 2^o(n) per multiplexed bit, including
the affine guards. The XOR can be a threshold at one because
the guards are disjoint.

Only **after** multiplexing compare the label to B_A(u)+b v_i.
This target costs poly(n)(H+J) per use: look up the reference
table on u and the shift table on i. Charging another copy per
list entry is allowed. A copy of the H-entry table **per slot**
is not. Use balanced equality, and Q141 Section 3's small
residue cycles for each large OR and comparison of the two
counts across trials. There are only constantly many nested
large threshold operations. Each costs poly(n) overhead times
the sum of its literal input costs, including any repeated
terms. The local register of floor(eta n/16) bits supplies the
labels, including the endpoint sort's fixed reservations.
Gate each slice by the actual t and sum across disjoint slices.

Thus the entire price for the exact label including override,
up to 2^o(n) factors, is at most

    2^(n-k) T K (H+J(L+1)) + N 2^(-floor(lambda r))
                 <= N 2^(-lambda r+o(n)).                       (145.5)

Indeed J L=H, T K<=2^((1-lambda)r+o(n)), and k=h+r.
With b0=floor(eta n/16), Q135's remaining routing cost is
bounded by poly(n) times N 2^(-b0/2) plus the label price
times poly(n) 2^(5b0). Both fit the stated target length with
slack. Use Q32's verification, positive padding by identities
of lengths two and five, the public maximum with s(n)+6 for
n>=2, the n=0 empty case and n=1 parity convention. For fixed
finite startup sizes canonical enumeration is possible.

## 5. Whole laws and first missing step

Preallocate the responses even for rejected choices of space,
with random quotient origin as in Q135 Section 6. At a fixed
call position the challenge is uniform F,A_i. Complete the
geometry conditional on F as there; independently sample v_i
and recover A=A_i+v_i e_i^T. All sibling calls can now be made
with the required shared base and fresh independent private
coins using the two supplied spellings. No successful event
or choice of list index is conditioned on. Thus changing one
complete answer costs its joint gap at enlarged polynomial
size. There are only poly(N) such positions. Charge bounded
rejection exhaustion and the probability of failing the checks
at both endpoints before using the padded original on failure.
This gives negligible gap even after any polynomial fresh-call
hybrid, with exactness on every tape.

For table-only responses the pre-fallback laws coincide exactly.
The padded-source fallback need not coincide, but it has negligible
mass. For literal equality of laws one also needs a common fallback
or a deterministic successful schedule. **Neither is presumed.**

**Gap.** Give an actual bounded algorithm for Section 1 on general
sources, or replace it. The list is for a random projection of a
table, not a list obtained by composing a private word and then
retaining that private word. Directly tabulating J^(-1+2 lambda)
of the H rows takes roughly H J^(-1+2 lambda) entries before
polynomial factors, exceeding even the combined K L by a factor
of order J^lambda. No efficiency conclusion follows from knowing
that the labels can be evaluated off-line.

## 6. Check

Base 146675c plus the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_bundle_hits.py

[Script](check_bundle_hits.py), [raw counts](bundle-hits-results.json).
For J=4 enumerate every row string, mask, changed column, shift
and slot, using address-dependent deterministic lists including
blanks and repetitions. Both count identities held in all 64
row/slot cases, with 1,048,576 underlying trials. The four-bit
geometry check used 40,320 affine frames, with mean hit 1/14 and
the two variance contributions 1/784 and 13/10584. The script
also checks 16 full address bijections and 99,728 rounding and
leading-price cases. These small cases test the algebra, not the
existence of a proposer, comparison or asymptotic circuit costs.

## 7. A single positive linear objective

There is an equivalent algorithmic target up to changing lambda.
Keep L and the geometry. For some fixed rational 0<nu<=1/4
produce just **one** word (or blank) with the same comparison
requirement, and mean score at least 2^(-floor((1-nu)r)).
For a word with chronological row matrix Q the score is

    <D,Q>,     D_((u,z),y) = [first_r(y) = first_r(z) + B_A(u)]/N.

The bracket is binary equality after bitwise XOR. Blank scores
zero. This is a fixed nonnegative price for the question, not
a signed price chosen later in a boosting procedure. A uniform
translation has mean score 1/J. The target pays a factor of
at least J^nu more. No score threshold is imposed separately
for every mask. With one word use Section 1 with lambda=nu/2;
the stated bounds hold even allowing its full list size.

Conversely choose the best-scoring entry from a supplied list
by enumerating the N addresses, breaking ties in list order.
The best entry has score at least the fraction covered by the
list divided by K, counting a blank list as zero. Consequently
the mean score is at least gamma/K, which is at least
2^(-floor((1-lambda)r)) by the floor inequality. This selection
uses only common data in addition to the compared response.

Here is a concrete procedure for searching *implicit* families.
For each F,A make any polynomial-size menu of public rational
path graphs as in Q141 Section 1, all signs positive, length
cap L, computed in bounded poly(N,s) from the table and question.
At each node cache the expected suffix matrix. Choose the root
with largest expected price. Starting with U=I, take a child
edge G maximizing <D,U G M_child>, update U to U G, and repeat,
where M_child is its cached matrix. At every step the current
price is the weighted mean of those being compared. Thus the
final **actual word** scores at least the largest root mean.
The denominators and running time are bounded as in Q141 even
at this larger L since all the paths are acyclic. One may fit
the menus to A and P before this computation. In particular
there is no need to have a pilot that represents P itself, or
to preserve several moments at once. The pilot or the resulting
path still has to beat the stated average; the maximization
rule alone does not ensure this.
