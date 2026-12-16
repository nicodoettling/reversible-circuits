# Reducing the window

Target the uniform law on ordered words of m transpositions of [N] with
product g, acting rightmost first. Identity requires even m. Test the
half-lazy nonwrapping contiguous heat bath of one fixed width w <= m,
uniform start and uniform same-product replacement, including w=2.
Compare with the overlapping block bath at width O(N log N).

Test whether marking can replace all-deck synchronization. Use a reserved
square, erase auxiliary holds, change the outside one gate at a time,
then transfer control to a fresh marked block. Check both the per-input
cost and the visit count. Test the shorter-length obstruction separately.
Failure modes include slow entry into marked records on exceptional
words, loss of parity at a splice, density loss on transfer and a bias
from selecting a horizon. Check N=2, empty, odd and doubled words,
S3 length 4, S4 lengths 4 and 6, and nonidentity endpoints.
Use exhaustive deterministic tests with Python only. No burn-in,
thinning or stochastic seeds. Exact commands and outputs go in the
manifest. All claims pending proof checks.
