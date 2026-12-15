# Fixed-length role: independent cone and boundary audit

Status: coordinator transcription of an analytic report. Tools were
unavailable to the worker; no worker-executed enumeration or halfway file
is claimed.

**Verdict: the proposed same-spin obstruction is valid for every fixed b.**

The worker reconstructed the saturated backward-cone argument independently.
The three root outputs require all k competing gates. Their first support
is E_1; every later support meets the preceding union once and adds two
new wires. The two outputs exposed at position i have the maximum possible
suffix dependency size, forcing them into h_i. The suffix cone has union
exactly U_i, so the third wire is the unique prefix/tail intersection.
No assumption on competing gates' output dependencies or chosen ambient
wires is needed before deriving their supports.

Fixed-support equality implies I/NOT gauges on the one-wire overlaps. The
new gates remain fully dependent, so the induction over heat-bath moves is
valid. The cases k=1 and k=L-1 were checked explicitly. In the latter the
window is still a path on 2L-1 wires and does not close the cycle.

For fixed b, the template order is independent of ambient n. Repeating the
positive identity word up to a multiple above the O(n^2) negative-witness
length supplies a common polynomial length with at least two positive
components and one negative component. Wire relabeling strengthens this
to the binomial lower bound. No extra circuit slots are introduced along
any path, and no variable-length theorem is used.

The worker additionally identified the five-wire alternating pair example:
A on {0,1,2}, B on {2,3,4}, each swapping 000 and 111. It predicted order
six and the length-12 obstruction. The coordinator subsequently verified
the order, all relevant full pair fibers, and the complete 2048-state
component, as recorded in results.json.
