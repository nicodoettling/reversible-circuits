# Column handoff: midpoint

20 December 2026. [Q90](../plain-pivot.md), [companion P2-P5](
../review-q9-q11/plain-pivot.md). Constructive publication only.

The numerical comparison can first be separated from *all* raw data
by an exact change of coordinates. Over Q use independent uniform
bit rows Z, one uniform column s, one independent row of scalars
r_j=h_j+p l_j as in Q90. Form the two auxiliary arrays

    L_i=-Z_i s+gamma_i+M c_i,       K_j=s r_j+F_j.

The independent record is (Z,r,L,K). To attach arbitrary known raw
data, sample fresh uniform b,S and boxes D_i. Publish P,Z and

    Y=r-b A,     R=M X-Z S+D+L b,      L,      C=K+S A.

The residual after subtracting R A + L Y + Z C from M T uses only
the raw error, D A, (gamma+M c) r and Z F. Put S'=S+s b:
the published R is M X-Z S'+D+(gamma+M c)b and C=S'A+s Y+F.
At c=e_a reindex b=b0-X_a and translate the same boxes as P5;
no X_a is then needed outside the raw comparison. At c=0 the
issuer does not depend on a. A comparison from 0 to e_a on the
independent record would suffice by direct postprocessing; this
is a proof obligation, not a premise or a comparison proved here.

I am checking how much of the independent step can be implemented
by changing the auxiliary fields, preserving the same attachment
and exact numerical reader.
