# Q123: a forward formula below two per step

For the first m recovered quadratic updates and a quadratic readout,
write the readout as U+L z_m. When L involves an earlier update, use
L as the selector of a mux. Its latest earlier variable can be
substituted by an affine expression in older variables on each arm.
The arms each have m-2 updates (also substitute the last output,
whose coefficient is now fixed); the selector itself is quadratic
on at most m-2 updates. Three subformulas, not four.

If L only uses raw x, split on it. If one child has a selector
involving a computed value, descend once on that child and save
again. If neither does, write a=z_(m-1), z_m=B+J a. Both J and
the coefficient of a in U are raw-input functions. Distributing
the raw coefficients now leaves just three quadratic subformulas
at m-2. This gives a constant exponent saving for ordinary mux
formulas on all sweeps, without any polynomial system search.

The unresolved price question is whole-product compilation. An
inverse copy of a computed selector can consume the saving. I am
checking alternative forward evaluation and composition costs.
