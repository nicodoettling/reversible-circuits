# Preparation role report

Coordinator transcription of the worker's analytic report. No files were
inspected or checks run by this worker; all calculations are analytic from
supplied definitions and proof excerpts.

## Proved joint-conditioning lemma

Let d=binom(N,2), H=N!/2, L=m-2, Z_m=d^m h_m. The unconditioned fixed
schedule consists of state-independent Hurwitz extractions, then uniform
refresh of every equal extracted pair; unequal pairs hold. Every physical
stage preserves the uniform identity-word measure.

Let C mean a front square and at least K squares in each core half. Assume
P(C|X=x)>=1/(4d) for every original endpoint x. Conditional on the original
input, positional schedule and pre-refresh word with C, suppose averaging
fresh independent square labels and compatible instructions makes each
half synchronize with failure <=1/8, uniformly in the even reference root.
Draw a uniform even root and condition the entire experiment, separately
for each x, on E=C and both halves synchronizing. Then

    P(E|X=x) >= delta = 3/(16d).

The root of the second half is unaffected by complete square recolorings in
the first half. No independence of the two synchronization events is needed.
The joint accepted law has density 1_E/P(E|X)<=1/delta relative to the
unconditioned experiment. Every physical stage therefore has density at
most 1/delta relative to pi_m. Fixing the front square costs at most d more.
Reversing the independently conditioned preparation of the second endpoint
preserves these bounds, including conditioning on its later encoding.

## Proved constant instruction-density bound

The unconditioned final word is uniform. Given a core w and even root p,
the compatible instruction density relative to product instructions is
d^L times the indicator of following w from p. An accepted string has a
synchronizing half, hence a unique even fixed root and closed core.
There are d possible erased front squares. Dropping other restrictions,

    density <= (1/delta) * (d/Z_m) * (1/H) * d^L
            = 1/(delta*d*H*h_m) <= 1/(delta*d) = 16/3.

The last step uses h_m>=1/H at even length. It does not divide by success
conditional on each realized refreshed word. That unjustified division
would lose the averaged-progress guarantee. It also needs no recovery of
the preparation history from the final word: uniformity holds after
marginalizing all histories before applying domination.

Independent accepted endpoint strings retain product domination. Thus the
existing splice and triple-simulation bounds apply with new constants.
The independent progress lemma's K=O(N^4 log N) gives m>=C N^6 log N.

## Limitation of this square-rich preparation

For q fixed disjoint pair slots and any specified K of them, square deletion
gives probability d^-K h_(m-2K)/h_m. Hence

    pi_m(S>=K) <= binom(q,K)*d^-K*h_(m-2K)/h_m.

When residual length is in the return-probability smoothing regime this is
at most 2*(e*q/(d*K))^K. Without smoothing the prefactor is at most H.
Any output law supported on this event with density at most B must satisfy
1<=B*pi_m(S>=K). For polynomial B and K much larger than log H+log B,
q=o(d*K) contradicts this inequality. Thus the present many-square,
bounded-density construction cannot simply discard the d preparation loss.

This is a limitation of that construction, not general sampling hardness
or a lower bound for the pair chain. An alternative synchronization
certificate or encoding could avoid it.

Verdict: promote the joint-conditioning lemma. The lower dense threshold
depends on the progress lemma and the inherited interpolation comparison,
which are audited separately. No independent improvement below N^6 log N
is claimed here.
