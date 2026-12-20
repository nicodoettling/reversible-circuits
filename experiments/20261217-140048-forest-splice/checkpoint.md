# The forest and its moves

Every nonroot branch owns a positive even packet of slots. Each slot
points to a wire below the branch. A branch has one color bit.
The packet is a set of tagged holds until the parent is connected.
The Section 36 marked connection converts the smaller components plus
holds to a connected circuit using one additional wire.

Give the forest two independent orders in which parents precede
descendants. Their count is (N!)² times the product of reciprocal
squared subtree sizes. Summing with free root choice gives exactly
(N!)² times the target mass. Equivalently, on each connected set
choose a root uniformly and choose the colored child assembly
uniformly. The forest measure now has a purely combinatorial reading.

Use shared orders of wire names and time slots. Cutting these lists
differently reuses the actual labels and slots. A top change connects
or releases many isolated pairs at once. Below the top, the first
wire selects a component proportionally to its size. Its other wires
and slots are the next entries of the same shuffled lists. A local
instruction says how many labels, slots and tagged holds it takes.
Independent instructions depend only on the remaining sizes, mode
and structural address. Read them at most once in a parse. No rank
of the word or of a full subtree is stored or updated.

For a weighted local menu of S alternatives use rows of at most
K short cards, K a power of two at least 16S. Make a common base
number of copies of each label at every height. Put one more copy
where the corresponding remainder has that bit. A row j card has
mass proportional to 2^j. Use a reflected biased walk on these
heights with a fresh uniform column and a hold on blanks. The same
columns in each row are occupied by the common cards, giving a
monotone coupling and constant escape for every smaller set of
labels. This is only a way of implementing weighted local choices.
