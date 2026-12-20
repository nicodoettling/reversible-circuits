# Q116. Uniform weak prediction of random block parities

20 December 2026. **Author proof of a general transfer. The weak
predictor is not constructed.** [December B](plan.md), [Q109](
weak-reversible.md). No open cryptographic premise is used.

Q109 requested an edge on *each prescribed set* of addresses.
Here there is **no set or weight given to the predictor**, and
even the comparison game need only have a *random* query. The
tradeoff is a different target bit: one random parity of each
block, with the same mask on all blocks. The queries have a
fixed number of stages, each with a public table much smaller
than the truth table. They are defined from the original short
word; they need not themselves be short reversible circuits.

The main point is avoiding a large stored reference. A mask and
its one-coordinate changes let one read all the bits of a block
relative to a single reference bit. Recover the references by
the same construction on fewer live variables. Neither the number
of references passed to the next level nor their error charge
includes a factor equal to the block size.

## 1. Sufficient task

Use N=2^n, any fixed polynomial size bound s(n), and the usual
positive n-wire NOT/CNOT/Toffoli words (distinct wires, rightmost
acts first). Fix rationals 0<alpha<=1/4 and
0<kappa<=alpha^2/10^6. Put

    r=floor(alpha n/8), J=2^r, a=floor(alpha n/16), E=N/2^a,
    D=ceil(6/alpha),  rho=2^(-ceil(kappa n)),
    L=2^floor((1/2-alpha)n).

Start with a bit of P or of its inverse, still computed from
the same source. A history of length j fixes a target f on
m=n-jr live bits. Read f on n bits by ignoring the last n-m.
An extension has two public fields:

* a uniform affine bijection phi on m bits, writing phi(v)=(u,i)
  with i in the r-bit slot space;
* one independent uniform binary vector M of length J.

The new function on m-r live bits is

    f_(phi,M)(u) = XOR_i M_i f(phi^(-1)(u,i)).                    (116.1)

Use independent extensions to define the random query of any
length 1,...,D. Each has O_alpha(n^2+J) extra public bits.
Eventually m>=n/5 even at D, and 2^(n-Dr)<=poly_alpha(1) N^(1/4).
All functions and tests are computable by scans of the common
table in poly(N,s) time, including on rare histories.

Seek a bounded poly(N,s) procedure given the original spelling,
the orientation, output bit and a query. It gives one ordinary
positive n-wire word of length <=L with a designated output
bit, or blank. A sign of either polarity can be used. The score
of a nonblank is its **absolute** signed correlation with the
query target on the uniform law of *all n bits*, i.e. the
absolute difference of correct and incorrect fractions. Blank
scores zero. The procedure can equally give a whole-action bit
test at price <=L on the actual affine substitutions of Q109,
with a uniform poly(N,s) printer; the proof prices the ordinary
word version explicitly.

* **Utility:** for each source, orientation and bit and each
  prefix length 0<=j<D, except on probability
  <=(rho/16)^(D+1) of random prefixes of length j, require the
  expected score on one fresh extension, including procedure
  coins, to be >=rho. This permits zeros on most last extensions.
  A sufficient alternative is expected score >=rho for every
  prefix. Neither statement requires all masks to work. A simple
  entirely joint sufficient check is that at each positive length
  score >=2 rho with probability >=1-(rho/16)^(D+1)/2 over the
  random query and response: use Markov on conditional failure.
* **Comparison:** at each positive length compare the **joint**
  law of a random query and the full response including blank
  for any two equivalent originals (lengths may differ), given
  both, the orientation and the bit. Require negligible-in-N gap
  uniformly for nonuniform poly(N) tests. Use fresh procedure
  coins. No comparison for adversarially fixed masks, for the
  procedure given a desired subset of the input domain, or for
  learners trained under adaptive weights is needed.

**Conclusion if supplied.** A bounded poly(N,s) compiler giving
exact positive words on the original n wires on every tape, of
eventual common length 2^floor((1-epsilon)n), epsilon=alpha/10^6,
with negligible gap for whole words given both spellings and
poly(N) fresh calls. A table-only procedure gives zero comparison
gap before the negligible fallback. This is a sufficient task,
not a new assumption. No claim is made that performance on the
original bit alone implies performance on (116.1).

## 2. A random parity vote on *arbitrary* smooth weights

For the proof call all histories at depth D viable. Inductively
call a history viable if its expected score on one fresh
extension is >=rho and the chance of a nonviable child is
<=rho/8. If b_j is the probability of nonviability under a
random depth-j history, then

    b_D=0, b_j <= (rho/16)^(D+1) + (8/rho)b_(j+1).

The geometric sum gives b_0<1. Hence the empty history is
viable. The compiler need not evaluate viability.

At a viable history let w be any distribution on the n-bit
addresses, each weight <=1/E. It can depend arbitrarily on
previous attempts at this node. Collapse w to masses p_v on
the m live bits; max p_v<=2^a/2^m. Choose a fresh phi and M.
Write H=2^m/J and let p'_u=sum_i p_(phi^(-1)(u,i)). Then

    E_phi sum_u |p'_u-1/H| <= sqrt(2^a/J) <= rho/8                (116.2)

eventually. Indeed two distinct points go to uniform ordered
distinct points (extend a nonzero difference to a basis, then
translate). Thus their chance of sharing a row is
(J-1)/(2^m-1)<=1/H. Expanding the second moment gives
E sum (p'_u-1/H)^2<=sum p_v^2<=2^a/2^m; apply Cauchy-Schwarz.

Request J responses on the extensions (phi,M+e_i), one per
slot. Orient each by its **uniform** correlation, using the
common table and a fixed tie. For blank use an independent
constant fair bit. For x=(v,z), phi(v)=(u,i), use the response
for slot i at the full address

    (u,(i,z)+c),

where c is one independent uniform string of length n-m+r
shared by this trial. The trial predicts f(v) by XORing that
response bit with the one reference f_(phi,M)(u). For now
use the true reference. This is correct exactly when the
response agrees with f_(phi,M+e_i)(u).

Fix phi. For each x the mask M+e_i has the same uniform law
and the last bits in the probe are uniform by c. Thus the
expected signed correctness is a function g_phi(u) in [-1,1]
independent of i,z. Its uniform mean over u is precisely the
expected score conditional on phi. Independence of errors
across x is neither needed nor true in general. By (116.2)
the expected w-correlation of a trial is >=7 rho/8. Discarding
the contribution on nonviable child histories (phi,M) costs
at most rho/8, **even though the response masks and the child
are correlated**. Consequently

    Pr[child viable AND true-reference w-correlation >=rho/2]
         >= rho/4.                                               (116.3)

The compiler can check the correlation using its table. It
does not send w, c or the reference to the response procedure.

## 3. Learn with true references, print with recursive ones

At each nonterminal node run T=ceil(1024(n+1)/rho^2) rounds.
Start with uniform w. In each round allow
K=ceil(32(n+1)^2/rho) independent trials. For each trial also
run the construction recursively on its **one** child (phi,M),
without any changes to its live bits. At depth D print the
actual target bit by XOR of its true row indicators. Return
a failure symbol on exhaustion at this node, never a private
source as an internal answer. A failed child discards only
its parent trial. Preallocation does not expose future trial
coins to the training algorithm.

Choose the first trial with successful child and measured
true-reference w-correlation >=rho/2. For the weight update
and training use the **true** reference, regardless of earlier
child prediction errors. For printing use the returned child
formula on (phi(v),z)=(u,i,z), not on the shifted address
used for the slot response. The true child ignores i,z.
All these substitutions are affine bijections of n bits.
Check the realized child error counts on their actual tables.
There is no need to test that the chosen child really was viable.

Here is the quantitative training argument. For the ideal trial
sign g_x (+1 correct, -1 otherwise), multiply w_x by
1-lambda g_x with lambda=rho/8, then rescale to sum one subject
to the cap 1/E, saturating largest entries first. For every
fixed comparison distribution v with that cap,

    KL(v || w_new) - KL(v || w)
        <= lambda sum_x v_x g_x + lambda^2 - lambda rho/2.

Indeed -log(1-lambda g_x)<=lambda g_x+lambda^2. The uncapped
normalization contributes log(1-lambda sum w_x g_x)<=-lambda rho/2.
Capping cannot increase the divergence: log of the ratio of
the new distribution to the uncapped normalized one is constant
off saturation and no larger on saturated entries, where v is
no greater than the new weight. Its mean under v is at least
its mean under the new law, which is nonnegative. After T rounds,
if >=E points have nonpositive cumulative sign, use v uniform on
E of them. The decrease exceeds log N, impossible. Ideal majority
with any fixed tie rule thus errs on <E inputs. As in Q109 use
a common denominator, multiplying by the fixed dyadic denominator
and then by at most the total integer mass in the rescaling
step. More explicitly, on nonsaturated entries the new weights
are their updated integer numerators times (E-saturated count)
divided by E times their sum. The previous denominator cancels,
and bit length grows by O(n+log(1/rho)) per round.

Let B_D=0 and B_j=E+T B_(j+1). The actual printed majority
has at most B_j errors by induction: each printed trial differs
from its ideal one only on a bijective preimage of its child's
error set. Thus the compiler can check the bound at every node,
also on nonviable histories. The same child serves all J slots;
there is **no J multiplier**. In particular

    B_0 <= D T^D E <= N^(1-alpha/32)                             (116.4)

eventually since D<=7/alpha and log2 T=2 kappa n+O(log n).

On every viable history a fresh child on a viable extension
succeeds with probability >=1/2 eventually, by backwards
induction. In (116.3) use fresh independent child coins
conditional on that extension. The per-trial success chance
is at least rho/8. Hence node exhaustion probability is at most
T exp(-K rho/8), negligible even after all bits. All exact
uniform affine choices can be coupled to bounded sampling by
trying n^2 independent binary matrices, with a negligible total
exhaustion charge since each is invertible with probability
>=1/4. Translations are uniform bits. Time is bounded polynomial:
(TK)^D J times polynomial factors, with fixed D. Generation
may precompute even the trials never selected.

## 4. Printed cost and exactness

For any query in Q109 Sections 3-4 evaluate the bit formula
on its affine injection of the live context. Composing with
the trial maps preserves this property, including at the
sibling evaluations and after many recursive calls. In
particular c **translates** the ignored bits; it does not
replace them by constants. Q108 at eta=alpha/8 gives a price
poly(n) 2^(alpha n/8)(L+1) per response. Convert to conditional
cycles, gate each by slot equality, and use linear-price XOR.
Only after summing all J terms XOR in the child once. There
is no need for a clean accumulator. A depth <=100 log2(T+2)+O(1)
majority by Q109 costs O((T+2)^200) copies. For one predicted
bit, prices satisfy

    C_D <= poly(n) 2^(n-Dr),
    C_j <= poly(n)(T+2)^200
              [ J 2^(alpha n/8) (L+1) + C_(j+1) ].

Thus C_0<=N^(1/2-alpha/2) eventually: the response term before
majority saves 3 alpha/4 from 1/2, the terminal term saves at
least 1/4-o(1), and 400 kappa D<=.0028 alpha. A preprinted test
in the variant of Section 1 can omit the Q108 factor. All
exponents count actual copies, not a Boolean circuit with
free fanout.

Apply Q109 Sections 3-4 at alpha as there, from the predicted
bits onward. Each graph query enumerates <=2^(n/2) completions,
paying poly(n) C_0 per completion, then corrects all erroneous
records after summing at cost <=poly(n) n B_0 for both sides.
This is <=poly(n) N/2^floor(alpha n/10000) including the chart
tests. The P7 assembly and verification there give the asserted
common length with slack. Use the same startup and padding rules
(Q109 Section 4, including n=0,1). On actual failure output the
padded original. Every tape is correct.

## 5. Comparison at random queries, not selected queries

Preallocate the entire finite tree, including K attempts in each
of T rounds at each node, all response slots and subtrees and
all original bit and orientation choices. Draw all charts and
masks independently at those nodes. Draw before selecting
anything by correlation, exhaustion or weights. At each fixed
response position the query has the ordinary random history
law of its depth: ancestor masks are unchanged and the last
mask is offset by one *fixed* unit vector.

In a switch of one position, take the challenge random query
as given, not as hardwired advice. Its preceding maps and masks
set the ancestor trial coins along that path. The current mask
is recovered by undoing the specified unit offset. Complete
all other positions using fresh random choices; in particular
keep all the correlated sibling queries. This samples the
conditional tree law, since those public fields were independent
before the offsets. There is no need to sample affine matrix
rejection tapes conditional on acceptance: generate the accepted
maps directly in this coupling, charging negligible discrepancies
for capped sampling. With both sources known, simulate other
responses from the designated sides. All orientations, weights,
checking and printing, except actual fallback, use only common
data. Use a fixed dummy upon final failure. The number of switches
and the enlarged test size are polynomial in N,s, so the gap
is negligible. Then charge both honest fallback probabilities
and telescope over polynomially many independent complete words.
This does not assume comparison conditional on an accepted trial.

**Remaining obligation.** Produce Section 1 responses for arbitrary
short sources. The public masks are genuinely long, though of
length J<=N^(alpha/8), and change the bit being predicted.
Neither a short evaluator of the original bit nor a correlation
on a fixed subset of the original table supplies the required
joint law. The proof uses no heuristic about typical circuits.
