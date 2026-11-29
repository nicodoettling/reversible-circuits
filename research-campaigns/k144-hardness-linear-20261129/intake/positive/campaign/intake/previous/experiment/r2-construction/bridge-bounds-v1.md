# Bridge charge and erasure bounds v1

Author r2-construction, November 28. Status: conditional author proofs awaiting exact-version review and primary-family instantiation. No experiment has been run. Applies to B1/B2 as defined in predeclaration-v1.md.

## Definitions

Let the finite ordered alphabet S have d>=2 symbols with uniform literal weights, involution s↦s*, and rightmost-first interpretation phi into a finite group G with phi(s*)=phi(s)^(-1). Multiplicities and distinct letters evaluating to the same gate are allowed. The normalized self-adjoint operator P on real functions on G averages right multiplication over S (equivalently the left and right convolution traces agree). In formulas the coefficient P^n(e,e) is d^(-n) times the number Z_n of literal return words. We use only even n where inverse pairs give positive counts. For a bit charge a:S→{+1,-1} satisfying a(s*)=a(s), define a(w) multiplicatively. Write Q for the same group convolution signed by a. Then Q^n(e,e)/P^n(e,e) is the actual conditional mean charge on the length-n matched cover. Neither endpoint uniformity nor asymptotic expansion is assumed.

## C1. Opposite charges on equal-length returns

Suppose there are length-L identity words A,B with opposite charges, where L>=2 is even. For every even m>=L, take k to be the largest odd integer <=floor(m/L), and r=m-kL. Let c=2 d^(-L). Then

  |E[a(w) | w uniform length m identity]| <= (1-c)^k.

In particular a charge-neutral word distribution has distinguishing advantage at least (1-(1-c)^k)/2 in one sample, against a uniform linear-time product-of-signs test, on the declared literal alphabet. The failure probability that q independent ideal draws all have positive charge is at most ((1+(1-c)^k)/2)^q. An independently invoked exactly neutral sampler never produces a negative charge. For d,L constant this applies well before any group-size dependent endpoint mixing bound. For L fixed and d polynomial, the one-draw lower bound is at least d^(-L).

**Proof.** Each literal path of length L from x to y has signed weight ±d^(-L). At every starting vertex the words A,B both return there and jointly contribute zero signed and 2d^(-L) unsigned. The triangle inequality on all remaining paths gives the entrywise inequality |Q^L| <= P^L-cI. Its right side has nonnegative entries. The triangle inequality, monotonicity of nonnegative matrix products and |Q^r|<=P^r imply

  |Q^m(e,e)| <= [(P^L-cI)^k P^r](e,e).

The last upper bound is the spectral integral of (t^L-c)^k t^r against the positive spectral measure of the self-adjoint contraction P at the identity delta function. Since L and r are even, x=t^L in [0,1] and t^r>=0, with t^0=1 also at t=0. On x<c the odd power (x-c)^k is negative. On x>=c we have x-c<=(1-c)x and hence (x-c)^k<=(1-c)^k x^k. In both cases the integrand is at most (1-c)^k t^m. Integrate and divide by P^m(e,e)>0. The test, iid formula and c/2=d^(-L) follow. This proof uses a scalar spectral bound *after* entrywise path domination. It never assumes that conditional designated blocks behave independently. Odd k is essential to this simple argument.

**Several charges.** Apply C1 separately to every character of the inverse-orbit parity vector. If h linearly independent even-length relation vectors have opposite-sign equal-length witnesses of length <=L for every character detecting their span H, pad witnesses to common even L with inverse pairs. Characters detecting H then have absolute bias <= (1-2d^(-L))^k. By binary Fourier inversion, probability of zero full vector is at most 2^(-h)+(1-2^(-h))(1-2d^(-L))^k. The same bound holds for any single vector. The number of characters does not multiply the error since Fourier inversion averages the biases. No vector is assumed reachable outside the span of actual even-length return charges.

## C2. Detecting a nontrivial projection on one point

Besides the true library, let every s act by a public permutation psi(s) on a point set, with inverses tracked and evaluations at one chosen point p costing polynomial time. The phi and psi actions can differ. Suppose an even-length L return A is also a psi identity, while a same-length return B sends p away from p under psi. For every even m>=L,

  Pr_{uniform true bridge}[psi(w)(p) != p] >= d^(-L).

For each length-(m-L) true bridge u choose the injection u↦uA if psi(u)(p)!=p and u↦uB otherwise. In the second case psi(u) fixes p and is bijective, so it sends psi(B)(p)!=p away from p as required. Both outputs are true returns and the prefix recovers u. Thus marked words outside number at least Z_(m-L). For a symmetric walk P^m(e,e)<=P^(m-L)(e,e) by the positive spectral measure and even powers; thus Z_(m-L)/Z_m>=d^(-L). A fixed point failure suffices in a succinct action, avoiding a table test on exponentially many points. q independent target outputs give failure to ever see the event at most (1-d^(-L))^q for an exact neutral-projection class. This distinguishes polynomial alphabets for L constant, or fixed alphabets for L=O(log lambda).

For B2, psi keeps all letters of one directional family, sending the rest to the identity. Intrafamily relations, global cancellation and certified commutations between families have trivial projected action in every part. If B moves one retained point, C2 is a direct obstruction. Witness availability is a concrete question.

## Exact boundary checks by hand, pending independent numerical checks

For G trivial with any inverse-stable alphabet and exactly one negative self-inverse among d symbols, Q is the scalar 1-2/d. Direct enumeration by the binomial theorem gives bias (1-2/d)^m for every m. The hypothesis needs distinct parities on the length-L returns; if all letters are negative, every even word is positive and no short even B exists. For a one-letter involution every even word is positive for every allowed sign rule. If all tested relators have odd length and even returns all have identical charge, the theorem does not apply. Odd B can be paired with a second odd return of different parity vector. None of C1–C2 asserts an odd-length monotonicity inequality. At m=0 the bound is inapplicable. At m=2 an injective inverse-closed alphabet without duplicated realizations has only inverse pairs and satisfies no opposite-sign hypothesis. Transposition disjoint-pair concentration is consistent with d growing exponentially in the security parameter.
