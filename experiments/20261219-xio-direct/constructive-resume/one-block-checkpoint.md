# Q237 direct publisher checkpoint: a noisy selector

Role 2 on 146675c with direct drafts.
[Q237](../one-block-law.md) Section 1 exactly, [contract](../plan.md).
**Partial.** No new input law or security premise. Here is the
first fully priced binary trial. The desired comparison is still
open, even though row programming itself has an ordinary proof.

Write J as H by a, C as l by a and Z=C J^tr+E for the *given*
answers. E is notation for the q-fold noise from the generated
comparison tapes. Take d=2^(2 floor((log2 T-1)/2)), hence
T/4<=d<=T/2, and rho=d^(-1/2). Each trial publishes

    V=[V0 | b],     L=C+V P,       K=P J^tr,                     (A)

where V0 is fair l by d, b a fair l-vector and P is fair
(d+1) by a. All independent. Read L J^tr+V K. The whole
trial uses O(a+d) scalar terms and d+1 group bits at the
address. In Real the read is exactly the linear part, with
only the input noise left. In Delete replace C by its given
zeroed version, draw x uniform d bits and xi iid rate rho
on l bits, and take

    b=V0 x+xi+unit_i,      u=(x;1),      K=P J^tr+u Z_i.          (B)

Use zeroed L as in (A). The outer product uses only the
given answer. This is total even if it is arbitrary. No
opening of any supplied response is used.

In Real alone one ordinary binary decision call at d,l
programs b as in (B), because all subsequent fields use b
but not x or xi. Take V0 as the challenge matrix and add
unit_i to the response; use full fresh Q237 tapes and
private P. On new programmed proof tapes translate P in
Delete by u c_i^tr (here c_i is a column). The two literal
fields still differ by

    L_Delete+L_Real=xi c_i^tr,       K_Delete+K_Real=u E_i.        (C)

The programmed V is common. A uniform translation of P
does not show that these differences are absorbed. In
particular, even if they affect few read addresses they
affect printed data. Next I will consider randomizing the
published fields together before this change. This note
does not assume any comparison for (C).
