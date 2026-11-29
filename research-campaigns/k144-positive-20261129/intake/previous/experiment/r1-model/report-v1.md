# U2 source and matched-reference report

**Verdict.** Keep the frozen K144 realization for construction and obstruction research. The author proof establishes H1 and H2 at its stated scope, pending nonauthor exact-version review. The model has a faithful finite bridge reference through length four on its first actual member. No computational hardness assumption or security reduction is proposed in this role.

## Parameters and result

For each s≥15 there are exactly 144 equally weighted, self-inverse, distinct gates, each acting on the 18s-bit encoding of one point of the six-dimensional grid of side 2^(3s)−1. The generated group on valid labels is Alt((2^(3s)−1)^6), with all invalid labels fixed. The literal counting-uniform identity-word law exists exactly for lengths 0, 2, and all m≥4. Each gate, including its inverse, admits a polynomial-time clean reversible implementation. A source-attributed, self-contained proof of generation, faithful action, feasibility, point costs and uniformity is in proof-v1.md. The factual source scope is the special degree family in arXiv:math/0505624v1, Theorem 1.6 and §2, with one explicit choice of the indexing and ring generators. There is no reliance on an all-degree symbol construction.

## Positive and negative length-four certificates

Let f_a be the literal involution of symbol a. For each pair (a,b) the script computes a class key before evaluating any point. All (a,a) have the identity key. Distinct symbols swap order inside a key only under the following universal sufficient tests.

1. If their axes differ and both coefficients are constant, the point updates involve disjoint coordinate fields.
2. For same-axis shears 1+X and 1+Y, all coefficients are fixed on each line. XY is zero if the source block of X differs from the target of Y, or if the product of the coefficients vanishes. YX obeys the analogous test. The coded special zero product is A²=0. If both XY and YX vanish, reversing the factors preserves the product. This argument also licenses different coefficients on the same root.

Hence every key is a subset of a true equality class. Merge neither different keys nor different literal singletons on the basis of equal probe values. To prove distinctness across keys, begin with one partition containing all key representatives and all 144 individual symbols. Split each nonsingleton block according to the image of the next concrete point; repeat while any nonsingleton remains. Once all blocks are singletons, every pair of different representatives has an actual separating point among those recorded. This proves the key partition equals the true pair-product partition at s=15. Including the single letters proves that no single endpoint equals a two-letter endpoint, as required by the exclusion of m=3. Thus the exact count for m=2 is the number in the identity class. At m=4, a word a b c d is identity exactly when f_a f_b = f_d f_c. Summing n² over endpoint buckets of sizes n gives the count. If a literal uniform decoder for this finite case is desired, draw an endpoint bucket with weight n², draw two independent uniform ordered pairs within it, print the first pair followed by the second in reverse. This proof accounts for all multiplicities and needs no full permutation table.

## Exact output at the first degree

The size histogram of the 14,887 length-two endpoint buckets is 9,180 singletons, 5,706 doubletons, and one 144-element identity bucket. Exactly 20 deterministic witness points split the complete proposed partition. The m=0,1,2,3,4 bridge counts are 1, 0, 144, 0, 52,740. The actual degree is (2^45−1)^6 at s=15. The certificate uses 20,736 pair products. It also checked 3,312 cases of an involution and correspondence with the packed input convention, including invalid labels and field endpoints, and checked the odd relation and the highest line rank as described in the finite plan. The expected output of a repeat is byte-identical at the same s; use a fresh destination. Random-looking inputs are fixed SHAKE256-derived witnesses and the certificate validity is deterministic.

The complete raw output is in reference-s15-v1.json. The job record is r1-ref-s15-v1 in the campaign's jobs.json. The coordinator ran the sealed v0.4.4 bounded helper with 0.5GiB address-space ceiling, 120s wall limit; child command and estimate are in finite-plan-v1.md. Python 3.14.4, standard library only, worktree base 72ff6e626d0b10815459607c0e87a0bd163f15c9. The experiment checks a true member at short length; arbitrary larger s and asymptotic growth follow only where separately proved. All checked m=4 returns have even parity for each literal symbol, by the certified partition. This small test cannot measure parity behavior at growing m.

| Candidate | Matched target | Identity | Components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| Pair-bucket reference decoder | K144, s=15, m=4 | Every possible output | Covers every literal return | All 52,740 words have one recipe per eligible pair of ordered pairs once bucket is specified | Keep as finite reference |

## Exact-version audit inputs

| Path in this role | SHA-256 |
| --- | --- |
| model-v1.md | 8819e40a019aac4e982dc779d5fc2cf0c8c7aacce11aeaa607c8dd1388a37082 |
| proof-v1.md | 107821fe2dc3edc6e313ff1f2688e0ec2d7d1cc2d1fdb50c71f135aae15d7adf |
| k144_v1.py | 42b197cb0246b0a796f6445f60de062fe8dc70521516bc81ae45e35957a3a6e8 |
| small_reference_v1.py | 07cae30c78d19706dffb0deae2e842196dce5196174ae5e8330f11d5d45e75d2 |
| reference-s15-v1.json | d985b8769db53eb51f14dbcfc921371c4b29a169e8a85e4154cd754b661c63e7 |

No attempted bulk enumeration was necessary. A nonwrapped shift, changing line numbering after freezing, shrinking s below 15 with one matrix, or silently changing the symbol weights requires a different model. The next obligations are a nonauthor source/cost/code audit and coordinator replay of the decisive faithful reference, followed by the separately declared construction-class claim.
