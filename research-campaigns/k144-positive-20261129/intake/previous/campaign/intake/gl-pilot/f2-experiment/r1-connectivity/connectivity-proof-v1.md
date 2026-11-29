# Frozen connectivity proof v1

2026-11-14. Author: r1-connectivity. Status: elementary claims C1–C4 proved here, pending exact-version correlated review; general irreducibility unresolved. No new mathematical computation was run. No literature is imported.

## Frozen model

For d>=2 let S consist of all distinct transvections t(u,c)=I+uc over F_2, where u,c are nonzero and c(u)=0. Matrix products act rightmost first. Omega(d,m) is the ordered length-m identity fiber, with counting-uniform target. The exact uncapped kernel K holds with probability 1/2; otherwise it chooses uniform i<j, applies right Hurwitz H(a,b)=(b,bab) at j-1 down through i+1, refreshes the pair at i,i+1 uniformly over the complete same-product two-factor fiber, then applies inverse Hurwitz at i+1 through j-1. No wrap. K=I at m=0. The frozen Sample admits m=0,2 and even m>=2d+6 and uses T=d²m²; the mathematical lemmas below may cover other lengths but do not change Sample. Odd feasible lengths at d>=3 remain unsupported by Sample. Strict truncation is outside this report.

## C1. Exact communicating-class reduction

The communicating classes of K equal the connected components of the graph of adjacent complete same-product two-factor replacements, at every d,m and endpoint.

Proof. An adjacent replacement is a positive-probability K transition with j=i+1. Conversely both H(a,b)=(b,bab) and H^-1(a,b)=(aba,a) are same-product adjacent replacements by transvections. Expand any nonlocal K transition into its transport sequence, pair replacement and inverse transport sequence. Every step belongs to the adjacent graph. Symmetry of the pair relation gives undirected components. This proves equality of reachability relations, not equality or comparability of probabilities.

## C2. Dependent-image exposure, dimension independent

Let w=(t(u_1,c_1),...,t(u_m,c_m)) be any word, with any endpoint. If its image vectors u_1,...,u_m are linearly dependent, w can reach a word containing an adjacent pair (a,b) with rank(ab-I)<=1 in at most m² adjacent pair replacements, and hence in at most m² positive-probability K transitions.

Proof. Choose a nonempty subset J of positions with sum_(j in J) u_j=0. Since every u_j is nonzero, |J|>=2. Maintain this marked zero-sum relation while changing the word.

Choose consecutive marked positions p<q, meaning there is no marked position strictly between them. Move the marked qth factor left with right Hurwitz moves at q-1,...,p+1. For a crossed unmarked factor (x,f) and marked factor (v,e), right Hurwitz gives image vectors v and x+e(x)v. Mark the first factor and leave the second unmarked. The marked image v is unchanged and all other marked images are unchanged; thus the marked zero-sum relation and its cardinality persist. If any intermediate word already has an adjacent pair of product rank<=1, stop successfully. Otherwise the two marked factors are now adjacent.

Write these factors as (u,c),(v,e). If u=v or c=e, the product formula

  (I+uc)(I+ve)-I = u(c+c(v)e)+ve

has rank at most one, so stop. Otherwise u and v are distinct nonzero vectors and therefore linearly independent over F_2, as are c and e. Their pair product has rank two. There are two cases.

* If e(u)=1, apply H. The output image vectors are v and u+v. Mark only the second output factor in place of the original two. The sum of marked image vectors is unchanged while the number of marked positions decreases by one.
* If e(u)=0, replace the pair by

  (u,c+e), (u+v,e).

  These are valid nonzero transvection labels: c+e and u+v are nonzero by the distinctness assumptions, (c+e)(u)=0, and e(u+v)=0. Direct multiplication gives

  [I+u(c+e)][I+(u+v)e]
  = I + u(c+c(v)e) + ve
  = [I+uc][I+ve].

  Again mark only the second output factor. Its image u+v replaces the sum of the original two marked images, reducing the marked count by one.

Repeat. A marked count of one is impossible because its image would be zero. Thus the process stops with a rank-at-most-one pair, at latest when two marked factors become adjacent and their zero sum forces equal images. Each iteration uses at most m-2 transports and one replacement, and there are at most m-1 iterations including the final exposure. The loose upper bound m² follows. Every actual replacement is a legal adjacent complete-pair edge. No probability product or congestion estimate is being inferred from this path.

## C3. Every nonempty identity word meets C2

For any identity word of positive length, let U be the d-by-m matrix with columns u_i, let C be the m-by-d matrix with rows c_i, and let A be the strictly upper triangular m-by-m matrix with A_ij=c_i(u_j) for i<j. Expanding the ordered product gives

  product_i(I+u_i c_i)-I = U(I+A)^(-1)C.

Indeed (I+A)^(-1)=I+A+...+A^(m-1) in characteristic two, and its increasing-index paths enumerate exactly the expansion terms u_(i_1)c_(i_1)(u_(i_2))...c_(i_(k-1))(u_(i_k))c_(i_k).

For an identity word, U(I+A)^(-1)C=0. Since I+A is invertible,

  rank(U)+rank(C) <= m.

The nonzero rows c_i give rank(C)>=1, so rank(U)<m. C2 applies. Consequently every communicating class of K on a nonempty identity fiber contains a word with a rank-zero or rank-one adjacent pair. This is an existence and path-length result, not a lower bound on stationary frequency or escape probability.

## C4. Connectivity in dimension two, and elementary boundary fibers

For d=2 all nonempty identity words have even length, and K is irreducible at every even length. The empty fiber has one state. For all d>=2 the fibers m=2 and m=4 are connected.

Dimension two proof. There is no rank-one product of two transvections: such a pair would share an image or a covector; over F_2 a one-dimensional annihilator has only one nonzero element, forcing equal transvections and product I. C2–C3 therefore expose an equal adjacent pair in every nonempty identity word. Move that square to the end: the two Hurwitz moves on a triple

  (a,a,b) -> (a,b,bab) -> (b,bab,bab)

move a square one position to the right. Once at the end, remove the equal pair conceptually. The prefix is an identity word of length m-2. Inductively transform that prefix while keeping the final square fixed. The m=2 pair can be refreshed to any prescribed (s,s). Thus every even identity word is connected to the same all-s word. The image-permutation action of GL_2(F_2) on its three nonzero vectors identifies each transvection with a transposition, so odd identity length is impossible; this identification follows because a transvection fixes exactly one nonzero vector and swaps the other two.

At m=2 in any dimension, identity forces a=b, and complete pair refresh connects all squares. At m=4, for a b c d=I we have ab=dc, so refresh (a,b) to (d,c), obtaining (d,c,c,d). Refresh the middle square to (d,d), obtaining (d,d,d,d). Refresh the last square to any fixed (s,s); move that square left across the two leading d factors by the inverse square-mobility operation, whose conjugations can be corrected by a square refresh; alternatively apply C1 and the square induction with the remaining identity prefix (d,d). Hence all length-four identity words lie in the doubled-pair component, which is connected by square refresh and square mobility. No growing-d statement follows from these boundary cases.

## First unproved step

SQUARE-EXTRACTION: for every d>=3 and every even m>=6, every identity word can reach an adjacent repeated transvection under complete adjacent same-product pair replacements.

If this lemma holds, the square-mobility/induction proof in C4 establishes connectivity at every even length and in particular every admitted Sample length. This is a sufficient remaining lemma, not claimed necessary in this exact form. Proving it only for m>=2d+6 would not by itself close the induction: residual shorter fibers would still need classification. C2 establishes only rank<=1 exposure, and a nonidentity rank-one product is not a removable square.

## Falsification attempts, exclusions, and retained failed approaches

1. A blanket square-extraction statement at odd lengths is false. For d>=3 choose u=e_1, c=e_2*, e=e_3*. The distinct factors (u,c),(u,e),(u,c+e) multiply to I. A length-three identity word cannot have an equal pair, because the third factor would then be I, outside S. No path at fixed length can produce a square.
2. The rank-one branch is a real obstacle even on even words: concatenate two such identity triples to obtain an even identity word of length six with no adjacent equal pair in that displayed ordering. This is not a counterexample to eventual square extraction.
3. C2 needs complete rank-two refresh, not only pure Hurwitz. When e(u)=c(v)=0, Hurwitz swaps the commuting factors and cannot perform the needed image addition; the explicit replacement in C2 supplies it. Thus this proof does not incorrectly promote a pure Hurwitz orbit walk.
4. Empty word m=0 is excluded from C3's nonzero-row inference and handled separately. At m=2 the exposure is necessarily a square. At d=2 there are no odd fibers; at d>=3 odd fibers exist and C2 applies to them without promising a square.
5. Endpoint factorization length<=d or group generation alone does not establish homogeneous word connectivity. Neither is used as a missing premise. No unverified literature classification is imported.
6. Path length m² gives no polynomial mixing statement: transition probabilities can be exponentially small in d, and routing to one typical or atypical hub would also require an actual congestion estimate. All such quantitative conclusions remain excluded.

## Dependency ledger

C1: transvections involutive and conjugacy-stable; exact complete pair refresh; explicit transport convention. Elementary proof above; imported candidate/referee corroborate conventions.
C2: elementary binary linear algebra, transvection product/conjugation formulas, C1 for K implementation. No literature or asymptotic numerical inference.
C3: elementary ordered product expansion and rank inequality; C2.
C4: C1–C3 plus elementary dimension-two annihilator geometry, square mobility and length induction.
General even irreducibility: conditional on SQUARE-EXTRACTION; unresolved.
Spectral gap and frozen-start convergence: no claim from this report.

Requested model/effort/tier: gpt-6-astra / ultra / default. Configured as stated by coordinator; provider execution not verified. Any same-model review is correlated and is not independent certification.
