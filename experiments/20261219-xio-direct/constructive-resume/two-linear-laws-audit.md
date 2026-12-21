# Q236 addendum to the Q235 audit

Role 2 on 146675c with direct drafts.
[Q236](../two-linear-laws.md) Sections 1-4,
[Q235 audit](scale-split-audit.md), [Q234 audit](linear-deletion-audit.md),
[plan](../plan.md). **Keep as a conditional reduction. No
blocking error found.** There are three positive channel
changes, not two. The two Small calls have the same marginal
law but different residual *assignments* and a prescribed
coupling. I would read "both the true and changed tapes"
in Section 3 as the true input tape plus its deterministic
zero replacement and **one** supplied publication. The
postprocessor never needs two outputs on a coupled private
printer tape.

The full target remains B as in the two audits: every fixed
polynomial positive NOT/CNOT/Toffoli source bound, distinct
wires, unordered controls, rightmost gate first, N=2^n,
bounded poly(N), exact on n wires on every tape, one length
Theta(N^(1-eps)), constant eps>0. Compare all fields and words
given both equivalent inputs even at unequal lengths, for
nonuniform poly(N) tests and poly(N) fresh calls, with negligible
gap in N. The constant estimates below are intermediate only.

## 1. Three input laws

Use Q235 parameters and let u=(t,y) range over mW blocks.
Write G_u for the W rows of the **same** first k columns of
D at (t,:,y). Conditional on P the G_u are independent fair
matrices, since D is iid and these are disjoint row sets.
The P_t part of Small is the same at all y in that tile.
Use N1=e* B* and N0=e B, with independent full Q234 tapes
for the star and the original. The letter h below is the
fresh noise, not the height parameter. For one slot the rows
of the ledger are

    call        coefficients                 residual
    Large       z+J s                        N1+f+h
    Small 1     (c_u,v_u)=(s+r_u,v_u)        N1+f+g
    Small 2     (r_u,d_u)=(r_u,X_u+v_u)      N0+g+h.

The records are independent of their own residual tapes.
In particular at fixed s the map to all c_u translates a
uniform product distribution bijectively; s remains uniform
given that entire array. At fixed H,B the map to all d_u
also translates a uniform product distribution, irrespective
of any dependencies between columns of X=H B. All s,r,v,z
draws are per slot as prescribed, with just one s,z and m W
separate r,v draws. The two Small records satisfy
c_u+r_u=s for every u and d_u+v_u=X_u. X is the original,
not the star, product of coefficient and right-hand factors.

The residuals share exactly the above tapes: in particular
N1+f is common to Large and Small 1, g to the two Small
calls, and h to Large and Small 2. N0 and N1 are independent
copies in the joint trial but neither may be redrawn when
its other alias is used. Even the residuals within a single
slot need not factor over u because the same e column enters
multiple y positions. The three residuals sum to N0. The
linear parts sum to D z+P X since G s, Gr and P v each occur
twice. Direct XOR of the three requested answers gives Y
for **any** input in (236.2), without needing its noise
decomposition. The affine truth table in each case therefore
has exactly the required marginal on genuine inputs.

## 2. Ordering and completion

Use states RRR -> DRR -> DDR -> DDD in the order Large,
Small 1, Small 2, at the same physical designation. Here D
as a state means Delete, not the matrix. At each arrow keep
the one supplied challenged output and independently issue
the other two conditional on their correct inputs. Generate
the original full Q234 view in every case.

* Large: with its a, N1 tape, f,h,D draw s, set z=a+Js,
  and draw the original H,e,B as well as P,r,v,g. Both
  Small calls are Real.
* Small 1: take all c_u,v_u from the comparison, not from
  its possibly zeroed printer argument. Draw one independent
  s in each slot and set r_u=c_u+s for every u in that slot.
  Complete D from G by independent remaining columns. Keep
  P, the star tape, f and g. Draw original H,e,B,z and h.
  Large already deletes, Small 2 is still Real: it must
  receive exactly these r_u and X_u+v_u. Replacing s by
  independently drawn translations per block is not the
  joint experiment.
* Small 2: complete D as before, keep the supplied r_u,d_u,
  original e,B, g,h and panels. Draw H and set v_u=d_u+X_u
  from that same B, including its flags. Draw s,z,star,f
  independently. Form Small 1 using s+r_u and this v_u
  everywhere needed, and both Large and Small 1 are now
  in Delete. The star tape is new here, unlike at the
  Small 1 challenge.

In both Small postprocessors, the tested Small law contains
all the original dictionary entries G_u and P_t, not an
extra independently sampled copy for the other call. Only
the private issuance randomness is independent. Use one
extended D throughout, including other groups regenerated
given D. No designation reordering between calls is allowed.
Completion of the Q234 packet and its edge aliases is as
in the parent audit; the internal r,v have no separate use
at a neighboring vertex. Independent invocations of the
same Small procedure do not need a comparison conditional
on a fixed sampled P or G.

## 3. Two response changes

At DDD the true private records at i are not printer inputs.
The Q234 outside test still receives its original tapes, but
not the auxiliary true coefficients or fresh edge noises.
This is the distinction between the preceding three
postprocessors and these two switches.

For A use the M-row ordinary binary input at dimension k,
completing D about its first k columns and adding N1 to
the response. Sample r,v,g,h directly and compute the same
Gr for both B1 occurrences using that G. No target s,f
is used elsewhere. A uniform replacement is independent
of these variables and of the given matrix, even though
the smaller calls both see rows of that matrix.

Then for B1 switch one u at a time with the W-row input,
using the first k columns of P_t and extending independently
by p-k. Add the independently generated last p-k contribution
and G_u r_u. The genuine residual in this column is g_u
of rate delta=k^(-1/2), with no change of noise rate to
p^(-1/2) or (k+p)^(-1/2). Reuse the resulting B1 column
in both Small answers. Generate the original X,Y using
their original H,e,B,z and this P_t; they have no dependence
on the unavailable target v_u or g_u. Earlier fair changes
and later true draws on the same panel use their respective
laws conditional on the actual matrix of the trial. No
ordinary comparison conditioned on a fixed matrix, opening
or chosen private data is used. The order A first also
avoids any need to change Gr without regenerating its
aliases.

At completion A,B1 are independent uniform conditional on
the original data, even fixing h and r. Translation of
these two fair tables gives independent fair Y0,Y2, and
Y1=Y+Y0+Y2. Sample this split from the supplied target
answer alone, send zero records at i to **both** Small
calls on every block and to Large, and generate all other
slots normally. This is total on arbitrary supplied Y.
The simulator does not use either decomposition of its
missing record. The optional unmarked zero convention of
Q235 concerns the outer record, not a search for a zero
Small block.

## 4. Costs and limit

At C=2^100 the Q234 comparison charge before correction is
<=3/(2048 C)+eta_M+m W eta_W; overflow costs <=3/(4096 C)
by the union bound at M/(4T) for each. The Q235 optional
terms for unmarked zero detection remain 2l 2^(-K) and
l 2^(-K). The only ordinary terms are the independent
binary decision ones at the same enlarged sample and
size bounds as Q235. No constant is summed over m W.
The single designated fallback convention is paid at the
Q234 level, not for each hypothetical erased Small record.

Large uses the original global controls. For Small, at fixed
degree j, each tuple uses G_u at the current full address
and P_t at (t,x); its coefficient uses (t,y). The scan
costs add, they do not multiply. Thus the stated
poly(n)(1+k+p)^j M/W global bound holds for same-block
tuples. With k=T^12, p<=T^13, 1+k+p<=T^14 eventually,
the degree 64 bound is <=poly(n) T^896 M/W, within
poly(n) M/T since W>=T^1024. Repeated group controls must
still be grouped before rendering, as in Q235. The three
calls and XOR keep the same global and batch caps, scalar
bound and higher conditional dependencies. **First gap:**
both deletion procedures, each for the entire indicated
input law. The local degree allowance alone gives neither.
