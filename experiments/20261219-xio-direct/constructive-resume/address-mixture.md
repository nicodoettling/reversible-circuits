# Q203 followup: mixture progress, two-address extraction and a separator

Role 2 on 146675c with direct drafts.
[Audit](address-checkpoint.md), [Q203](../address-fit.md),
[Q198](../whole-history.md), [contract](../plan.md).
**Unconditional bounded algorithm and stopping certificate.
No general guarantee of finding a new high-price word.**
All decisions use the table, not a preferred spelling.

## 1. Contest and initial law

Let N=2^n, P the forward table and D the Q198 probability
law of pairs (x,y) with y!=P(x), of polynomial bit length.
Write w_x=sum_y D(x,y), allowing zero rows. Take
h=max(n,1,original polynomial source bound) rounded up
publicly. If the bound was <n, this just permits some
extra physical slots in Q198, still polynomial in n.
Use the same positive distinct-wire NCT letters G with
unordered controls and a no-op removed at printing.
W is chronological, printed rightmost first. For the
forward graph put

    I_x(W) = [W(x)=P(x)],
    s(W) = sum_x w_x I_x(W) - sum_(x,y) D(x,y) [W(x)=y],
    b = 1/64.

In particular -1<=s<=1. A response here is a **single**
literal forward W of length <=h with s(W)>=b. No signed
vote or auxiliary mixture is needed for the output.
Work is polynomial in N at fixed polynomial caps.

Use any dyadic epsilon=2^(-k) in (0,1/8] with inverse
polynomial in N. Set

    a=epsilon/8,   C=N/a,   tau=1+epsilon,   eta=epsilon/(8C).

Let U be uniform over the N XOR translations. Use one
NOT or a blank per wire and pad to h. Its exact endpoint
probability on every row is 1/N. This uses the full
ordinary alphabet, not an extra macro letter.

Take one fixed polynomial-bit, polynomial-size starting
policy Q_base as in Section 3, for example
the actual stalled Q203 law, padded by no-ops if needed,
or the independent uniform law from scratch. Initialize

    Q = a U + (1-a) Q_base.

One can also start with Q_base=U. Keep the translation
floor at every stage; Q need not have full *path*
support. Only endpoint support is essential. For a
strictly positive starting law the unpadded paths keep
positive mass. This procedure does not assert that a
Q203 stall remains stationary after adding the floor.

For each current law recompute

    p_x=E_Q I_x >= 1/C,      F(Q)=-sum_x w_x ln p_x,
    c_x=w_x/p_x,             H(W)=sum_x c_x I_x(W),
    Z=sum_x c_x,             pi_x=c_x/Z.

H always uses the **current** p. It has E_Q H=1 and
0<=H<=Z<=C. The posterior law of the word in Q203
has density H with respect to Q; call this law R.
This uses the per-input normalization before summing.
For any competing word law B,

    -d/dt F((1-t)Q+t B) at 0 = E_B H - 1.                       (M1)

In particular for B=R the derivative gain is Var_Q(H).
All actual decisions below use rational arithmetic; one
does not estimate logs or assume that a memory refit
captures this variance.

## 2. Iteration and exact decrease

Each turn try a polynomial menu of proposed words and
laws as in Section 3, including Q. Test the actual
expected score and extract by conditional means when
it is >=b. Also run the two-address tests below. An
extracted W with s(W)>=b ends the search. If instead
a literal W with H(W)>=tau is found, update

    B_W = a U + (1-a) pointmass_W,
    Q <- (1-eta) Q + eta B_W.                                   (M2)

Use fixed ties. A candidate need not have positive Q
mass. There is no acceptance test using an appeal to
future improvement. If no test supplies either kind
of word, stop at the current law and return the
certificate of Section 4, not a claim of success.

To prove progress write r_x=p_x(B_W)/p_x and
d=sum_x w_x (r_x-1). Then 0<=r_x<=C and

    d >= (1-a)(1+epsilon)-1 >= 3 epsilon/4,
    sum_x w_x (r_x-1)^2 <= C (1+d).

For the second inequality expand the square, use r^2<=C r
and d>=0. The log increment has argument 1+eta(r_x-1)
with |eta(r_x-1)|<=epsilon/8. Hence

    F(Q)-F(Q_new)
      >= eta [d - eta C(1+d)]
      >= eta epsilon/2 = epsilon^2/(16 C).                     (M3)

Here ln(1+y)>=y-y^2 for |y|<=1/2. The floor is preserved
exactly by (M2). Since 0<=F<=ln C, a safe turn bound,
including a possible final miss, is

    floor(16 C ceil(log2 C)/epsilon^2) + 1.

This works for proposals depending arbitrarily on the
current history, within the work bound. It also works
if no Q203 row-policy update was possible at any time.

## 3. Second moments choose a literal word

A proposal B is an explicit word, a polynomial-size
rational mixture, or any nonnegative normalized law
with the needed prefix sums. In particular allow public
polynomial-size acyclic word generators with rational
transition probabilities of polynomial bit length, and
conditioning on accepted paths of a polynomial-state
deterministic machine. Restrict to <=h letters, padding
internally by blanks. Proposals and their bit budgets
must be bounded polynomially including after feedback.
No proposal is carried into (M2) except for **one**
extracted word.

For each prefix compute the unnormalized B integrals of

    1, H, s, H^2, H s, s^2.                                    (M4)

Both H and s are sums of functions of one labeled input
and its endpoint. For a product of two such terms,
propagate the corresponding ordered pair of inputs
through the **same letters and the same generator path**,
using an edge probability only once. Include diagonal
input pairs. Sum with the appropriate coefficients
and signs at the terminal. Condition on a prescribed
prefix by allowing only its letters in those layers.
Sums for a fixed pair are ordinary forward transfers.
For example, for E layered generator edges after adding
any cell machine, one fixed pair needs O(E N^2) rational
operations (two current endpoints). Recomputing for
all N^2 initial pairs at each of <=1+h |G| prefixes
per extraction is polynomial. The single-address
law of Q203 is used as a proposal here, not as a
replacement for this joint calculation.

Basic tests are E_B s>=b and E_B H>=tau. In addition
use the following table of ratios, one row at a time,
where E=E_B. Skip zero denominator.

    predictor   nonnegative weight   ratio                         target
    H           H                    E H^2 / E H                   tau
    s           H                    E (H s) / E H                 b
    H           1+s                  (E H + E (H s))/(1+E s)       tau
    H           1-s                  (E H - E (H s))/(1-E s)       tau
    s           1+s                  (E s + E s^2)/(1+E s)         b

A ratio >=target supplies the indicated word by
successively choosing a next letter with conditional
ratio at least the previous one. Indeed child numerators
and denominators separately sum to their parent values;
zero denominator means the nonnegative weight vanishes
on that child, so its numerator vanishes too. The full
word has positive weight and its predictor is the final
ratio. Negative numerators are allowed. Equality at
the threshold is sufficient. This is a deterministic
way of using a tilted law without ever building its
next policy.

There is an extra mixed test **not** assuming a bounded
pointwise price H<tau on an unexplored support. Compute

    E_B [(tau-H)(b-s)].                                         (M5)

If nonpositive, choose next letters keeping the
conditional expectation nonpositive. At a leaf with
both H<tau and s<b the product would be strictly
positive. Thus one of the two exits is available,
even if the other factor is negative. In contrast
neither tau-H nor b-s is generally a legal weight
for the ratio argument.

### Read out individual events, not just H

Also use either predictor on every conditional event
of positive mass of the form W(x)=z (all x,z). This
uses only two-address contractions for H and s. More
generally take the atoms of any chosen polynomial
partition by a small deterministic machine, for example
state and next letter at a given cut, or states of a
fixed number of point tracks at prescribed cuts. The
additional machine must fit the polynomial state bound.
The price and score tests here are conditional **mean**
tests; a conditional H^2 at W(x)=z could require a
third address and is not needed. One may run (M4)
inside separate, explicitly budgeted cell generators.

### Specialization to the actual law

At B=Q, the first ratio is 1+Var_Q(H). Consequently
variance >=epsilon already buys (M3), without lifting
the memory by one more address. The second ratio is
the **actual mean score under R**. It is not the score
of the Markov projection of R. One may also separate
the contributions to R by taking the Q conditional
on a fixed I_x=1. These computations use the stalled
law even if it is quite far from a distribution on
fully correct spellings.

## 4. Explicit separator on a failed turn

The following data are all public rational numbers or
vectors computed on the final turn. Write p(B) for the
N-vector of agreement probabilities of B. Always
include the tested point masses, the laws themselves,
and all positive-mass conditional laws actually tested.
Also include the normalized tilts B H, B(1+s), B(1-s)
where the corresponding **H ratio** was tested. Let K0
be the convex hull of these agreement vectors, including
p(Q). All these vectors require at most a two-address
test plus any already specified cell machine.

On a failed turn the single vector c and threshold tau
satisfy

    c >= 0,    c . p(Q)=1,
    sup_(v in K0) c . v < tau,     c . 1 = Z > 128/65.           (M6)

Indeed each upper inequality is the failed mean test,
or exactly the appropriate ratio. For the last bound,
the current score is <b. A wrong answer has loss at
most one, so sum w_x p_x <(1+b)/2=65/128. Cauchy
gives Z >= 1/(sum w_x p_x). The all-ones vector is the
agreement vector of the true word, independent of which
spelling was supplied. Thus the hyperplane separates
a known attainable point from the indicated convex
hull by a strict **constant** gap even at epsilon=1/8.
In probability normalization,

    sup_(v in K0) pi . v < tau/Z < 585/1024,    pi . 1=1.        (M7)

Equality in the numerical upper threshold is not
needed. The next pricing problem is explicit: any word
with pi-weighted agreement >=tau/Z suffices, regardless
of its score against the original rivals. The original
criterion s>=b remains independently available.

One can retain every generated literal word for retest
through all subsequent turns. Include all translations
as separate words and Q_base as a law. In that case
the separator covers their entire agreement hull **at
the final prices**. This takes at most the turn bound
times the per-turn number of new words, plus N+1, in
additional tests on a turn.
If prior generated policies are also retained, charge
their complete representations and retest them to make
the same statement. For every v in K0 with positive
coordinates, concavity of ln gives

    F(Q)-[-sum_x w_x ln v_x] <= c . v - 1 < epsilon.            (M8)

This extends by ignoring zero-weight rows and taking
infinite cost for a zero hit on a positive row. The
stationarity is only against the specified hull; it
cannot be transferred to all words of positive B mass.
In particular a fixed positive proposal on all words
has not been searched by evaluating its first two
moments.

**More information on the same stalled law.** Put
R(W)=Q(W)H(W). Now

    d(R||Q) <= ln E_Q H^2 < ln(1+epsilon),
    TV(R,Q) <= sqrt(Var_Q H)/2 < sqrt(epsilon)/2,

by Jensen under R (zero H never occurs there) and
Cauchy. These bound the word marginal, not the joint
law with the selected address. On each tested partition
C=C(W), for every atom z,

    R(C=z) <= tau Q(C=z),     TV(R_C,Q_C) <= epsilon.            (M9)

For positive atoms use the failed H conditional mean;
for null atoms use absolute continuity. Sum positive
mass differences for the second bound. In particular
this holds simultaneously for the endpoint law at
each x if all individual event tests were made.

Let J_xy=Pr_Q[I_x=I_y=1]. The hit-event versions of
these tests give a matrix inequality, entry by entry,

    (J c)_x = p_x(R) <= tau p_x(Q),
    sum_x w_x (p_x(R)/p_x(Q)-1) = Var_Q H < epsilon.            (M10)

No conditional independence of hits is used here.
Taking each diagonal contribution alone gives
p_x(Q)>w_x/tau for positive w_x, since all p_x(Q)>0.
For any tested proposal the failed first ratio also
gives E_B H^2<=tau E_B H, even when E_B H=0. The mixed
test yields

    E_B (H s) > tau E_B s + b E_B H - tau b.

All are actual stopping inequalities. None says that
R is close to a law of genuine paths.

## 5. Bit lengths, memory and fallbacks

There is no iterative substitution of a normalized
posterior or of a freshly fitted rational generator
into itself. After j steps write

    Q_j = a U + (1-a) [
            (1-eta)^j Q_base
          + sum_(i=1)^j eta (1-eta)^(j-i) pointmass_(W_i)].

The replay list has polynomial length by (M3). A
common denominator for the dyadic coefficients including
the translations uses O(n+k+j log2(1/eta)) bits.
For a rational Q_base of the stated public policy
type, clear its fixed transition denominators once;
a path uses each time row at most once. A general
acyclic base works the same by edges. The number of
base paths contributes only polynomially many bits
to sums. The p_x denominators divide the resulting
common denominator. To clear c_x use also the input
w denominators and the product of the N positive hit
numerators. This adds polynomially many bits, not an
iteration-dependent multiplicative recurrence.
In (M4) include the D denominators, square the common
coefficient denominator if needed and clear the current
proposal's edge probabilities. When restricting to an
accepted path set, its positive total mass numerator
in the cleared denominator suffices as the new path
denominator, however small the acceptance probability.
Ratios for conditional choices are calculated from
unnormalized prefix sums, not repeatedly fed into new
edge weights. Every retained word has at most h letters.
All derivative comparisons are rational; the logs
are solely in the progress proof.

The explicit mixture has a polynomial acyclic generator
by one initial component choice. When the base is a
deterministic-memory policy one can instead implement
Q_j with deterministic pre-letter memory if desired:
store the trie of the current atoms including translations,
and the base state. On a trie prefix v, the current prefix
probability is the base coefficient times its prefix
probability plus the total coefficients of matching
atoms. Divide child by parent masses to get the next
row. Outside the trie only the base survives and one
uses its own rows. Specify arbitrary rows on zero
mass prefixes. There are O(h(N+j)) trie vertices;
the conditional ratios have the polynomial bit sizes
just proved. This does not require that a general
acyclic generator admit such a conversion. For a
Q203 base shorter than the new h, deterministic
padding is enough; strict letter positivity on extra
slots is not required in the mixture method.

## 6. Scope

If the current law is already exact, the initial score
test succeeds. If the word price is identically one
on the current support, size bias does nothing, but
(M6) still leaves room for a different proposed word.
On a positive score exit the literal word is exactly
of Q198's type, with the harmless enlarged polynomial
bound. If the requisite contests all succeed, Q198's
deterministic vote and Q110's exact assembly yield
the full B transfer, public length 2^floor((1-1/80000)n)
eventually, same physical wires and equality of whole
words even for unequal spellings. A separator is **not**
a word or an exact fallback.

**First remaining step:** obtain the score exit or
break the current explicit separation (M6) by a new
proposal on each needed turn. The number of accepted
changes, numerical precision, and conversion of a
two-address witness into one word do not need further
hypotheses. I do not have a proof that this last
pricing step always succeeds.
