# Fixed reference gate: analytic excursion estimate

Status: proved at the stated fixed-gate scope, by analytic worker derivation
and coordinator reconstruction. Exact class multiplicities were checked for
every even nonidentity relative permutation in S3 through S8. These checks do
not replace the argument below.

For N>=6, let every reference gate equal a=(0,1). With initial positive even
distance b and compatible common instructions, the mean time to distance at
most b-2 is at most 9N^3/(b+1). Consequently the mean absorption time is at most
(9/2)N^3 H_{b/2}. This is not a theorem for changing prescribed gates.

Stop on a distance drop. Classify q by the positions of 0,1:
G both fixed; F exactly one moved; A the pair itself is a two-cycle;
B both in one cycle of length >=3; E in different nontrivial cycles.
Put t=N^2/(b+1), w=(N-1)/(2N)>=5/12. Support s>=b+1, and t>=6.
Directly from the relative kernel:

1. In G, ordinary instructions preserve G and moved fallbacks enter A at rate
   s/N^2. The mean time to A is at most t.
2. In F, ordinary instructions preserve F. Moved fallbacks enter A or B at
   total rate s/N^2. At most two labels give A and at least half give B. For
   a buffer cycle of length >=3 only its buffer label is bad; for a two-cycle
   its two labels are bad and parity requires at least two other moved labels.
3. In E, ordinary instructions enter F and moved fallbacks enter B. The mean
   time to F union B is less than two.
4. In B, at least one ordinary orientation drops distance, giving probability
   at least w of success at the next step.
5. In A, ordinary reset deletes the buffer pair and multiplies the residual
   by a uniform transposition. It enters F if this transposition uses exactly
   one buffer vertex. Including the ordinary probability,
   P(A,F)=4(N-2)/N^2>=8/(3N). Other outcomes are A,G, or a drop.

For expected time h to A or a drop, the class inequalities are
h_G<=t, h_F<=t+h_B, h_E<=2+t+h_B and
h_B<=1+(1-w)(t+2+h_B). Solving gives h<=4t from every class.
An excursion from A has mean duration at most 1+4t. It succeeds with probability
at least P(A,F)*(1/2)*w>=5/(9N): after entering F, use its next moved fallback
to reach B, then the successful ordinary orientation. The finite-state process
has a uniformly positive successful path from every state by these same
transitions, so these hitting expectations are finite. Renewal gives
E_A T_drop<=(9N/5)(1+4t)<=(15/2)N^3/(b+1). Add the initial 4t to obtain the
claimed 9N^3/(b+1). Summing over decreasing even b yields the absorption bound.
Restarting after twice the uniform mean gives geometric tails.

N=2 is singleton. N=3,4,5 have exact checks but are not needed for this N>=6
asymptotic lemma. The main marked-forest theorem independently covers all N>=3.

The preceding seven-class distance-two computation has a bookkeeping correction:
the 22-separated self-transition is (N-4)/N^2, not 2(N-4)/N^2. The preserved
computation used the correct row; the incorrect transcription was rejected.
