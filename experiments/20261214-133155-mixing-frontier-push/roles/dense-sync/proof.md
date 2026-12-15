# Worker proof and further-route limits

Coordinator transcription of the tool-less worker's analytic report. The complete reconstructed phase proof is in ../../proof.md. It proves all-root synchronization using K=ceil(1024N³log N) scattered fresh squares with failure at most 2N^-12/(1-N^-12), preserving the original root multiplicity and hybrid-splice arguments.

## Radius-two rate

For q=(12)(34), a fresh square coalesces q with the reference with exact probability

`8(N+2)/N^4`.

To count, normalize the entrance reference to identity. For transpositions a,t the second conditional instruction, taking reference a to identity, takes t to identity with probability C(a,t): 1 if a=t; (d+2)/N² if a,t share one endpoint; 4/N² if disjoint. Thus `E_a C(a,t)=(N³-4N+4)/(dN²)`.

A first step can leave q at a transposition only via: reference fallback at a moved label, contribution 4(N³-4N+4)/(dN⁴); reference fallback at a fixed label with a a discrepancy edge, contribution 8(N-4)/(dN⁴); or a reference ordinary instruction that triggers the other deck's fallback, contribution 4(N²+4)/(dN⁴). Their sum is 8(N+2)/N⁴. The coordinator independently enumerated N=4,...,16.

For N>=6 a prescribed gate disjoint from a distance-two discrepancy never coalesces the pair. If the discrepancy is a 3-cycle, a fallback at one of its three moved labels, probability 3/N², converts it to two transpositions; otherwise the type remains a 3-cycle. If the discrepancy is already two transpositions, disjoint gates preserve that type. Exact checks cover N=6,...,16.

An adaptive sequence of such gaps can reset a surviving pair to the slower type before every fresh square. It can wait until the geometric reset succeeds; this takes a random number of intervening instructions. Hence an O(N² polylog N) square count cannot hold uniformly over this stronger class of causally chosen gaps. This is not a lower bound for the fixed prepared word, for the pair chain, or for K345. Fixed-gap type control remains unresolved.
