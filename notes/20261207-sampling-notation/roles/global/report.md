# Global notation audit

Verdict: **keep the four proposed section copies**, with coordinator-owned
preliminaries changes. No manuscript file was edited by this worker.

## Finding

Outside `rank_recursive_sampler.tex`, there are no actual formal sums of group
elements in the main manuscript or supplement. The former preliminaries'
`Algebraic notation` paragraph was the only remaining explicit group-algebra
interface. The coordinator is removing it and defining stochastic matrices
instead. The direct-sampler worker owns every change inside the rank section.

Ordinary numerical sums, expectation formulas, scalar count recurrences,
mixtures of kernels, and binary-vector sums should remain. Replacing those
would add notation without addressing the user's concern.

## Exact issues and proposed replacements

Line numbers below refer to the source files inspected at the start of this
subtask. `checks.json` pins the exact source bytes for the four proposals.

| Source location | Issue | Replacement |
|---|---|---|
| `problem_formulation.tex:55` and `:102` | A kernel is named without first typing its entries; sums of H and I can look like sums of maps. | Coordinator-owned: define K(x,y) as transition probability, I(x,y), matrix powers and function action; interpret convex mixtures entrywise. |
| `problem_formulation.tex:123` | Formal linear combinations of group elements are introduced globally. | Coordinator-owned: remove this paragraph. Numeric scalar coefficient notation is optional only if the direct-sampler rewrite still uses it. |
| `cryptographic_hiding.tex:76` | Scr(W)=K^T(Pad(W)) conflates a random word with a kernel or distribution. | Define the randomized walk algorithm and write Scr(W)~K^T(Pad(W),dot). |
| `cryptographic_hiding.tex:129` | The overlap theorem calls K^T(P(C,s)) a distribution without a transition-law argument. | Write K^T(P(C,s),dot) in both distributions; same support premise. |
| `cryptographic_hiding.tex:168` | T,m,d and the descriptor time/window domain are implicit before the dimension count. | Specify word length m, alphabet size d, T instructions, s in {0,...,T}, and a nonwrapping window. This matches the existing (m-r+1) count. |
| `cryptographic_hiding.tex:210` | g tensor g and a positive operator are used without a vector space, inner product or operator action. | Introduce the real source-function inner product and orthonormal coordinates z_u. Use the ordinary covariance matrix M=E[z_u z_u^T]. The same trace-square inequality follows from its nonnegative eigenvalues. |
| `conductance_obstruction.tex:285` | Character ratios are used as spectral quantities without explicitly identifying the matrix. | Define W_v(x,y)=1/d_v when x^{-1}y is a transposition, else0; state mu_{v,r}(x)=W_v^r(id,x). Define characters as representation traces and r_lambda as a scalar eigenvalue. |
| `quadratic_diagnostics.tex:56` | `nontrivial absolute eigenvalue` could mistakenly include the sign eigenvalue -1. | Explicitly exclude eigenvalues1 and-1, then square W_N and restrict to one parity class. No gap bound is changed. |
| `experimental_additions.tex:43` | F_r(h), A_r(h), and d(h) are undefined in the independently readable supplement. | Define the factorization count, prefix-extension probability, and minimum transposition length locally. |

Additional shared probability shorthand: in growing_windows.tex and
endpoint_buffer_routes.tex, `E_pi Var(f|I^c)` means the expected conditional
variance of f(W), W~pi, given every gate outside position set I. One sentence
in the preliminaries is sufficient; the coordinator has been notified.

## Proposed files

Complete section copies are under `proposed/`:

- `cryptographic_hiding.tex`
- `conductance_obstruction.tex`
- `quadratic_diagnostics.tex`
- `experimental_additions.tex`

The conductance and quadratic copies should be integrated together, because
the latter now explicitly refers to the former's matrix W_N.
The earlier sampled runs, theorem statements, hypotheses, tags and labels are
unchanged. The covariance matrix is an analysis object; no basis computation
is added to the distinguisher.

## Scope and compatibility checks

- Transition kernels in the preliminaries, growing-window chain, component
  projection, relabeling kernel, and endpoint comparisons are real matrices.
  Their sums are legitimate probability mixtures or Dirichlet-form sums.
- Conditional-block formulas count literal words. Midpoint products and
  residual products use ordinary group composition, not group addition.
- Counts Z_k, n_ell(h), F_r(h), and probabilities mu_{N,r}(h) are locally
  defined. Their differing names are conventional local notation; no global
  renaming was needed.
- The linear benchmark in cryptographic_history_recovery.tex:494--527 is
  explicitly over F_2. Its matrix and vector sums are valid linear algebra.
- The tensor product pi tensor pi in endpoint_buffer_routes.tex:88 is the
  law of two independent words, as stated there. It is not a group-algebra
  product and needs no replacement.
- Spectral table rows in the supplement remain real transition-matrix
  eigenvalues with their historical nonholding normalization. No numerical
  result or normalization was changed.
- Character theory is retained as a proved-input method; the new text exposes
  its matrix and scalar object types. It neither derives a new spectral theorem
  nor replaces a dependency with an unsupported counting assertion.
- The first- and second-moment covariance identities and the bound a^2/D
  remain identical. Choosing coordinates is finite-dimensional linear algebra,
  not an added assumption about the source or descriptors.

## Validation

`checks.json` confirms exact preservation of every original label and every
tagged displayed estimate in all four copies. The four copies compiled in a
standalone harness with pdflatex, without errors or overfull boxes.
`build-check.json` records the build. Cross-references to excluded manuscript
sections and its bibliography are intentionally unresolved in the harness.
Generated PDF/log/auxiliary files were removed after recording the result.

No numerical experiments, packages, commits, pushes or manuscript mutations
were performed. Final git status showed only the coordinator's preliminaries
edit and this new role directory. This is a presentation audit, not a fresh
certification of the imported proofs.
