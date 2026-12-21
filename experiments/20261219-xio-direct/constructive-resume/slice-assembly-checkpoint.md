# Checkpoint: separate the records before moving them

Role 2, 146675c plus direct drafts. [Contract](../plan.md).
No independent premise or new cryptographic comparison is being
postulated. This changes assembly; it is not a way of paying the
one-column comparison in [the earlier route](one-column-checkpoint.md).

**Corrected before use.** The initial quarter-width version counted
only completions inside X in the forward middle scan. That bound is
for an ordinary classical computation, not a literal n-wire witness:
Q134 requires an injective affine substitution and cannot discard
the varying output prefix. The following wider version pays for
all completions. See [the proof](slice-assembly.md).

Take k=floor(3n/4), B=2^k. Group original addresses into the N/B
parallel k-flats X obtained by fixing the first n-k bits. For each
X choose its own linear output coordinates in which the first
n-k-3 bits together with the other unchanged bits give few collisions
at each switch. This is possible by pair counting; remove the
colliding records before making the panels. Set the constant wires
to zero, write the output prefix, then replace the k
variable inputs by k new output bits one at a time, then write
the last three output bits. At each step ask for a conditional
flip on just the surviving true contexts, with arbitrary answers elsewhere.

* In the middle at switch i, either enumerate the n-k+i missing
  input bits or the k-i+4 missing output bits. On a true
  context exactly one completion matches. Use the smaller
  enumeration, so the ordinary n-wire word witnessing each
  question costs at most N^(1/2+o(1)) via Q134, including the
  prefix-filling and last three steps. Reindex completions
  injectively before testing membership in X.
* The goal is to **issue** substantially longer bit responses
  with weak utility on the supplied labeled examples and full
  comparison. They need no consistent extensions off the examples.
  The short functional witness does not give the comparison.
* Accurate bits and sparse even repairs let a separate word W_X
  send x to P(x) for every x in X. For translations within the flat, conjugate
  their exact restrictions by W_X. Each conjugate is supported
  on P(X), even with wholly unrelated completions on the other
  N-B points. The resulting exact generators for P translations
  give the Q24 Section 2 assembly in the reversed orientation.

**Follow-up.** [The quantified transfer](slice-assembly.md)
uses J=2^floor(23n/32) labeled examples and responses of length
<=2^floor(21n/32). [The directed-cut construction](panel-tree.md)
instead fits the actual switch panels without a supplied voter.
Its charge per translation conjugate is N^(31/32+o(1)) including
repairs when the sum of the switch errors per slice is <=2nJ.
It gives literal equality of the finished words in that case.
I do not know that the directed cuts meet that error budget on
arbitrary short sources, or how to issue the weak votes in general.
Neither route uses a premise on the missing comparison.
