# F1 frozen author proof and rejection v1

Status: proved author claims pending coordinator/referee audit. No security
claim. Group G=GL_d(F_2), d>=2; S={(u,c):u,c nonzero,c(u)=0}. Labels are
unique, s=|S|=(2^d-1)(2^(d-1)-1). Products act rightmost-first. The comparison
law U_d,m counts ordered symbol words of product I. The fixed public library
is independent of all randomness. This is an F-contract candidate only.

## Recipe and admitted lengths

For m=0 output the empty word; for m=2 sample uniform t in S and output tt.
For even m>=r=2d+6:

1. Draw iid uniform prefix W of length m-r.
2. Factor eval(W)^(-1) into l<=d transvections by the rank-lowering algorithm
   below, and append that factorization.
3. Let h=r-l. If h is odd, append the identity triple
   (e1,e2*),(e1,e3*),(e1,e2*+e3*) and replace h by h-3. This branch occurs only
   for d>=3. Append h/2 independently uniform doubled transvections.
4. Draw uniform H in GL_d(F_2) and conjugate every gate by H, mapping
   (u,c) to (Hu,cH^(-1)). Rotate the whole word by uniform j in {0,...,m-1}.

The smallest implementation is candidate_v1.py. Uniform GL uses rejection
from iid d-by-d binary matrices. It is not enumeration. Prefix evaluation,
linear solving and matrix arithmetic are literal bit operations. The only
nonlocal structure is inverse completion, random basis and cyclic rotation.
No Markov kernel or ideal conditional sampler is part of F1.

m=1 is infeasible for every d. At d=2, GL2 acts as S3 on the three nonzero
vectors and each transvection acts as a transposition, so all odd lengths are
infeasible. For d>=3 the displayed identity triple and doubled gates give every
odd m>=3; F1 explicitly does not claim that regime. Even m=4,...,r-2 are
feasible but unsupported. The asymptotic rejection below applies along every
polynomially bounded even m(d)>=max(r,2d^2). No all-length theorem is claimed.

## Identity, length and completion proof

For g!=I let F=ker(g-I), choose a with ga!=a, and set u=ga+a. On V/F the
nonzero classes [a],[ga] are equal or independent over F2. Hence a functional
c vanishing on F and satisfying c(a)=c(ga)=1 exists; Gaussian elimination
finds one. Then c(u)=0 and t=I+uc is a nontrivial transvection. It fixes F and
sends ga to a. Thus Fix(tg) contains F+<a> and rank(tg-I)<=rank(g-I)-1.
The rank-one update inequality gives the reverse inequality, so the rank
falls by exactly one. Repetition produces t_l...t_1 g=I and therefore
 g=t_1...t_l, with l=rank(g-I)<=d. This is only a GL theorem.

For d=2, minimal l has sign parity equal to prefix length m-r; since m,r are
even, l is even, so the odd padding branch is absent. For d>=3 the three
padding gates have common u and functionals c1,c2,c1+c2, whose sum is zero;
their product is I because all cross terms vanish. Before padding,
h=r-l>=d+6; after any triple h>=d+3>=6. Thus at least one doubled pair always
exists. Conjugation and cyclic rotation preserve length and identity, since
rotating a product-I word conjugates its product. They also preserve existence
of a *cyclic* adjacent equal pair. Every admitted output has exact identity,
length m, and (for m>=r) the attack event A has probability one.

## Exact randomness and bit costs

A uniform u is a uniform nonzero d-bit vector. Choose a pivot where u is one;
choose the other d-1 bits of c uniformly except the all-zero choice and set
the pivot bit to enforce c(u)=0. This is a bijection onto nonzero u-perpendicular
functionals and yields uniform counting measure on S. The probability a
uniform binary matrix is invertible is product_{j=1}^d(1-2^(-j))>1/4:
the first two factors give3/8 and the remaining product is at least
1-sum_{j=3}^d 2^(-j)>3/4, so the product exceeds9/32.

Conservative expected bit time is O(md^3+d^5), output storage O(md), and expected
random bits O(md+d^2+log(m+1)). This permits ordinary bit-level implementations
rather than assuming unit cost for arbitrarily long words. Exact rejection is
expected polynomial time, not strict worst-case PPT. The code also provides
strict=True: cap every rejection loop at d^2 attempts, and on exhaustion output
the valid fixed word ((e1,e2*))^m. Each symbol uses two integer draws, whose
per-attempt rejection probability is at most1/2; rotation has the same bound.
At most m+1 symbols are drawn. The uniform-GL rejection has failure probability
at most(3/4)^(d^2). A union bound couples exact and strict laws with error
 delta <=(2m+3)2^(-d^2)+(3/4)^(d^2).
This is negligible in d for polynomial m. The strict implementation has a
polynomial worst-case bit bound and retains identity and the attack event.
The seeded Python Random interface is reproducibility-only; production default
is SystemRandom, interpreting its requested bits as the ideal fair-bit model.
Neither implementation is a cryptographic entropy certification.

## Uniform-bridge attack bound, without a mixing hypothesis

Write p_j(g) for the endpoint probability of j iid uniform gates. Because S
is symmetric, convolution by its uniform measure is a real symmetric operator
on the finite group, with real eigenvalues lambda_1,...,lambda_|G| in [-1,1].
For k>=0,
 a_k=p_(2k)(I)=|G|^(-1) sum_i lambda_i^(2k).
This formula follows by taking the trace of the walk operator: all diagonal
entries are p_(2k)(I). In particular a_0=1, a_k>=1/|G|, and by Cauchy-Schwarz
 a_k^2<=a_(k-1)a_(k+1).
The ratios a_(j-1)/a_j are therefore nonincreasing and positive. Their product
for j=1,...,k is1/a_k; hence
 (a_(k-1)/a_k)^k<=1/a_k<=|G|,
so a_(k-1)/a_k<=|G|^(1/k). This includes k=1 and periodic walks.

For a fixed adjacent pair of positions in a uniform length-m bridge,
 Pr[t_i=t_(i+1)]=p_(m-2)(I)/(s p_m(I)).
Count s choices for the equal gate and s^(m-2)p_(m-2)(I) completions, then divide
by s^m p_m(I). Identity words are invariant under cyclic rotation, so the same
formula holds for the seam (m,1). The union bound, requiring no independence,
therefore gives, for even m>=2,
 U_d,m(A)<=min(1,m |G|^(2/m)/s).
Since |GL_d(F2)|<2^(d^2), if m>=2d^2 this is <2m/s, negligible in d for every
polynomial m. A uniform classical algorithm scans the m encoded label pairs,
using O(md) bit time, and distinguishes F1 from U with advantage at least
 1-min(1,2m/s).
Only one sample is required. For q independent outputs, the first output
already suffices. No unavailable ideal word appears in an efficient reduction.
The deterministic rank test or endpoint distribution is irrelevant to this
word-level rejection. For m=0,2, F1's expected-time version is exactly uniform;
those boundary controls do not save its larger-length security claim.

## Dependency and probability audit

Proved elementary inputs: finite-group convolution/trace, Cauchy-Schwarz,
rank-one update inequality, exact Gaussian elimination, uniform rejection and
union bound. No imported asymptotic walk theorem, no GL-to-Sp transfer, no
LPN/sympLPN assumption, no ideal sampling primitive, no independence-after-
conditioning claim. The bridge count is exact before normalization. The only
product inequality uses log-convex return moments, not marginal event bounds;
CP-1 does not satisfy those moment hypotheses and its old product inference
remains rejected. Tiny exact checks will verify the return-ratio and pair-event
formulas; finite checks are not the proof of their universal scope.
