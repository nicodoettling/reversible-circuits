# Phase contrasts: independent checkpoint

20 December 2026. [Q94](../phase-contrasts.md), [December B](../plan.md).

Section 5 checks: the count uses agreement of two **linear**
maps on a subspace, and the coordinate basis in the quotient is
common to all rows and all the covered tables. The union of the
common bad spaces has to be replaced by their linear sum, as in
the note. There is no sum of errors over the large family.

Positive direction for a given complete binary table. Suppose
f(i,j) is a dot product of two unknown r-vectors p_i(j),q_j(i)
which are piecewise constant along each row and column, with s
changes in total. In a rectangle, rows and columns with no change
give a submatrix of rank <=r. Repeatedly remove the rows and
columns of a nonsingular minor of order 2r+1 while such a minor
exists. Each such removal touches at least r+1 changing lines.
Print the remaining rectangle by a rank factorization and recurse
on the removed row strip and complementary column strip. Split
the long axis of each strip into g consecutive groups. Total new
axis size is at most the parent size plus O(g) per change. A
fixed breakpoint can occur in two descendants per level, not g.
Choosing g=2^ceil(sqrt(h)) should give price
2^O(sqrt(h)) (r+1)(I+J+s). All decisions use just the table.

Checking the two-sided cost and combination with [Q93](../affine-residual.md)
row predictors. No unknown labels or numerical phase data are
inputs to this procedure.
