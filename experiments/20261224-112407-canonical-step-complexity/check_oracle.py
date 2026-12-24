"""Small counting identities for the independent-table proof."""
import itertools as it
import json
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial


def emit(**row):
    print(json.dumps(row,sort_keys=True))


def fixed_map():
    for N in [2,3,4,7]:
        # Number of balanced completions after j different names.
        for j in range(N+1):
            count=comb(N*N-j,N-j)*factorial(N*N-j)//(
                factorial(N)**(N-j)*factorial(N-1)**j)
            same=F(j*(N-1),N*N-j)
            if j<N:
                more=comb(N*N-j-1,N-j-1)*factorial(N*N-j-1)//(
                    factorial(N)**(N-j-1)*factorial(N-1)**(j+1))
                assert (1-same)/(N*N-j)==F(more,count)
            else:
                assert same==1
            if j:
                repeated=comb(N*N-j,N-j)*factorial(N*N-j-1)//(
                    factorial(N)**(N-j)*factorial(N-1)**(j-1)*factorial(N-2))
                assert same/j==F(repeated,count)
        emit(case="balanced completion",groups=N,checks=N+1)


def laws():
    for m in [2,3,4]:
        n=m+2
        perms=list(it.permutations(range(n),m))
        for label in range(n):
            conditional=Counter()
            replaced=Counter()
            for f in perms:
                if label in f:
                    conditional[f]+=1
                else:
                    for j in range(m):
                        replaced[f[:j]+(label,)+f[j+1:]]+=1
            assert set(conditional)==set(replaced)
            assert all(replaced[f]==n-m for f in conditional)
        emit(case="injection restrictions",domain=m,alphabet=n,maps=len(perms))
    for n in [2,3,4]:
        # The public proof on a yes index is simulated exactly.
        for f in it.permutations(range(n)):
            real=Counter((y,f.index(y)) for y in range(n))
            simulated=Counter((f[x],x) for x in range(n))
            assert real==simulated
        emit(case="public transcripts",alphabet=n,choices=factorial(n))


def constants():
    for n in [200,501,2048,8191]:
        N=2**n
        S=2**(n//20)
        d=F(1,2**((n+19)//20))
        m=2**(n//2)
        a=m*(S+1)
        assert 4*F(S*S,N)+F(a,N)<=d/4
        assert F(a,N)+F(a,N*N)+F(N,N*N-a)+F(S,N-a)<d/4
        assert m*d*d>S**2*S.bit_length()
        emit(case="asymptotic margins",n=n,log_size=S.bit_length()-1)


if __name__=="__main__":
    fixed_map()
    laws()
    constants()
