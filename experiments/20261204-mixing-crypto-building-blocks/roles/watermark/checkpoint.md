# Watermark role checkpoint

Status: literature dependencies checked; preparing narrow games and conclusions.

Our history-search assumption supplies an ordinary, noninjective OWF and hence
puncturable PRFs. It does not by itself supply the injective OWF used in the
classical iO watermarking theorem. Cohen et al., *Watermarking Cryptographic
Capabilities*, Theorems 5.4 and 6.1 use iO plus injective OWFs; the main
message-embedding theorem has lunch-time marking queries and approximation
threshold `1/2+1/poly`. A compact exact-permutation mixing assumption must
cover all compiled hybrid circuits, with equality on every workspace state,
before replacing that paper's iO.

Positive correction to the earlier discussion: Goyal et al., CRYPTO 2019,
*Watermarking Public-Key Cryptographic Primitives*, Corollary 3.12 constructs
watermarkable signing capabilities from OWFs alone. Thus our assumption
already has a precise watermarking consequence, in a signing-capability model.
Checking the exact game and preparing references.

Semantic planting survives exact local rewrites; identity gadgets cannot retain
a syntax-only mark after common-fiber mixing. Rare-trigger preservation alone
does not establish security against arbitrary approximate reimplementations.
