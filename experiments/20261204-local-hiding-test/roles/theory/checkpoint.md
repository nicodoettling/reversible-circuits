# Halfway checkpoint

The coordinator identified a stronger obstruction than my initial statistical-
distance/SZK route: broad polynomial-time statistical mixing would put Boolean
circuit equivalence in NP, hence imply NP=coNP. I independently checked its core
steps. Two length-T local histories meeting at one word give a polynomial-size
certificate. Each exact length-at-most-5 replacement is verifiable on at most 30
active wires, a fixed constant truth-table cost, regardless of total wire count.
Canonical lift semantics then certify the original Boolean equivalence.

A common law at error epsilon<1/2 implies pairwise distance <1 and therefore
support overlap, sufficient for this certificate. Negligible mixing is not needed.
This does not refute computational hiding: disjoint supports can still be
computationally indistinguishable. A chosen-pair computational assumption does not
supply a PPT test for which local reachability component generated a sample.

The initial literature check verified Sahai--Vadhan statistical difference is SZK-
complete and SZK lies in AM intersect coAM; those facts give a weaker PH-collapse
obstruction for a generic statistical obfuscator. The local-history witness gives
the sharper project-specific result without any literature dependency.
