# F2Q-S v1 • independent control, statement only

Use exactly G, U, public k,L, output model and access restrictions in [F2Q v1](freeze-f2q-01.md), with \(r=L/d\ge2,\ m=k^2,\ d=k^4,\ w=\lceil\log_2(4k)\rceil,\ q_0=2^w,\ n=dw\). In place of the previous source, assume only DLWE-S of [C1R v1](../coordinator/C1R-statement-v1.md), defined explicitly here. Put \(f=\lceil\log_2(k+1)\rceil,\ W=4f,\ q=2^W,\ h=f^2\). At public \(k\) compare \((A,As+e)\) to \((A,v)\) with independent uniform \(A\in\mathbb Z_q^{k^2\times k},s\in\mathbb Z_q^k,v\in\mathbb Z_q^{k^2}\), and independent errors each the sum of \(h\) differences of pairs of independent fair bits. Assume negligible absolute difference for every uniform strict classical PPT test. No conversion to another noise law.

Use the C1R bit expansion as follows. Put \(b=4k,\ v_0=\lceil\log_2(2h+1)\rceil,\ D=bv_0+k,\ \ell=kW+D,\ \Delta=bW-\ell\). A seed is a uniform \(b\times k\) matrix over \(\mathbb Z_q\) and an independent uniform \(\ell\)-bit state. Keep the matrix fixed. Split the state from high to low bits into \(k\) residues and then a \(D\)-bit rank \(z\). Take the unique error vector in lexicographic order on \([-h,h]^b\) whose exact product cumulative interval, closed on the left and open on the right, contains \(z/2^D\). Serialize the matrix times these residues plus this error modulo \(q\), \(W\) bits per coordinate, high bits first. Use the first \(\ell\) bits as the next state and append the remaining \(\Delta\) bits to the expansion. Repeat and truncate at \(B=(r-1)n\) bits.

Use these bits in order as the internal boundary vectors \(Y_1,\ldots,Y_{r-1}\), \(w\) bits per coordinate, high bits first. Use a fresh independent tape suffix for all but the last sign bit. The emission rule is the one in F2Q v1. The machine retains two cursors running on the **same** seed for consecutive \(Y\) values.

## Claims

1. The sampler always closes in uniform strict polynomial bit time and \(O(k^2\log k)\) charged peak space. It uses exactly \(bkW+\ell+L-1\) external fair bits. The F2Q statistical lower bound and rewind exceptions apply unchanged. No promise of a generic advantage against other redesigned seeded samplers.
2. For every PPT-computable polynomially bounded \(r\ge2,Q\ge1\) and uniform strict classical PPT observer, with \(T=\lceil B/\Delta\rceil\), a uniform single-challenge test at \(k\ge4\) gives
\[
 {\rm Adv}_{Q}\ \le\ 2^{\lceil\log_2(QT)\rceil}{\rm Adv}_{\rm DLWE-S}+QT\,2^{-k}.
\]
The output one-word TV is at least \(1-2^{bkW+\ell-B}\). The assumption is the sole unproved premise for security, with no relation to the original F2Q source required.
3. Classify very small \(k\), all-zero and maximal tapes, independent seeds in the two cursors and one-way tape replacement without redesign. Check the source quantifiers and parameters when the expansion is replayed rather than independently regenerated.
