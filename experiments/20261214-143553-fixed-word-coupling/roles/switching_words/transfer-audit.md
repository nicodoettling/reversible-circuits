# Final one-square transfer audit

Verdict: promote, conditional only on the newly proved uniform synchronization
lemma and the previously checked interpolation/splice comparison. No additional
missing lemma found. The reviewer directly inspected RS.5 in the inherited
source; initial exploratory child analyses had been tool-less.

The extraction yields (c,cbc), c=bab; equality is equivalent to a=b. Fixed
positional braids preserve uniform bridge measure at every padded stage.
The per-input collision probability is at least 1/(2d), and half failures total
at most 1/8, giving joint acceptance at least 7/(16d). No independence between
half-success events is needed. Keep the existing even half-length h, with
h and m-2-h both at least the synchronization budget.

On success the identity core closes at the even reference root; synchronization
makes that root unique. RS.5 needs only the unconditioned uniform prepared word,
uniform independent even root, likelihood d^(m-2), and unique even fixed root.
It does not need refreshed labels or many square slots. The conservative
acceptance delta=3/(16d) therefore keeps instruction density at most 16/3.
Condition the whole experiment once per original input, not extraction first.
Preparation stays O(m); the O(m^2) splice schedule, O(d^3) stage-density bound
and previous gap/conductance exponents carry over.

Coordinator independently checked this interface and exhaustively verified
positional preparation on the specified small identity fibers. No human/formal
certification is implied.
