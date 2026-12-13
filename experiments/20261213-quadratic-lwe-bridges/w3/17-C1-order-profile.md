# W3 • C1 end cuts with adaptive write order

**Supplement, proved here by author argument.** This is an informed extension after W1 [§4](../w1/review-order-statement-01.md), SHA256 84f43a658998f03a688ec078958a41d5a56664782dbcfc56720166fed28aea0b, and coordinator [C1 order](../coordinator/C1-order-proof-v1.md), SHA256 78ef93597ff8eb96e8b97da9a018e618098ff6e29aab52b6a0eacca43260995a. Their results are not prior endorsements of these extensions. The following mathematical algorithms have no implementation or new finite execution in this file. The signed rotation library is outside this argument.

Use [C1 order statement](input-C1-order-statement-v1.md) throughout. The target U consists of all equally weighted ordered literal returns. Write \(A=ak=k^3,\ p=2A+4a+1,\ f=\lceil\log_2(k+1)\rceil,\ q=2^{4f}\). The A classes are the two signs per v coordinate, so this part commutes with all data and has one signed-sum equation per class. Set \(L=rp\) in a fixed positive quadratic band. Then \(n=\Theta(pf)\), \(r=\Theta(pf^2)\). Limits are in k.

For any efficiently prescribed integer \(p\le m=o(n)\), the optimal state plus future received bits **at the single cut** \(t=m\) or \(t=L-m\) is
\[
 m\log_2(n/m)+O(m).
\]
Here the lower bound means a threshold with negative \(O(m)\) and overwhelming probability at negligible word TV, simultaneously over such cuts. The upper bound means a threshold with positive \(O(m)\) on every tape, by potentially different machines for different m and sides. They give negligible TV, return on every tape and receive zero help. Earlier and later space may be larger. The early upper construction simultaneously respects this upper bound at every cut \(t\le m\). This last statement uses m in the threshold, without asserting a uniform \(t\log(n/t)+O(t)\) upper bound over the whole initial segment. The input m may be public, or a uniform polynomial-time function of k and L computed before streaming. Its value is charged in state if retained.

## Lower bound from occupancy

Use the single-union argument of [15](15-C1-order-statement-review.md), or O2b. For every fixed subset of slots, take its smaller side of size h. At these h, \(h<r\) eventually, so one free-pivot deletion from every column can be made on the larger side, leaving **all** h small-side tags independent uniform modulo p under F. Such a deletion is valid because each column has one linear clock equation, and any one column slot is solvable given the offset and remaining tags. The larger side retains at least \(L-h-p\) free slots.

Let K count A classes meeting the smaller side. On complete A coverage on the larger side the atom for any required partial signed A sum is at most \(q^{-K}\), by the two-sided pivot argument in 15. Otherwise charge the failure cost \(A\exp(-2(L-h-p)/p)\) for these fixed slots. The expectation of the atom is bounded using
\[
 \mathbb E_F q^{-K}
 \ \le\ \sum_{j=0}^A \binom Aj q^{-j}
                 ((2j+4a+1)/p)^h
 \ \le\ 2^A q^{(4a+1)/2}
           \left(\frac{2h}{ep\ln q}\right)^h .
\]
For the first inequality union over every possible set of j occupied A classes. The allowed tag alphabet has size \(2j+4a+1\). For the second set \(z=j+(4a+1)/2\) and maximize \(z^h e^{-z\ln q}\) over positive reals at \(z=h/\ln q\). In base-two logs, \(A=O(h)\), \(a\log q=O(h)\), \(p\ln q=\Theta(n)\). The larger-side failure is at most \(2^{-\Omega(p f^2)}\), since \(h=o(n)\) and \(L/p=\Theta(p f^2)\). Thus their sum is at most
\[
  2^{-h\log_2(n/h)+O(h)}
\]
uniformly on the indicated range. This upper-bounds every per-event probability under uniform schedules followed by the actual conditional return-fiber law. Compare the entire union once to U at cost ζ and once to the competitor at cost δ, plus δ for possible nonclosure. Union over polynomially many pairs \(s+b\le h\log_2(n/h)-C h\) and cuts, taking the fixed C larger than the implicit constant. The conclusion follows since \(h\ge p\) and ζ and δ are negligible.

For comparison, when \(h\ge c n\) with any fixed \(c>0\), the original \(q^{-A}\eta_h\) is at most \([2^{-4f}+2\exp(-2(h-p)/p)]^A=2^{-\Omega(n)}\). Thus the broad assertion “every \(h\ge p\) forces \(\Omega(n)\)” fails precisely in an end regime exemplified by \(m=p\). At \(p\) the correct order is \(p\log f\). The finite bound and the deep-cut conclusions remain intact.

## Common upper-bound parameters

Use the W1 §4 design
\[
 d=\lfloor pf/m\rfloor,\quad W=\lceil p/d\rceil,\quad
 a_0=\lceil A/d\rceil,\quad R_0=16fd,\quad C=WR_0.
\]
Eventually \(d\to\infty\), \(d\le f\), \(a_0<m\), \(W+a_0=O(m/f)\) and \(16pf\le C\le32pf\). The ordinary candidate block consists of W designated columns in \(R_0\) rows of the first \(r-1\) clock rows, with fixed row-major candidate order. A marked tag is either sign of one of the first \(a_0\) A classes. There are \(2a_0\) such tags. Under ideal F the marked count Y has binomial mean
\[
 \mu=C\,2a_0/p\ \ge\ 32 f A/d\ \ge\ (32/7)m ,
\]
using \(p\le7A\). Since \(\mathbb E e^{-Y}\le e^{-(1-e^{-1})\mu}\), the probability \(Y\le m\) is negligible by Markov's inequality. All designated blocks leave many entire free rows untouched, as \(R_0=O(f^2)\). Use a deterministic increasing zero-coefficient return at the finitely many parameters where any required dimensions or inequalities fail. This means repeating \(0,\ldots,p-1\) as tags for r turns.

An increasing j-subset of candidate indices \(z_1<\cdots<z_j\) from \(0,\ldots,C-1\) has colex rank \(\sum_{i=1}^j\binom{z_i}{i}\). It ranges bijectively through \(0,\ldots,\binom Cj-1\), by sorting first by largest member, counting all smaller choices, then recursing. For \(j\le m<C/2\) the rank has a fixed available field of
\[
 \left\lceil\log_2\binom Cm\right\rceil\le m\log_2(n/m)+O(m)
\]
bits, since \(\binom Cm\le(eC/m)^m\). All ranks are integer. Compute binomials by bounded integer products and exact division. Their storage or that of rank-update temporaries can be erased before a write. Keep one rank across the designated cut, with explicitly encoded field size or lengths in \(O(\log(k+L))\) bits. A sequential bit machine may truncate or clear the surplus scratch tape, restore its head and retain no content or uncharged address information through it. Evaluation is polynomial in \(k,n,L\) even if these operations are repeated at every write.

## Early construction, through m simultaneous writes

W1 §4 already supplies a valid pointwise counterexample at m. The following online version gives small states throughout these first m writes.

Scan ordinary candidates, drawing fresh free uniform indices until m marked positions have appeared. Emit exactly the marked slots upon encountering them, using fresh uniform raw coefficients in R. Update the colex rank, marked count, candidate position, per-column tag sums on the W columns **of emitted slots only**, and signed A displacements on the \(a_0\) classes. Keep no data about skipped indices. If the remaining number of candidates ever equals the remaining required marks and is positive, force every remaining selection to have a fixed marked tag, raising a fallback flag. Couple to the ideal scan by continuing the unused ideal draws hypothetically. On this forcing branch even all remaining successes could produce only m marks, so the exceptional event has probability at most \(\Pr[Y\le m]\). It guarantees exactly m writes before further processing on every tape. Before each write erase all temporaries except these records and a single symbol, index and ordinary counters. The stored rank contributes the displayed upper bound. The remaining records cost \(O((W+a_0)\log(k+1)+\log(k+L))=O(m)\) bits.

On the normal branch reconstruct the selected positions by unranking. Before the final selected position, each skipped ordinary candidate is now drawn independently uniformly from the unmarked alphabet. Every other unprinted free position receives a uniform unrestricted tag. Choose the clock offset independently, use the saved column sums and solve the final row. This is the exact F conditional resampling of skipped and remaining free tags given the selected positions and their exact printed tags. The restriction that no forcing was triggered is a function of the selected positions. Each skipped slot before the last mark is restricted only to being unmarked. There is no need to observe any printed literal again.

If the unprinted positions contain every class, make one unprinted pivot per class and draw independent free coefficients. All printed coefficients are independent free coordinates in this conditional law, and affect the completion only through their saved A displacements. The other classes, including center, are entirely unprinted. Solve their linear equations and then the center at a Y pivot. The probability of failure of unprinted coverage is at most \(M\exp(-(r-1-R_0))\) from untouched rows alone, where M is the number of data classes. On this failure or on forcing, fill unprinted free tags by zero except for one unused full increasing row, solve the final clock row and set all unprinted coefficients to zero except the positive A occurrences on the increasing row. Give those the negatives of saved A sums. The other data are untouched and centered. This closes on every tape. Thus the ideal law differs from F with true conditional returns by at most the two failure probabilities. Transfer once to U at ζ.

## Late construction, at \(L-m\)

To leave just m future slots with a low-complexity conditional law, keep one **specified pivot slot and exact tag per active A class**. This additional design avoids a coverage problem after resampling. Use a disjoint anchor block of the same W columns in \(R_1=16 f^2 d\) further free rows. It contains at least \(16pf^2\) positions. Each active A class misses it with probability at most \(e^{-32 f^2}\). The total row count \(R_0+R_1=O(f^3)\) leaves many untouched full free rows.

Start by drawing all free tags and the offset under F and solving the last row. For each of the \(a_0\) active A classes choose its first occurrence in the anchor block. Also select the first \(m-a_0\) marked positions in the ordinary block. The set P of these two selections comprises the **future** m slots. Require all anchor choices to exist, enough ordinary marks and coverage of all inactive and non-A classes in the untouched free rows. On any failure, use the deterministic return from the beginning with its simple index counter. Probability of failure is bounded by
\[
 a_0 e^{-32 f^2}+\Pr[Y\le m]+M e^{-(r-1-R_0-R_1)}.
\]

On success, for every active class reserve its anchor occurrence as pivot. Use the untouched rows for all other pivots. Assign the raw coefficients of the \(L-m\) slots outside P by the uniform free-coordinate rule and solve their pivots, including Y. Active-class entries outside P are all free, and none of the B, X or Y entries occurs in P. Thus this step uses no unknown coefficient on P. Emit all \(L-m\) slots outside P in a fixed order such as increasing final position.

At this cut retain only the following, clearing surplus scratch before committing the last of these writes.

* One colex rank for the \(m-a_0\) ordinary selected slots.
* The anchor slot and exact tag for each of the \(a_0\) active classes.
* The sums modulo p of ordinary selected tags in each of the W columns and the signed displacements modulo q on the active classes already printed.
* Control, counters, one output buffer if needed and the success flag.

The leading storage term is the one rank. All other storage costs \(O((W+a_0)\log(k+L))=O(m)\) because L is polynomial. The arrays previously used for tags and prior coefficients are gone.

After the cut reconstruct P. Independently in each column draw an ordered tuple of ordinary selected tags uniformly from the marked alphabet subject to that column's saved sum. For \(j\) slots, compute counts by the recurrence \(D_0(v)=1_{v=0}\), \(D_j(v)=\sum_{i\text{ marked}}D_{j-1}(v-i)\) on \(\mathbb Z_p\). Initially the requested count is positive by construction. A rank in \([0,D_j(v))\) always descends to a valid tuple by lexicographic interval subdivision. This uses polynomial bit time and polynomial post-cut memory, since \(D_j(v)\le p^m\). Draw independent uniform coefficients for these ordinary slots. Solve the signed equation of each active class at its preserved anchor using the stored past displacements and the new coefficients. The new column sums restore the clock, every active class has its required pivot, and all other data including center have already closed. Emit precisely the slots in P. Every tape closes.

To verify the conditional law, fix the offset, the outside tags, P, its anchor tags and ordinary column sums in the original F draw. Ordinary selected positions are constrained to the marked alphabet. The first-mark rule adds restrictions on **outside** skipped positions only. The first-anchor rule also remains unchanged, and the untouched-row success test is outside P. The last clock row is fixed precisely by the saved sums and outside tags for this comparison. Hence every such ordinary tuple has the same prior mass and the only remaining restrictions on it are independent column sums. Outside coefficients are uniform free entries with the outside pivots solved. This law, conditional on the fixed records, is the same for every possible ordinary tuple because the A equations have their fixed pivots inside P. Thus redrawing those tuples and then drawing the remaining free coefficients preserves the ideal joint law on success. The machine needs only the indicated summaries to perform these draws. The argument does not grant access to the actual outside record. This proves negligible ideal TV after charging initial failures and the tilt term once.

## Strict finite randomness and scope

In both mathematical algorithms use fresh one-way fair fields. A uniform choice from a positive integer range D can be replaced by \(\lfloor D X/2^b\rfloor\) with \(b=\lceil\log_2 D\rceil+k+\lceil\log_2(L+1)\rceil+8\) and X uniform b bits. For \(D=1\) use the unique answer. The discrepancy at each step in TV is at most \(D/2^b\). Even a crude polynomial count of reached choices gives negligible loss by first-discrepancy coupling, including conditional ranks. R choices are exact w-bit fields. At early write cuts, the large fields are discarded first, and all actual rank resampling for the late construction occurs after its cut. These are strict polynomial bit-time implementations under the charged configuration model. They may use far more than \(o(n)\) workspace elsewhere. This distinction is essential and leaves the simultaneous deep-cut lower bound intact. The proof does not provide sublinear peak statistical space.
