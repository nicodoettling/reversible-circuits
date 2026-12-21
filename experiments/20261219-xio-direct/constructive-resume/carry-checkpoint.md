# Q216 audit and moving-bank checkpoint

Role 2, 146675c with direct drafts. [Contract](../plan.md),
[Q216](../carry-slice.md), [Q165](../one-relation.md),
[Q164](../rank-shift.md). **Partial.** Positive generation and
proof tapes only. No added premise or inference from a public
response. This is a spelling-based last-cycle calculation, not
a table-only algorithm or a sampler for a uniform fiber.

## Audit

Q216 Sections 1-4 check out at their claimed scope. I use
b_d=d0 a for the number of digits to distinguish it from the
address exponent b, and D0 for the power of two, not the port D.
For large n, a=n^2+4n+128 < (ell-1)/2, ell the largest odd
integer <=floor(2 ceil(n^4/2)/6). Thus D0 divides both p and q.
On the proof tape X sigma=G s mod D0 and P0=p A+G s+e mod D0.
With residues from [0,D0) this gives

    C=(e-P0+X sigma)/D0,   |C|<=b_d+2.

Rounding in (216.1) is safe since even the sum of all absolute
truncation errors is <=(b_d+1)/L and B0/D0=2^(-4n-128).
In (216.5) the untruncated offset from C after the signed
quarter, but before subtracting e/D0, is in [1/4,3/4) in
**both** half intervals. The endpoint D0/2 starts the second
one at 1/4. The remaining shift has absolute value <1/8.
Floor rather than truncation toward zero is needed when C<0.
The formula also works with sigma=0 and e=-1, giving C=-1.

For right residues write V=Q_low-X_right sigma_right.
Then U f+D0 C V+D0^2 C F=e f, with no transpose of the
right factor and with only one copy of D0 C V. The first
two products use coefficients f,-sigma_l f and D0 C,
-D0 C sigma_right,l respectively. Each fits H1=2^(3 n^2)
eventually, as does D0^2 (T+1)d1(b_d+2)^2. In particular
the sign in (216.3) is positive: b_U minus the full sum
of h_j gives Delta times an even vector plus the error sum.
Multiplying (216.4) by D0^2 returns the needed congruence
modulo q; a congruence merely modulo p/D0 before rescaling
does not suffice.

Both inactive steps recompute the new public columns from
the supplied matrices and responses with no use of those
digits or noise coins. The joint tape, not either inactive
step, supplies the certificate. With (T+1)d1(b_d+1) directions
per axis, T=2^floor(b/65536) and d1,d0,a polynomial in n,
the claimed half of T^8 and row norm 2^o(ell) hold.
Rebuild the high kernel using the *augmented* matrix; use
the mod Z q preprocessing, not mod Z. The standard box
costs and all-tape margin in Q164 still have exponential
slack. The two inactive steps cost 4 Ebox(m W d1,B0) in
total. Nothing here gives (216.4).

## Attempt: a moving bank per requesting row

Put g_j=e_j f_j. With the common Y0 and all honest tracks,
v=b_U-sum h_j, E=sum g_j, the row i changes by v and
Y0 v=E mod q. Draw a uniform coefficient a_j for each
requesting row. Real forms b_j=Y0 a_j-g_j mod q. Sim at i
uses instead b_i=Y0 a'_i+sum_{j!=i} g_j, including 0 in
the sum. Others are unchanged. The translation a'_i=a_i-v
makes the entire b tuple identical in the middle. It also
makes a'_i+h'_i=a_i+h_i, so these coefficient sums can
be printed: subtract b_j from their addressed images to
get exactly Delta Y_j on both branches. All preparatory
steps still use only active coins. This is the rowwise
version of the private-bank move with no independent
table noise.

The obstacle is implementing the b tuple at the group price.
The first two blocks of Y0 a_j and each g_j are cheap
products given the generation tapes. But their *factors*
are not fixed by the translation. Even dropping the global
H=[D|U] term is not a valid equality of the two arrays:
the remaining difference then contains Delta H v_H.
At the original all-honest point this equals Delta times
the XOR of the binary packet products, not automatically
zero. An arbitrary answer at the simulator also has to
be allowed. Printing the literal b_j separately uses T M
residues. The identity only motivates trying to compress
the **coupled** data; this version does not make the saving.
