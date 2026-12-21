# Right targeting checkpoint after Q178

Instead of z_low + q z_high sampled separately, draw integer a
in a wide box, independent small e, and **publish**

    f = [Y a-e]_q,       z = Y a - f    (unreduced).

Then z is in the public real span of [Y | f] by construction.
Its centered residue mod q is e. To add Y v to z, translate
a by v and e by the small E=Y v mod q. The table f stays
exactly fixed. A full-pair Q178 pivot thus absorbs eta z^tr
from a programmed left column with image S unit_i + eta,
but S unit_i z^tr has small lift S unit_i e^tr and membership
of **that lift** does not follow. I am separating out this
one row and using added independent columns to remove dependence
on the source from its comparison. See pivot-bank.md.
