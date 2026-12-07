"""Copy empirical records into a supplement fragment, preserving tables."""
from pathlib import Path
import re

role = Path(__file__).resolve().parent
root = role.parents[3]
sections = root / "papers/transposition_identity_samplers/sections"

def tables(name):
    text = (sections / name).read_text()
    return re.findall(r"\\begin\{table\}.*?\\end\{table\}", text, re.S)

hurwitz = tables("hurwitz_obstruction.tex")
conditional = tables("conditional_block_sampling.tex")
assert len(hurwitz) == 1 and len(conditional) == 3

parts = [r"""% Empirical material extracted from the style worker's six assigned sections.
% Origin: rank_recursive_sampler.tex
\section{Checks of the Dense Rank-Recursive Sampler}

The rank-recursion proof consolidates a multi-agent derivation. Separate
exact implementations checked its algebraic identities and finite boundary
cases. Internal audits also examined the retained-length estimates, including
(RR.22)--(RR.26) in the main manuscript. These checks are finite evidence and
internal review; they do not replace the proof or external referee review.

% Origin: hurwitz_obstruction.tex
\section{Exact Hurwitz Components}

Exact enumeration gives the component counts below. The support-component
invariant classes coincide with Hurwitz components in these reference cases.
This finite observation does not establish such a classification for all
parameters.
""", hurwitz[0], r"""
The displayed total-variation bound follows from the mass outside the largest
component. It is an obstruction to global sampling, regardless of how quickly
the walk mixes inside its component.

% Origin: conditional_block_sampling.tex, Prefix Rejection
\section{Conditional Block Sampler Measurements}
\subsection{Prefix rejection}

The exact acceptance formula is $A_r(h)=F_r(h)/M^{r-1}$, with
$M=\binom N2$. Exact counts and interpolated formula tables suggested, for
fixed $r$,
\[
  A_r(h)=O_r\left(N^{2-r-d(h)}\right).
\]
The original records assigned higher confidence to the exact counts than to
the interpolated table. No symbolic derivation of this asymptotic is supplied
here, so it remains an empirical, formula-guided claim.
""", conditional[0], r"""
For $r=4$ prefix rejection, the observed mean numbers of trials were about
$243.6$ at $N=8,m=20$, $1334$ at $N=10,m=20$, $4809$ at $N=12,m=20$, and
$5282$ at $N=12,m=30$. The largest observed count was $100388$ trials.

% Origin: conditional_block_sampling.tex, Direct Exact Samplers
\subsection{Direct conditional samplers}

The implementations use tuple permutations $p[x]$ and composition
$(pq)(x)=p(q(x))$. They evaluate displayed words by successive right
multiplication. The length-four implementation uses the two-pair midpoint
sampler. The length-five implementation uses completion-count recursion.
Their exactness arguments appear in the main manuscript.
""", conditional[1], r"""
At $N=20$, the length-four midpoint implementation used about $10.9$ MB at
its peak during pair-fiber construction. The worst measured target-kernel
construction time was $21.3$ ms. The worst measured sampling time was about
$1.27$ microseconds per sample.

For a 6-cycle target at $N=20$, direct length-five sampling took about
$1.59$ ms per sample. Prefix rejection was estimated to take $3.47$ seconds,
about $2183$ times longer. These measurements support the direct algorithms
for the tested all-transposition instances; they are not asymptotic runtime
comparisons for arbitrary generator libraries.

% Origin: conditional_block_sampling.tex, Integrated Heat-Bath Kernel
\subsection{Integrated heat-bath checks}

The integrated kernel selects an admissible length from $\{3,4,5\}$,
chooses a contiguous block, and samples a uniform replacement with the same
length and product. Finite transition-matrix checks gave the following results.
""", conditional[2], r"""
The implementation interface is
\[
\texttt{DirectTranspositionBlockSampler.count/sample\_block}
\]
together with \texttt{block\_heat\_bath\_step}. These routines implement the
all-transpositions model. Restricted reversible-gate libraries require
different same-product completion counts.

% Origin: square_refresh.tex; summary also removed from orbit_breaking_candidates.tex
\section{Square-Refresh Measurements}

Square refresh connected different Hurwitz components in the exact small
cases. Its frequency was low for the tested implementation that chose an
adjacent position uniformly. With refresh-selection probability $p=0.05$,
the measured changed-square rate per step was approximately $0.002055$ for
$S_{10},m=20$ and $0.0005479$ for $S_{12},m=30$. These observations are
consistent with a scale of about $p/\binom N2$.

The original experimental verdict was to deprioritize this implementation
unless a proposal targeting square positions could preserve detailed balance.
This is an implementation verdict, not an impossibility result for square
refresh or a claim about the later dense-mixing construction.
"""]

out = role / "proposed/experimental_additions.tex"
out.write_text("\n".join(parts))
print(f"Wrote {out.relative_to(root)}; preserved {len(hurwitz)+len(conditional)} tables")
