# Two encrypted tracks, one mode change

21 December, Role 2 at 146675c. [Contract](../plan.md),
[JT](joint-tag.md). Progress checkpoint, unrestricted B open.
I am changing the *protocol*, not assuming privacy of a new
experiment. Use the same inner encryption and four streams, but
no encrypted mode bit, outer labels, or appended inner errors.

For each of the r slots generate independent encrypted evaluations
of two keys. Use an ordinary uniform dummy ciphertext array for
an unused key. Let Y have M rows; its columns concatenate every
slot's two final d-vector arrays, then Delta W. A slot vector
has the corresponding inner decryption key (including its 1)
on one track, zeros on all other blocks, and its track bit as
last entry. Denote it by h_i. Then Y h_i is Delta times the
chosen answer plus the *one* active track's inner error, mod Q.

With V as in JT use independent uniform P mod T with as many
columns as Y. Issue L_i=V_i P+D h_i^tr+rho_i and
K=P Y^tr+N0 together with V, the input ciphertexts and W.
Test Y_m L_i^tr-V_i K[:,m]. Y is computed from public index
scans. It does not cost r batch columns per coefficient.

Start with all left tracks and independent uniform W. At the
chosen row a take W=F(left)+F(fresh right) via the independent
pad. Now fill that row's unused right ciphertexts by ordinary
decision LWE, since their key does not occur in any h_i. **Only
here** would one need to change one h_a from left to right with
both inner evaluations honestly generated, both keys known in
the proof and W matched. Afterwards erase the old left track
by the same ordinary change; this gives the simulator on its
supplied answer. The two inactive steps use no error attachment,
and no claim about evaluating an inactive dummy correctly.

The remaining change has Y(h_right-h_left) equal to the difference
of two small inner errors mod Q, not zero. Even with both keys
known, adding an ordinary LWE response times this difference of
key vectors to L also requires the *secret* contribution to K.
The identity-dictionary route buys this at excessive cost. The
next note will keep track of the actual enlarged matrices and
the constructive dependencies.
