# One rounded stream, no mask expansion

Role 2, 21 December, base 146675c. [Contract](../plan.md),
[TT](tracks.md). **Unrestricted B open.** I am working on
the public use of K, not integer lifts of the two-key difference.

Keep the two input arrays per slot of TT. Use only its own two
arrays in the row, no matrix of all slots. Use Q itself, without
the enlarged modulus or the selector. Write Y for the M by
(2d1+1) array of these two streams and the last column Delta W.
For active key h draw a fresh uniform vector p, give out l=p+h
mod Q and ask to print one private stream

    K(m) = highbit(Y_m p + offset mod Q).

Read by XOR with highbit(Y_m l + offset mod Q). The offset can
be a single public uniform residue shared even over all addresses.
By the half-turn identity the answer is the required bit except
on a boundary event of probability <=2 M H0/Q per row. Verify
the output and handle failures explicitly. This needs one bit,
not an arithmetic estimate at every precision.

In the matched change keep l fixed, so the two p's differ by
the difference of the two actual decryption columns. The **whole**
K tables agree except with probability <=4 M H0/Q. The unused
track switches of TT still use only the ordinary input. A literal
common table therefore proves the full comparison at excessive
price. Scanning the input ciphertext arrays with the private p
is cheap but giving a description of that scan is a different
publication from giving the table. The first open line is the
short publication, not equality of tables. I will separate the
two budgets and the price of further arithmetic transformations
in the proof note.
