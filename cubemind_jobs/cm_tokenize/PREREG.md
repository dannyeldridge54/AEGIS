# PREREG cm_tokenize (29 Nov 2026, Danny 10:33: "have CubeMind take the hashed data sets and tokenize")
Locked before queueing. Pure Python. Inputs: data/ (cy_index_v1, field_registry_v2, field_timeline_v1, mersenne_index_v2, engine_runs_catalog from the cloud) and, if present,
../cm_field_map/index_rho.jsonl, index_i.jsonl (the 2.1 M string records CubeMind built) and ../cm_mersenne_range/progress.json.
Tokenizer (deterministic, field-aware): every record keeps its hash as its ID and becomes a list of tokens of the form KIND:VALUE —
 strings: KNOT, ORIENT (+/-), NORMBIN (floor log2 of the norm), PRIM, PRIME, MERS, MERSPRIME;
 shapes: D (degree), CHI, Z (each singular-point order), CURVES, P2, PRIMEDEN (each prime denominator), MERSDEN, HODGE (h11, h21 if known), TILT (UFE tilt verdict);
 particles: KIND (observed/postulated/negative-space), FIELD (each connected field), MASSBIN (floor log10 GeV), EVENT, TBIN (floor log10 T);
 Mersenne primes: P, DIGBIN, STRINGOK; engine runs: CAT (category), VERDICT.
Outputs: vocab.json (token -> id, count), tokens.jsonl (hash, source, token ids), stats.json.
Pass rules: (1) every input record is tokenized (records_out == records_in); (2) round trip: decoding the tokens of every record reproduces its categorical fields exactly (mismatches == 0);
(3) hashes are unique within each source (dup_hashes == 0).
