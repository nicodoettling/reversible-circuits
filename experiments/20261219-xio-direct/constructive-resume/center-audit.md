# Q153 finite comparison audit

Role 2, 21 December 2026 on 146675c with the direct drafts.
Reviewed [publication-center](../publication-center.md), Sections
1-4 through (153.4). **No blocking issue in the stated bound.**
This is a peer calculation, not independent certification of
the transfer or a claim that the loss is small.

## Scope

Frozen target here: conditional on the populated banks w including
all private proposal tapes, successful literal strings and proposal
subprobabilities p_t are explicit. Real has no designation.
The proposed guarantee is (153.3) at the four-stream leaf for
iid uniform inputs and a uniform independent t with both retained
in the comparison; (153.4) concerns the special iid first-eligible
algorithm, not arbitrary adaptive lists. Same [B](../plan.md)
and exclusions. The proof uses the one-sided ordinary change
after comparison. No statistical identity is required between
the input-dependent proposal distributions at different slots.

## Checks

1. **Pointwise center, (153.1)-(153.2).** For nonempty support
   and a Real probability vector q, sorting separately at each
   c merely permutes the terms in sum_t min(q(c),p_t(c)).
   At rank j the sum over c is bounded by both 1 and m_j.
   The descending m_j cross 1 at most once. At the crossing
   one can interpolate coordinatewise because the lower and
   upper vectors are ordered and their masses bracket 1. This
   yields a vector attaining *all* the bounds at once. If all
   m_j<1, dominating the top vector suffices; if all >=1,
   being dominated by the last suffices. No product of the
   marginal overlaps is involved. In the actual normalized
   nonempty case at least one full distribution makes m_1>=1.
   The empty union is charged one, not claimed to have actual
   gap one if a physical fallback coincides with a dummy.
2. **Conditioning and adaptivity.** Couple the selected item
   for each t after fixing w. Its Real marginal is always q(w),
   independent of t, so the resulting experiment is legal.
   Only the successful strings get overlap credit. The proof
   need not expose w, nor use a single coupling that realizes
   overlap for all t simultaneously. Conditional rounding
   changes the two marginals by at most 2^(1-n^2) in total:
   each cumulative endpoint moves by at most one grid step.
   A zero interval remains zero and the last endpoint is one.
   A common denominator has polynomial bit length since the
   total list bound and bit lengths are polynomial.
3. **Ordinary changes, (153.3).** After the comparison only
   the t-restricted rule runs, including validation, any
   selection across trials and normalization. Given the keys
   the reduction can translate the challenge and compute Y_t,
   but does not use a projection witness at any t position.
   There are hT such changes, with the entire rest of the
   algorithm at enlarged polynomial size. The private tape
   coupling in Real must reproduce each marginal jointly
   with the fields in its view. The stated accessible-tape
   rule suffices. Normalizing before validation or carrying
   over the all-views winner into this step would not be
   covered. No cost for h copies occurs in the printed word.
4. **First eligible, (153.4).** Condition on the whole input
   vector and the index pair. Use the filtration of completed
   trials, including both proposals. On every prefix where
   both have always abstained the next pair has the original
   conditional law, by fresh banks and fresh trial tapes.
   The mass of a first nonempty split at i is exactly
   (1-a)^(i-1)b. Sum and add the all-empty atom. This needs
   identical conditional trials; an adaptive chooser with
   memory would need its own bound. Averaging over index
   pairs then costs at least the modal loss since
   sum_c (k_c/r)^2 <= max_c(k_c/r), even with abstentions.
   This inequality is in the direction required for an
   upper bound on loss.

## Boundary checks and limits

With two proposals (1,0) and (1/3,2/3) the rank masses are
5/3 and 1/3; every vector between the sorted bounds with
mass one attains mean overlap 2/3. With one empty proposal
and one nonempty the optimum mean is 1/2. With i=j, b=0
and the entire charge is exhaustion; with a=0 it is one.
A fixed latent coin choosing between always abstain and
always succeed gives exhaustion 1/2 at every h, not 2^(-h).
That is why keys are fixed in the trial calculation.

For the analogous cached-prefix regression in the audit
protocol, the base hit mass is 1/10; the other two initial
masses are 1/20+21/2000 and 21/2000. After the
latent value is transferred the first becomes 1/10+21/2000
and the conditional second is 21/221. Their joint 21/2000
exceeds (1/10)^2. Removing sibling support before transfer,
not fresh oracle dependence, invalidates a marginal product.
In Q153 there is no latent cache branch in the rule; the
fresh pair law on the actual all-empty filtration is the
reason the geometric sum is valid.

**Dependency ledger:** the sorted interpolation is a finite
identity; the joint comparison adds only accessible marginal
sampling, bounded rounding and the ordinary one-sided input;
the optional trial formula adds conditional iid trials. The
first open bound is the average loss (or an adequately small
first-eligible charge) at the required physical price. Neither
the identity nor the repeated trials imply it.
