# Halfway checkpoint

Exact frozen public-program implementation passes complete n=2 fiber lists
(1,360 words) and n=4 sampled fiber/product/roundtrip checks. The offset size
is the specified b, not the earlier convenience 128 bits. Every example uses
a fresh program. n=4 run completed: 64 training examples, two heldout batches
of 128 examples, split seeds fixed in the script.

Training-best endpoint-cycle threshold (>4) classified 205/256 heldout examples
correctly, 80.08% (Wilson 95% interval 74.76–84.51%). A literal syntax threshold
selected independently per feature on training, odd multiplicity count <=10,
classified 216/256, 84.38% (79.42–88.31%). These are fixed n finite attacks.
NOT parity does not show leakage at n=4 in this run: 129/256, 50.39%.

n=5 exact-program run is underway. No growing-parameter hardness conclusion
is warranted. Full permutation features use exponential-in-n truth tables;
literal count features themselves are polynomial-time.
