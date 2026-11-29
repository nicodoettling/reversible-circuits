# Blind halfway checkpoint v1

Written 2026-11-14 around 20:50 UTC. Inputs remain only task-v1.md and the three allowed audit skill files. No mathematical tool computation, outside project reads, descendants, Git, installs, or network calls.

PROVISIONAL hand derivation: d=2 identifies GL_2(F_2) with S_3 and transvections with reflections r_a(x)=-x+a, a in F_3. For even m, the identity fiber is V={a: sum (-1)^(k-1) a_k=0}. Transport-refresh-untransport at i<j adds k v_ij, where v_ij has entries 1 at the endpoints, -1 at strictly interior positions, zero elsewhere. Each k in F_3 is uniform. Character indexed by lambda is killed by this pair averaging iff lambda.v_ij !=0. Define R_i=sum_{k<i}lambda_k-lambda_i. Then lambda.v_ij=R_i-R_j. Nonconstant characters are precisely nonconstant R modulo the constant vectors. Minimum number of unequal pairs in any nonconstant ternary R vector is m-1. Thus lazy K has exact gap (m-1)/(2 binom(m,2))=1/m, and is irreducible. This includes m=2. Needs fresh arithmetic/model recheck; no finite enumeration performed.

For arbitrary d, gap >=1/(dm), if proved, implies TV from any start after d^2 m^2 steps <=(1/2) exp[-dm+(m/2) log q_d], q_d=(2^d-1)(2^(d-1)-1), hence exponentially small in dm because log q_d <(2d-1)log2. Target theorem in d>=3 unresolved at connectivity and quantitative Poincare inequality.
