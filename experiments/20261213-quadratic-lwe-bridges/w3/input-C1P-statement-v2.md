# C1P v2 • amended challenge, statement only

This version keeps [v1](C1P-statement-v1.md) (SHA-256 f697182c80abb0128c4e48efeebbca07047c2be359bf3d0d5b9dea327ac63d7b) with the following explicit changes. No change to group, lengths, security assumption, comparison law or resource interface.

* Require two additional conditions for Good. The rank ρ must be at most 8ar, and the schedule must differ from (0,1,…,p−1) repeated r times. β and γ use the resulting Bad, the exact complement. Keep R0 and the original lower bound. If the drawn schedule is Bad, both writers use the stated all-zero-coefficient fallback and make no reads. The table still has the prescribed size. No other marker. Require o(ar) reads on **every** tape.
* Fix D large enough for both comparator and real by taking the larger of L and (floor(L/a) times [k plus the number of signed patterns summed over the consecutive subblocks of a coordinates], plus a). Zero-fill unused entries. All tables are private to the first writer except for charged access. Addresses and data are counted separately from the free transcript, which is exactly the schedule and public matrix specified in v1.
* The supplementary supplied-view question uses any uniformly efficiently chosen good schedule (for all sufficiently large k) and the separate independent input experiment of v1, with no extra inputs. Quantify the advantage terms for choice of Q, rank and probing threshold.

Please test all amended finite bounds and all earlier boundary cases. Distinguish the validity of the v1 typical-case claim from the stronger worst-case requirement here.
