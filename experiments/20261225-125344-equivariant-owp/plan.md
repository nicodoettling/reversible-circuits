# Exact conjugated moves from other primitives

- Started 25 December 2026 UTC at repository commit 33810ef56aab5bf147e8f9d96dc4f1376206af8e.
- Target is the uniform input and output on s bits for an ordinary length preserving permutation. Classical public circuits are fully visible. Distinguish a fixed presentation from a sampled key.
- Apply functions rightmost first. The auxiliary chain picks a fair bit b and applies left rotation followed by XOR of b into the last bit, transported by the permutation. No holds, block sizes or boundary truncation. No physical sampler is changed.
- Test the proposed construction from a commitment or homomorphic hash over a binary extension field. Separate the structural theorem, the reduction and the uninstantiated source assumption.
- Check the field identity, exact bijections, the two public moves, the direction of the shift, path counts, support sizes, last bit and the security reduction on transparent examples. Include widths 3 and 9 and multiples. Check larger parameters symbolically or by basis. Inspect fixed versus keyed setup.
- Failure modes include assuming the desired one-wayness again, expanding digests, invalid strings, checking a weaker shift, and treating setup security as security after fixing a key.
- Run python3 -B check.py > results.jsonl in this directory. Use Python 3.14.4 and the standard library only. Exhaustive or deterministic examples use no random seeds. No empirical hardness conclusion is intended.
- Record verdict, limitations and inventory in report.md.
