# Q75: private reuse with unrelated companions

20 December 2026. [Checkpoint](open-checkpoint.md). December B,
N=2^n, rightmost first. **Keep the reduction, not a full issuer.**
I checked [Q75](../open-cycle.md) Sections 4-5. Below is a way
to use an actual joint batch algorithm **without either marginal
promise, without any shared-key comparison, and with a random
target slot**. It uses a different physical packing. Section 5
gives an unconditional issuer in that model with an explicit
gain/reuse tradeoff; the gain at fixed exponent saving is still
too small. Section 6 records where signed amplification applies.

## 1. Audit

**No blocking issue found.** Use independent randomness at distinct
link batches throughout. Write F=2 T V^2 and K as in Q75. In
Section 4 the switch gives the entire public tape, not just the
bank. Regenerate all other responses with their own independent
coins on precisely that tape, including on the simulator side.
One side then costs

    a = 8 F K beta + (5 T V + 8 F K) eta.

The statistic for the utility switch has range two. First compare
with the supplied key, then use only H in the simulated statistic
and replace R(z) once. This loses at most 2(beta+eta), not a
factor M more for an individual address. The simulator may choose
the public tape as a function of its argument. Average the bank
and response *jointly* in defining f_m.

In Section 5 the two coefficient seeds are shared exactly at guard,
digit and q links. At coordinate links a fixed choice of gate and
branch just picks two independent draws at distinct boundaries,
also for T=2. Install both supplied mask seeds in their neighboring
uses. Other simulated calls can be filled from the resulting draw
array. No invocation is selected based on its guard or success.
After the last switch the target row's private draws occur only
through its Y's. The other keys and complete shared context can be
held fixed in the ideal relabeling. Reverse at the other source.

Read Section 5's marginal condition pointwise in the input tuple,
with the law common across calls (not necessarily across addresses).
This justifies integration over one response and its bank even
when the public q inputs at other slots are fixed. Replacing q
in the accuracy proof is only on this reduced experiment, not on
the full transcript with q seeds present. If the marginal were
only averaged over independent companions that step would require
more work; Sections 2-4 below supply an alternative. With the
original split, ceil(I/r)<=2I/r and r+J<=2J, so the claimed
2^(h-(lambda-alpha)b+o(n)) price follows, also at lambda=1.

## 2. A weaker sufficient joint interface

**Conditional reduction.** Take Q75's (75.1), ordinary R, delta,
M, reader and option accounting. Fix 0<=alpha<lambda<=1 and use
the same r and D_* budget as in its Section 5. Require just:

* One bounded joint issuer, with iid four-seed tuples in the r
  slots, printing one shared bank and all responses. Use the same
  protocol and fixed public option layout at every call. Average
  gain >=delta at an independent uniform slot and uniform address.
* For an independent uniform slot p, compare this whole output
  with Sim(p,H(s_p),(s_i : i!=p)), giving the test p and **all**
  keys. Sim is bounded, defined for all tables and other keys.
  Require negligible gap beta at enlarged nonuniform poly(N) size.

No separate sampling of any marginal, or independence of a
response from companion data, is required. All coins of the joint
issuer can be private except what it prints. Subject to this
construction problem and Q75's ordinary generator input, this
gives SC at every fixed xi<(lambda-alpha)/4. No generator is
assumed to support any form of private setup reuse.

Use the actual n/4<=h<=n-3 and set

    b=floor(h/4), J=2^b, I=2^(h-b) >= J^3.

Invoke the interface at virtual n0=4b, h0=2b, so its I0=J and
M=2^ceil(log2(256 J n0^2/delta)). Thus n0=Theta(n), log M=b+o(n)
and all polynomial size and negligible scales transfer. Use
n1=max(n,n0) in V,K and estimation counts. Put

    r=min(J,ceil(M^lambda)), L=2^floor(log2 r).

Then L<=r<2L, log L=lambda b+o(n), and L^2 divides I. Identify
actual rows with (g,u,w) in [I/L^2] x GF(L)^2. A public class
is just (u,w), repeated over all g. For each class draw independent
public guard and digit streams, and fresh public q pairs for the
respective trials, shared only within that class. Use a single
independently estimated D. Compute the first representative of
each name j in D passing the guard **per class**. Do not select
which calls to issue by these results. All private boundary and
cycle draws remain fresh per actual row as in Q75.

Assign distinct field slopes c to all 8 F K individual calls,
including every link and repetition. This fits eventually since
8 F K=2^o(n). At slope c issue one batch per

    (g,w+c u),

with its L actual lanes indexed by u. Add r-L fresh independent
dummy tuples and apply an independent uniform cyclic shift of
the r lanes to physical slots per batch. Ignore dummy responses
in reading but retain them for the comparison. Two facts:

1. In one batch all input tuples are iid. Even the public pairs
   are now from distinct classes.
2. For a fixed row, **no companion class repeats** across its
   calls. For a companion (u',w') one has u'!=u. Two incidences
   would imply (c-c')(u-u')=0. Thus conditional on the target
   row's own draws and D, integrating out the rest gives independent
   iid companions and a fresh uniform slot at every call of this
   row. This is a marginalization statement, not conditioning
   on the other classes' public data or coverage.

The second fact uses fixed source words and the public schedule:
neither the branch nor any operand position is picked by a
companion's address choices. Reuse across different g does not
affect the statement for one row.

## 3. Comparison and utility with these batches

For one row and one switch, use the supplied p to fix the unique
shift taking its lane to p. Fill **every** lane from the supplied
tuple vector. They occupy distinct draw variables. Propagate
public draws to all other uses of each class, including other
blocks, and private draws to both incidences wherever used.
Complete remaining draws independently. Recompute representatives
and the rest of the context, including previously simulated calls
for this row, using fresh batch coins. Insert the supplied entire
batch. No other batch requires its private randomness or consumes
its output. This proves the switch with the random-slot bound,
not r times that bound.

After switching the row, no companion input to its simulators
uses a private draw of that row. Replace its private R streams
once per variable. At a guarded address m the even-parity
constraint of Q75 depends only on the active transition and q;
the other branch is unrestricted. At an unguarded address both
are unrestricted. Uniform boundary names admit exactly Q75's
coordinate relabeling (complement commutes with it). Hence the
entire ideal law agrees for equal row answers, keeping all other
inputs fixed. More explicitly, it can be sampled given only the
row answer table U and other rows' sources: at each guarded m
use any canonical list of product C^U(j(m)) for the active letters
in generating the ideal Y's, including **unselected** addresses.
Unused letters are not simulator inputs. Supply these Y's to
the joint simulators with the companions' unchanged keys. This
defines a channel on arbitrary U. The one-side bound is a from
Section 1; telescope over rows before verification.

For utility let f_m(y) be the expected target sign in the joint
simulator, averaging p, fresh iid other tuples and simulator coins.
Apply [Q74 Section 1](../triangle-reader.md) to the iid experiment
with random slot: estimate the ordinary gains by independent
whole batches, reading one random slot in each. The same range-two
bound gives |D|>=delta M/8 and g_m>=delta/4 on D except with
probability <=2 M exp(-100 n1^2). Switching and replacing R(z)
gives fhat_m({m})>=g_m-2(beta+eta)>=delta/8 on good D.

Transfer just the event of a wrong answer in one row. After the
switches, integrate away unrelated releases and all companions
by fact 2. Conditional on the target Y's and its own public data,
the sign means are now f_m(Y_i) independently across the links.
Only now replace one stream of each target q by a uniform table
at cost F K eta; no q seed is needed. The Q75 eighth moment
therefore applies literally: on a passing address in D the mean
is at least (delta/8)^8/2, and off the passing set it is zero.
Repetitions are independent conditional on the fixed boundaries,
guard and digits in this reduced experiment. For coverage use a
separate union bound over L^2 classes, not conditioning the
switches on coverage. In Q75's rho take n1 in the sampling tails,
n0 in J exp(-16 n0^2), multiply the coverage term by L^2, and
use a instead of a_*. All terms remain negligible. The raw
two-sided gap is <=2 I a, plus twice the failure bound for exact
verification and fallback. Finite draws can use n1^2-bit reductions
with additional poly(N) 2^(-n1^2) variation.

## 4. Physical lookup: do not copy a bank per class

The issue is reading an option bit of the form

    B_(g,w+c u)( m_(u,w)(j) ).

At each fixed m, two predicates suffice:

* Is m the selected representative for class (u,w) and name j?
  Store per class a valid flag and the unique name of m if valid.
  Scan L^2 classes, using equality on (u,w) and the stored name.
  Missing names can give no hit, with a fixed default.
* Is the bit at m of bank (g,w+c u) one? Scan I/L batches. For
  fixed c multiplication is binary linear, so these index tests
  have bounded fan-in depth O(log n). A field representation can
  be fixed in poly(N) time by enumerating monic polynomials and
  checking divisibility by smaller-degree polynomials.

Each scan is a disjoint union. Emit the same designated cycle on
each hit and concatenate, costing poly(n) per item. AND the two
whole products by the usual constant-copy commutator; concatenate
over m since there is at most one hit. This charges **a sum** of
the scan lengths per m. Default zero handles missing representatives
until final verification. Public q and guard lookups are no more
expensive. Select row-specific responses (including the shift)
by an I-entry scan per option, and use [the packed controls
rule](public.md) Section 6, including both branch bits and all
permutation choices. The Q75 decoder adds 2^o(n). Total price:

    2^o(n) D_* [ I + M ( L^2 + I/L ) ]
        <= 2^(h-(lambda-alpha)b+o(n)),

since I>=L^3. Everything including checking every address and
state is bounded poly(N). The rest of Q75's handoff is unchanged.
In fact any fixed linear b with I>=L^3 works: for lambda<1/3
one may take b=floor(h/2) and retain the original saving up to
strict slack. At lambda=1 the conservative split above works.

## 5. An actual reusable private bank, with a rate loss

**Proved, unconditional.** For arbitrary known columns
Y_i=H(s_i), choose 1<=d<=r; split the r slots into d fixed groups
of sizes floor(r/d) or ceil(r/d). Independently sample a fair
sign a_i per slot. Print one column per group G:

    B_G(m) = sign( sum_(i in G) a_i (-1)^Y_i(m) ),   sign(0)=+1.

Print a response selecting its group column and outputting sign
a_i B_G(m). This is one controlled five-cycle or identity on
the negative sign, with the polarity encoded by swapping the
two letters. Allow all d options, one fixed reader. Generation
cost is O(r M) sign additions plus computing the given H's.
The bank has d M bits, and the per-slot index and polarity take
O(log(d+1)) bits. The entire joint publication has **exact**
simulation: insert the supplied Y at the target, compute the
others from their keys, and execute the same algorithm. This
works for every tuple, including repeats, and every target.

For any fixed inputs and address, in a group of size k the
expected signed gain of each member is

    c_k = binom(k-1,floor((k-1)/2)) / 2^(k-1).

Indeed condition on the sum S of the other k-1 independent
signed entries. Averaging the remaining sign gives
(sign(S+1)-sign(S-1))/2, equal to one only at S=-1 or 0.
Exactly one is attainable by parity. In particular c_1=1 and
c_2=1/2, including ties. Thus the mean at the slot conditional
on **all** labels is c_k (-1)^Y_i(m), even though the joint bank
can depend on every label. The gain is Theta(sqrt(d/r)) by the
central binomial estimate. This is sublinear preprocessing per
slot for d=o(r) and needs no unprinted reconstruction data.

More generally this packs d groups of one-use **single sign
column** channels: independently generate each whole sign column,
then apply the above operation and discard the individual
transcripts. If the single-use output is simulatable given its
Y, the same switch works for the complete batch with its
one-use gap (regenerate all other columns independently).
Conditional on the generated columns the same calculation
multiplies their original gains by c_k. This is not a switch for
arbitrary reused secret coins.

**Limit.** At the intended scale log M=b+o(n), d=M^(alpha+o(1))
and r=M^(lambda+o(1)), the gain is only
M^(-(lambda-alpha)/2+o(1)). Taking d/r subpower-small can meet
the weak gain, but loses the fixed exponent saving. Even using
the exact linear sign mean, the product of eight independently
issued signs pays the eighth power; the usual squared inverse
margin repetition count has order (r/d)^8 up to subpower factors.
This construction does not close Q75. No optimality claim.

## 6. Optional signed version

**Conditional refinement.** With the ordinary local Boolean
generator already used in [Q9 Section 2](../common-affine.md),
Section 2 also suffices with beta <= N0^(-epsilon) at every
enlarged nonuniform polynomial size, N0=2^n0, any fixed
epsilon>0. Keep eta negligible. This addresses comparison only,
not the gain loss in Section 5.

Use [the signed proof](five-audit.md) Sections 2-4 with the
conservative split b=floor(h/4). For its auxiliary generator
take a constant axis count s so large that

    4/s < min(lambda,2 epsilon),   52/s < lambda-alpha-4 xi.

The Q9 raw garbling, axis generator, degree d0, t=ceil(log2(n+2))
and graph of 2^(d0 t+1)-1 vertices are unchanged. Each row has
its own independent shares and edge seeds. Conditional on all
these inputs, issue every vertex, offset and repetition through
Sections 2-4 with fresh **complete** environments, including D,
classes, shifts and batches. Pad the scalar lists to a common
even T<=2^(4b/s+O_s(log n)) with the common public digit
schedule, as in the axis construction. Thus 8 F K<L eventually.
The one-row switch cost a, even summed over 2^o(n) offsets and
repetitions of a vertex, is <=N0^(-epsilon/2) eventually. The
one-row failure bound before verification is o(1); majority of
2 n1^2+1 fresh repetitions gives negligible error, uniformly
over fixed legal vertex data. Union bound after majority only.

For the signed proof the channel at a vertex now **contains every
row's transcript**, not just the changed row and public data.
Fix all other rows' outer inputs and shares. Section 3 gives its
simulator on arbitrary U for the changed row with these fixed
auxiliaries. There is no need to reconstruct other responses
from the printed bank. Conditional independence across vertices
is intact. Thus in the stopped expansion of five-audit Section 4
the signed product estimate applies at N0^(-epsilon/2), since
N0=N^Theta(1). In each completed term the <t exposed share
vectors and their incident seeds are independent of the changed
row's original input. The complementary tree masks are used
only through U at simulated vertices; replacing them and
splitting the remaining sum needs just the one raw garbling and
the fixed auxiliaries. The final ordinary replacements and Q9
garbling comparison therefore apply without any new input to
the simulators. Use verification only after this comparison.

For price, the local 32-class transition readout excluding the
product over T costs 2^o(n) above a call. Multiply padded 32-state
permutations by a balanced tree: an entry uses an OR of 32
two-input ANDs per level, depth six. Thus at most O(T^12)
commutator copies per entry, or conservatively T^13 times
2^o(n) including the T lists. This spends <=52 b/s+o(n)
extra bits in the log price, as budgeted.

**Verdict / first open step.** The transverse packing and
random-slot reduction are sufficient conditional transfers.
Still needed: an iid batch issuer of Section 2 with
delta>=2^(-o(n)) at fixed alpha<lambda and the stated comparison
(or the signed version). No new premise or unrestricted sampler
is claimed.
