# A triangular bridge sampler at sparse linear lengths, author proof v1

## Statement

Let q=n-1, n>=2. Gate i is I+E_{i,i+1} on n binary column wires, indices increasing along a path. Each of the q literal symbols appears once with equal weight. Products act rightmost first. Fix any even nonnegative L with L<=q/16. An algorithm samples the counting-uniform law U on length-L identity words exactly in expected bit time polynomial in n,L. On every fair-bit tape its capped version returns a length-L identity word, within TV 2^{-k} of U, in strict bit time polynomial in n,L,k. The bound also holds trivially for L=0 in any dimension, n=2 at every even L, or L=2 at every n>=2 (the latter uses a single uniform symbol, doubled, with a capped fair-bit draw). For n=1 the empty word is the only feasible word. At n>=2 parity on the first superdiagonal rules out every odd length, and repeating gate 1 yields every even length. Use k equal to the position of the first 1 after the binary point of a promised terminating binary fraction 0<epsilon<1. Then 2^{-k}<=epsilon and k=ceil(log2(1/epsilon)).

The following construction covers the sparse linear regime. The coordinator's dense construction has separate hypotheses. No proof here covers the remaining lengths.

## S1. Active runs and the proposal

A site is active if its generator appears. A run is a maximal interval of consecutive active sites. Sites in distinct runs act on disjoint wire sets, so a word's matrix is identity exactly when every run's literal subword is identity. Even multiplicity at each site is necessary because projection to the first superdiagonal is additive. We use both facts in defining a superset P of the true bridges. Require even positive multiplicities on all active sites, and impose component identity only on runs with local total letter count t at most T. This criterion decomposes over the runs. In particular P contains the target support. Define
\[
 b=\lceil\log_2(2(q+1)^2(L+1))\rceil,\qquad T=\min(L,2b).
\]
Taking T even leaves the cutoff between complete feasible local lengths. We will draw uniformly from P and test the actual endpoint. Every successful output then has law U.

## S2. Literal counting and unranking

For each j consecutive active sites let A_{j,t} count allowed length-t subwords using each of these sites. For t>T use the even-positive count
\[
 P_{0,t}=1_{t=0},\quad
 P_{j,t}=\sum_{2\le e\le t,\ e\ {\rm even}}\binom{t}{e} P_{j-1,t-e}.
\]
It counts the positions of one specified site and fills all remaining slots using the other j-1 sites. For t<=T count via forward dynamic programming over all reached (M,B) at depth h<=T on these j sites, starting at (I,emptyset), extending (M,B) by letter i to (M g_i,B union {i}). Store exact integer prefix counts. The required entry is the count at (I,all j sites) at depth t. For j>t/2 a nonempty identity or even-positive word is impossible. To decode an exact local word backwards, at endpoint (M,B) enumerate last symbols i in B. The preceding matrix must be M g_i, because g_i is an involution. Its preceding mask was either B or B minus {i}. Enumerating these disjoint cases with their depth-(h-1) counts gives a rank decoder. For the parity-only case, decode the same subset position and count choices as in P_{j,t}.

Let F(a,l) count length-l proposal words on an interval of a available sites. F(0,l)=1_{l=0}. If the first site is unused there are F(a-1,l) words. Otherwise take a first run of j in [1,a] sites, with a mandatory unused site immediately after it when j<a. Its t positions are interleaved arbitrarily with all later run subwords. Thus
\[
 F(a,l)=F(a-1,l)+
 \sum_{j=1}^a\sum_{t=2j,\ t\ {\rm even}}^l
 \binom{l}{t} A_{j,t} F(\max(0,a-j-1),l-t).
\]
The decomposition is unique. Order the cases, subdivide their products by integer division into ranks for the position subset, local subword and rest. Filling these positions gives a bijection from [0,F(q,L)) to the literal proposal words. No symmetry factor for identical letters or indistinguishable runs is omitted; the sites are labeled, the positions of the local run are a subset, and its own word is literal.

## S3. Polynomial local state count

At depth h on j sites, encode a word by its counts m_i and, for each adjacent pair i,i+1, its projection to these two letters. The counts form a weak composition of h into j parts and thus have at most 2^{h+j} possibilities. Given them, the string of bits recording each pair projection has length m_i+m_{i+1}, summing to at most 2h across pairs. Equal records imply equal products: identify the kth occurrence of each symbol. Its order against all occurrences of its own symbol and of either adjacent symbol is fixed by the records. The transitive closure of these precedence constraints is a poset (it has the original word as a linear extension). All words with those records are linear extensions of that same poset. Two extensions can be joined by swaps of adjacent incomparable occurrences: move the first occurrence of the desired extension left across its predecessors in the other list, none of which can be required before or after it, and iterate. Incomparable occurrences have distinct, nonadjacent site labels, so the swapped gates commute. The records also determine the used mask. For j=1 the count alone suffices. Hence at most 2^{j+3h} distinct (M,B) appear, regardless of the full order of UT_{j+1}. We only build short-run tables for j<=T/2. Their total state count is bounded by (T+1)^2 2^{4T}; T=O(log(q+L+2)). The algorithm explores reachable states forward and never instantiates the full group. This is what permits a cutoff proportional to log q, even when the group order is superpolynomial in q.

## S4. Tail in the actual proposal by double counting

Assume L>0 and L<=q/16. Write W uniform on P. For any fixed spatial interval I of j sites and integer s>=1 consider the event that I is an entire active run of total length t=2s>T. Necessarily j<=s. Fix a member w of this event. Delete its 2s run letters, keeping the deletion positions and all outside letters. On the fixed parity class of sites {1,3,5,...} choose p eligible sites, namely those whose distance from all outside active sites is at least 2. At most L/2 sites are active outside; each forbids at most three sites. Hence p>=floor(q/2)-3L/2, in fact p>=ceil(q/2)-3L/2 with this parity class. All eligible sites are pairwise nonadjacent. Fill the marked 2s slots with s distinct eligible sites, each appearing exactly twice, in arbitrary order. The new sites are isolated, their double subwords are identity, and every preexisting outside run has its old subword and its old neighbors except for the removed run. Therefore the output w' belongs to P. The number of outputs per w is exactly binom(p,s)(2s)!/2^s. We may lower bound p uniformly by p_0=ceil(q/2)-3L/2, which is an integer because L is even. We have p_0-s+1>=q/2-2L>=3q/8>0.

Conversely, an output w' has at most L/2 labels appearing precisely twice that one could mark, hence at most binom(L/2,s) choices of the replacement set. Marking them recovers the 2s deletion slots and all outside letters. The original slot filling was an even-count word on the j known sites. Every such word can be obtained by pairing its positions and assigning one of j symbols independently to each pair. Consequently there are at most (2s)!j^s/(2^s s!) inverse fillings. This upper bound allows missing sites or invalid run words and thus still bounds the actual number of preimages. Counting (w,w') pairs yields
\[
 \Pr[I\text{ is a run with }2s\text{ letters}]
 \le \frac{\binom{L/2}{s}j^s}{(p_0)_s}
 \le \left(\frac{e L j}{2s(p_0-s+1)}\right)^s
 \le (e/12)^s<2^{-s}.
\]
Here (p_0)_s is the falling factorial. The binomial bound follows from s! >= (s/e)^s, for example by summing log i >= integral from 1 to s of log x. The last inequality uses j<=s and L<=q/16. Summing over at most q² choices of interval and at most L+1 choices of its total, if T<L every s with 2s>T satisfies s>b. The union bound is at most q²(L+1)2^{-b}<=1/2. If T=L every run is short. Thus at least half the actual proposal lies in words with all runs checked. All these words have identity endpoint by S1. This argument uses a direct uniform count in P, without conditioning estimates transferred from the iid law.

## S5. Runtime, fair bits and fallback

Prepare all integer tables for S2, write H=F(q,L), and use root rank blocks of width ceil(log2 H). If H=1 the sole word is a bridge (the fiber contains the repeated-first-gate word). For H>1 a trial draws a new uniform block, rejects immediately if it is at least H, else unpacks its proposal word and tests the triangular endpoint. Every identity word has one rank and equal per-trial mass; acceptance occurs with probability at least (H/2^{ceil(log2 H)})/2>=1/4. After every possible sequence of failed trials, the next trial is independent and has the same success probability. The exact loop therefore terminates almost surely, has mean at most 4 trials, and outputs U. In the strict version use at most 3k trials and then the known word g_1^L. Its failure probability is at most (3/4)^{3k}<=2^{-k}. Coupling identical successful draws gives the claimed TV and every returned word evaluates to identity. For precision and empty/singleton cases use the conventions above.

All counts are at most max(1,q)^L, with number of bits B=1+L ceil(log2(q+1)). Binomials used in the tiling and unranking are also at most 2^L. Tiling, binomial and parity tables require polynomially many operations on O(B+log(q+L+2)) bits. The local tables cost at most polynomial(q,L,T) times 2^{O(T)} insertions or queries of keys of O(T²+T) bits. Even linear scans of such a dictionary and schoolbook arithmetic yield polynomial bit complexity. Forward decoding a run or the tiling, unranking a subset and testing the endpoint by column XOR also have polynomial bit cost in q,L. Explicit output has L gate labels. Random cost is O(B) expected or O(kB) strict. Storing all state maps, table entries and position arrays uses polynomial space. This theorem's high polynomial degree is a limitation of its proof bound and implementation.

The small validation should compare the exact proposal decoder against all literal words for both dimensions where runs commute across gaps and cutoffs that deliberately allow nonidentity words. Exact tiny successes and failure tapes do not certify the asymptotic rejection bound. Dependencies S1 → S2,S4; S2,S3,S4 → S5. Status is author-proved pending nonauthor and exact-code checks.
