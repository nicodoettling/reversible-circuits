# Worst-start consequence, immutable addendum v1

Author r3-obstructions, 2026-11-14. Status: proved below conditional only on the exact elementary hyperplane-flow bound in hyperplane-obstruction-proof-v1.md, pending fresh review and coordinator acceptance. This addendum does not modify its parent proof.

## Statement

Retain the exact uncapped F2 kernel, counting-uniform target pi, even m>=2, and hyperplane cut A=A_U of the parent proof. Write

    Phi = Q_K(A,A^c)/pi(A),
    nu = pi(.|A).

For every integer t>=0,

    ||nu K^t-pi||_TV >= 1-pi(A)-t Phi > 1/2-t Phi.

Consequently some deterministic x in A satisfies

    ||K^t(x,.)-pi||_TV > 1/2-t Phi.

The conclusion is informative whenever its right side is positive. It does not claim an efficient procedure for locating that x, and nu is used only as a proof distribution, not as an available sampling oracle.

At d=128,m=512, the admitted frozen schedule is

    T=d^2 m^2=2^32=4294967296.

The parent bound gives Phi<2^(2-d/2)=2^-62. Hence T Phi<2^-30<1/1000, and some initial identity word x satisfies

    ||K^T(x,.)-pi||_TV > 1/2-2^-30 > 499/1000.

Thus the frozen T schedule is not a worst-case mixing guarantee. This is compatible with potential rapid forgetting from the actual F1 distribution.

## Proof without an independence assumption

Take a stationary full-chain trajectory (X_0,...,X_t), with X_0 distributed as pi. Its law conditioned on X_0 in A is exactly the trajectory started from nu. For each s=1,...,t,

    Pr[X_(s-1) in A, X_s outside A | X_0 in A]
      <= Pr[X_(s-1) in A, X_s outside A]/pi(A)
      = Q_K(A,A^c)/pi(A) = Phi.

The inequality simply drops the intersection with {X_0 in A} from the numerator, and the equality uses stationarity. If the conditioned trajectory exits A by time t, at least one of these crossings has occurred. A union bound gives exit probability at most t Phi. Since X_0 lies in A, the probability X_t in A is at least 1-t Phi. Testing the event A in the definition of total variation proves the first lower bound. The parent proof gives pi(A)<1/2.

Finally nu K^t is a convex mixture of K^t(x,.) over x in A. By convexity of total variation, its distance from pi cannot exceed the largest component distance. Some deterministic x therefore satisfies the displayed bound. This is an existence theorem for a bad start, not an unproved transfer to the actual initial law.

At m=4d, the parent proof gives

    Phi <= |H_U|^(2/m)/(2^(d-1)-1)
         < 2^(d/2)/2^(d-2)=2^(2-d/2).

The d=128 arithmetic is exact powers of two. No independence across crossings, fresh-start reset, or product of marginal probabilities is used. CP-1's invalid sequential-product inference is not present.

## Boundaries and falsification

At t=0 the formula reduces to ||nu-pi||_TV=1-pi(A). For a hypothetical zero-flow cut it correctly gives no escape at any time. At m=0 the parent cut has zero variance and this addendum is inapplicable; m=2 and d=2 yield only uninformative coarse upper bounds on Phi. The d128,m512 case lies above the admitted threshold 262.

The exact finite proof uses only stationarity and an event of positive mass, so it remains valid for reducible K. No new theorem source or computation is required. An independent finite power-of-two arithmetic check is requested from the coordinator, not launched by this worker.
