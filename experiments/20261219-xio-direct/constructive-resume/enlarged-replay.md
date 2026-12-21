# Enlarged bottom and Q157: the cost is per designated subbank

21 December 2026, Role 2, 146675c with the direct drafts.
[Contract](../plan.md), [coded bottom](coded-bottom.md) Sections 2-6,
[Q157](../local-replay.md) Sections 1-3, [Q155](../inactive-groups.md)
Sections 2-3, [two holes](report.md) Sections 2-5.
**Proved transfer with an unproved success criterion.** No new premise,
no experiment. This is about the full positive B comparison, not a law
uniform on a fiber. The other note [bilinear bottom](bilinear-bottom.md)
changes the underlying function; this calculation works with either one.

## Fixing the experiment

Use the notation of coded bottom (in particular its d, P and C),
g=T^2 groups of l=T rows per subbank of r=T^3, I/r subbanks. Use
the single enlarged recursion over I. Sample D_-,D_+ once per
enlarged invocation, and use the capped genuine tapes there.
Include every shared input in the test. The uniform physical
designation needed below comes from **within** the target subbank:
independently cyclically shift its r complete packets including
labels, invert for reading, disclose the shift. Do this for every
subbank. Conditional on the common fields the law of the ordered
packets is invariant under these shifts. In particular at a fixed
logical row the physical designation is uniform independent of
the ordered data. There is no randomly selected lucky subbank.

Fix the resulting ordered data of one subbank, including the
matrices, offsets, actual packets, labels and cap outcomes. This
is the conditioning for the following probability calculation,
not for an ordinary comparison. Fresh trial data w include helpers,
the independent product projection fields of coded bottom Section
6 if used, and every common proposal coin. The omission pattern z
has independent uniform symbols, one per group. Use a deterministic
proposal given w,z and the fixed data; repeat identical tie breaking.
The proposal is allowed all answers and common data but no private
packet at **any** omission. Include all retained fields in its
literal string, not just the decoded answers. Reject invalid output.
Exact verification can use the answers. Use an exact clear branch
in Real on exhaustion, a total dummy in Sim. No trial trace is public.

In particular replacing the activity gate in coded bottom by Q157
does not entail replaying the upward recursion. Reuse the same w
and all outside choices for each replay. A list for block B may
use the packets in B; it cannot use a packet omitted outside B.
The entire new candidate is recomputed without the old z_B or
the original output as extra input. Compare it to that output
only after generating the list. Force the designated slot in Sim
in all trials; fail a trial visiting its group, before using that
block's packets. No inference of any missing edge data is involved.

## Quantitative calculation

Use a uniform block of a fixed equal partition, with independent
draws with replacement. For fixed nonnegative integers A0,A1 put

    m = 2^ceil(log2(n^2)),    q = n^2,   Lr = ceil(n^2 N^A1),
    A = A0+5,                 H = ceil(n^2 N^A).

Eventually m divides g and m<2n^2. The sufficient **unproved**
property is this: except for ordered packet mass <=1/(64 C),
including matrices in that probability, a fresh w,z has probability
>=N^(-A0) of giving a valid literal proposal for which all but at
most a 1/n fraction of blocks have conditional replay probability
p_B>=N^(-A1). This p_B uses one fresh replacement of z_B only.

At each such good packet, independent Lr-entry lists give a single
validation hit probability x >= (1-1/n)(1-exp(-n^2)) on that event.
Hence genuine success a=E[x^q] satisfies

    a >= N^(-A0) exp(-3n) >= N^(-A),

eventually, by log(1-1/n)>=-2/n and 5 log(2)>3 (logs natural).
In particular (1-a)^H<=exp(-n^2). At this packet let d_tr be
the mean trial TV for the uniform designation, including failure,
before changing any independent projection. By Q157 (157.1),

    d_tr/a <= 2 [1-a^(1/q) + sqrt(log(2 Lr/a)/m)] + qm/g
           <= R_n
            = 2 [A log(2)/n
                 + sqrt(((A+A1)n log(2)+log(4 n^2))/n^2)]
              + 2 n^4/T^2.

Here is why its two conditional steps apply. At fixed w, outside
pattern and fresh list coins, z_B has its original uniform prior.
Conditioning on genuine trial success and a further hit in B of
joint probability u_B costs at most log(1/u_B) in average entropy
deficit; specifying the literal successful proposal costs at most
log Lr more. Q155's coordinate posterior calculation and balanced
averaging therefore apply even when w contains the full helper and
projection tapes. For the skip term, average the intermediate
forced law over the designation by drawing the genuine trial and
then independently a uniform group and designating its omitted
symbol. On each successful trial at most qm groups were visited,
so the cost is at most a qm/g. It is not qm/g before division by a.

The designation stays fixed across H trials. Couple to genuine
trials until the first discrepancy or genuine success. The mass
reaching step j without either is at most (1-a)^(j-1), for each
designation. Thus the mean loss at good packets is <=exp(-n^2)+R_n
by summing the geometric series, not H R_n. Charge unit loss at
the exceptional packets.

Now undo the fixing of data. For coded bottom, perform its *one*
ordinary product projection change per trial at the forced slot.
Use the same supplied response for all replays within the trial;
they never need its private projection data. The true product
input is available to the proof for translating a genuine ordinary
challenge, and in the fair case the translated response is uniform.
There is no change on an edge response here. This step averages
over its ordinary input without conditioning on acceptance.
Consequently the Boolean gap including exhaustion is bounded by

    beta <= 1/(64 C) + exp(-n^2) + R_n + H eps_p.               (R)

For a proposal needing no such projection delete the last term.
For independent projections on T shards replace it by H T eps_p.
All ordinary terms are at enlarged sizes, never divided by a.
Trial work grows by at most H(1+q Lr) proposal evaluations plus
polynomial wiring. A bounded polynomial in N suffices at fixed
A0,A1; none of those repetitions goes into the literal length.

## Enlarged use and limits

Given the small challenge including the matrices, generate the
other I/r-1 subbanks honestly on those matrices and run their
entire independent private procedures inside the joint test.
Neither the probability of an exceptional packet nor beta in
(R) is multiplied by I/r. This is a one-designation comparison,
not a bound on the chance that **some** subbank takes a clear
branch. Output all fields on both sides. At a stopped pair the
two enlarged challenges have disjoint new edge matrices; any
fixed inherited public descriptor must be covered pointwise.
The two alias copies on each incident edge are still attached
in the conditional completion. No conditional comparison at a
prescribed fresh matrix is used.

Under the stated success property beta<=1/(16 C) eventually at
each prescribed polynomial size, since R_n=o(1), H is polynomial
and C fixed. Exact verification and genuine fallback give p=0,
so b0<=2 beta<=1/(8 C), inside the 1/(4 C) threshold. Even using
the older independent p<=1/(16 C) would suffice. The menu prices
and full physical packing are unchanged from coded bottom Section
6. Zero success at an exceptional packet is charged, not divided
out. No assertion is made for small n with m>g.

**First gap:** availability of a short valid proposal does not
imply the p_B property, including for a zero-price proposal.
This calculation proves the quantitative application, not that
the coded issuer attains it or that B follows.
