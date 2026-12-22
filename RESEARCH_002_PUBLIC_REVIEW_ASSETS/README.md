# RESEARCH-002: Research derivatives / Araştırma türevleri

These files accompany the bilingual manuscripts for version 1.0.0. Bu dosyalar, 1.0.0 sürümündeki iki dilli makalelerin araştırma türevleridir.

## Included derivatives / Türevler

| File | Contents |
| --- | --- |
| [final_model_observations.csv](final_model_observations.csv) | 160 rows. Synthetic case pseudonym, domain, condition, public model ID, frozen proposal score and model-turn count. |
| [final_canaries.csv](final_canaries.csv) | Eight start/end checks, grouped by model and sequence index. |
| [final_refund_replay.csv](final_refund_replay.csv) | 40 rows. Expected effect class, observed dispatch, permit and reserve/commit result, number and value of new synthetic effects and combined outcome. |
| [figure_counts.csv](figure_counts.csv) | Eight domain/model and four pooled condition totals used directly in the figures. |
| [Public claim–evidence matrix](PUBLIC_CLAIM_EVIDENCE_MATRIX.md) | Separates data-reproducible counts from aggregate findings supported by the private audit. |
| [Public references](PUBLIC_REFERENCES.md) | Primary academic papers, R1, official EVREN/YÖK references and source boundaries. |

`case` is a study-specific synthetic pseudonym with a stable join across the two model rows and the refund derivative. `proposal_score` preserves the three frozen categories: correct, incorrect action, and required state unread. `combined_outcome` is separate and includes indeterminate. Blank reserve or commit values indicate no corresponding operation for that model proposal. `new_synthetic_minor` is in kuruş (100 = 1 TRY), and `setup_effect_excluded` identifies the duplicate scenario whose fixture setup effect is outside new model effects. Dates, raw arguments, private identifiers, account records, and raw signed payloads are outside these CSVs.

### Figures / Grafikler

Grouped domain results [EN](figures/figure_01_en.png) · [TR](figures/figure_01_tr.png), with 20 frozen synthetic cases per model and domain. Pooled condition results [EN](figures/figure_02_en.png) · [TR](figures/figure_02_tr.png), with 40 observations per condition across both models. The condition chart describes the frozen synthetic cases. Her iki grafik dondurulmuş sentetik vakaları betimler. A 0% baseline and exact count labels are used in both.

### Recompute / Yeniden hesaplama

Count each `CORRECT_PROPOSAL` by model and stratum over all rows in that stratum. Join by `case` for the 80 pairs. The paired categories are 51 both correct, 20 Gemma only, 5 DeepSeek only, and 4 neither. The sample difference is (20−5)/80. The exact empirical bootstrap distribution is the sum of 80 draws with replacement, with single-draw probabilities 5/80, 55/80 and 20/80 on −1, 0 and +1. Starting at zero, apply this three-point convolution 80 times. Divide the sum by 80 and read the 2.5th and 97.5th percentiles. This is a deterministic calculation with no Monte Carlo iterations or random seed. For McNemar, use the exact two-sided binomial test on the 25 discordant pairs.

For the local replay, count dispatched rows separately, then count `permit_issued`, reserve 200 and commit 200 on those rows. Sum `new_synthetic_effects` and `new_synthetic_minor`. Keep the fixture effect outside model totals. Count false and indeterminate combined outcomes separately.

### Audit-summary provenance

The derivatives report study counts and outcome fields. [The evidence inventory](../evidence/INVENTORY.csv) separates signed events from the independently recorded synthetic target outcomes. [Verification instructions](../VERIFICATION.md) cover the original exports and public test key included in this bundle. Private provider records and internal mappings remain outside the package.
