# Joint grid of uniform headers: checkpoint

21 December 2026 on 146675c with direct drafts.
[Q230](../uniform-headers.md), [group pivots](group-pivots.md).
Fair alternative, joint change of one whole group, not separate
encoders with shared private coins.

Subtract the product of the l-1 common extras from every answer.
Now l=T^2 positions j=(a,b) have adjusted products P_j of their
own packets. When position i changes it gets the sum of all
other P_j and one dummy packet P_0 (the aggregate of all extras).
Take the T row sums and T column sums of these adjusted products.
Denote the corresponding binary incidence bits of a particular
packet t by x_a,y_b. If t has permanent label (a',b') write
r_a=[a=a'], c_b=[b=b'], or both zero for the dummy. Then

    x_a y_b + r_a y_b + c_b x_a

is exactly the coefficient of t at j, before and after any
single replacement. Indeed x=r+e_row(i), y=c+e_col(i) after
the replacement, so the two mixed terms cancel. This works
even at the omitted slot.

Implement via three thin-strip products with a common identity
interpolator and the two permanent row/column filters. This
needs only 2T aggregate header vectors. A change moves just
two of them by the same vector. Normalize every output modulo
im E, project the one common quadratic lift at fixed local
filters and restore each output individually after projection.
At the simultaneous filters all global changes are paid exactly.
Open: compare the filter changes too, or compress their cost
by another common representation. No full comparison claimed.
