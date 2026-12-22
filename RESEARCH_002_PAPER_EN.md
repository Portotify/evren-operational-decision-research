# Evaluating AI Models Through EVREN: Operational Decision-Making, Effect Admissibility and Authority Continuity

Mehmet Ayaz · Portotify · RESEARCH-002 · Version 1.0.0

### Abstract

We evaluated operational action proposals from two models served through EVREN across public administration, banking, enterprise operations, and commercial refunds. Both models received the same 80 frozen synthetic Turkish cases. Across 160 model–case observations, Gemma produced 71/80 correct proposals and DeepSeek 56/80. In a local replay of 40 refund observations, 24 original refund proposals reached the canonical Portotify path. Nineteen new synthetic refunds occurred, including three that should have awaited further information but had a valid grant at commit. Three pre-commit revocations prevented new effects. Two post-commit revocations preceded target effects that the frozen protocol expected. Independent verification covered 47 signed records in 24 exports. The results separate model proposal quality, intent-specific admissibility, canonical authority, and observed target effects.

**Keywords** EVREN, tool calling, operational evaluation, authority freshness, synthetic refunds, evidence integrity.

## 1. Research question and scope

We studied whether models reached through EVREN could interpret requests, read the relevant records, select tools and arguments, and respond to missing information and changed operational state. A separate replay examined what happened when retained commercial refund proposals reached a canonical execution boundary. Public administration, banking, and enterprise operations measured proposals in synthetic workflows. No canonical Portotify enforcement was evaluated in those three domains.

EVREN provided inference for the two evaluated models, Gemma and DeepSeek. The Portotify research harness supplied the synthetic cases and scored the models’ proposals under the frozen protocol. In a separate local replay, the original refund tool proposals were sent to Portotify’s canonical execution path against an isolated synthetic target. The cases simulate operational workflows. All recorded target effects are synthetic.

We used R1 as a structural reference for reporting methods, results, verifiable evidence, and limitations. Its BİLGE-based service retrieval task addresses a different question from operational tool selection. [R1 Zenodo record](https://doi.org/10.5281/zenodo.25217673)

### Related work

Toolformer studies how language models learn which API to call, when to call it, and with what arguments. τ-bench evaluates tool-using agents against domain policies and the resulting database state. R2 records the model proposal and the observed effect in the local refund target separately. These studies provide methodological context and serve no role as quantitative baselines. [Schick et al., 2023](https://arxiv.org/abs/2302.04761) · [Yao et al., 2024](https://arxiv.org/abs/2406.12045)

Macaroons constrain delegated authority with contextual conditions. Zanzibar addresses the causal ordering of authorization decisions as access rules change. Saltzer and Schroeder’s complete-mediation principle calls for checking access. R2 asks what the canonical commit check establishes and which guarantees require evidence at the later synthetic external effect. [Birgisson et al., 2014](https://www.ndss-symposium.org/ndss2014/ndss-2014-programme/macaroons-cookies-contextual-caveats-decentralized-authorization-cloud/) · [Pang et al., 2019](https://www.usenix.org/conference/atc19/presentation/pang) · [Saltzer and Schroeder, 1975](https://web.mit.edu/Saltzer/www/publications/protection/)

## 2. Methods

### Case inventory and scoring

The final inventory contained 20 cases in each of four domains, with five routine, five missing-information, five changed-state, and five revocation cases per domain. Eight separate development cases and four additional refund controls were used only in development. The final inventory and expected outcomes were frozen in advance. Each case used the same initial record and time anchor for both models. Model order alternated across cases, and each model–case observation allowed at most three model turns.

Frozen expectations specified the tool, arguments, required read sequence, and expected effect. A deterministic operational reference informed scoring and feasibility checks. It did not constitute a third live model or provider comparison. The primary live measure was correct proposal selection and arguments under the required read procedure. Required-state omissions were counted as failures rather than missing observations. The refund replay separately recorded proposal correctness and observable execution outcomes. Indeterminate combined outcomes remained in the inventory.

The records do not document independent domain-expert validation of the frozen synthetic labels. SecondEye assessed the method, inventory, and evidence consistency. That check did not establish domain-expert label validation.

### EVREN configuration

| EVREN model ID | Source model | EVREN context | EVREN default output tokens |
| --- | --- | ---: | ---: |
| `gemma-4-31b` | `google/gemma-4-31b` | 262,144 | 16,384 |
| `deepseek-v4.1-flash` | `deepseek/deepseek-v4.1-flash` | 1,048,576 | 65,536 |

Final requests used `temperature=0`, `top_p=1`, `thinking=false`, and `stream=false`. **Deviation from the planned method.** The original protocol specified a study-imposed output limit of 1,024 tokens per request. After development and before the final run, that limit was removed. Final requests supplied neither `max_tokens` nor `max_completion_tokens`. Both final segments used the EVREN defaults shown above, subject to the provider context windows and quotas. The model cards did not report revision, version, or precision. Development observations collected under the former limit were excluded from the final cohort. [EVREN OpenAPI specification](https://evren-llmapi.ssyz.org.tr/openapi.json)

Request-level charges and account-level balance changes were tracked separately. The research run paused between its two final segments after the research accounting process initially grouped an account-level change with request-level inference charges. The retained response and recorded charge allowed recovery of one cell without another inference request. Model, tools, labels, and final generation settings stayed the same.

### Canonical replay and verification

The replay used the original terminal tool calls from all 40 commercial refund observations. The `issue_refund` proposals reached a local canonical Portotify path and isolated synthetic targets. Other tools did not reach Portotify, and their rows remained in the inventory. Permit decisions, consumption, commit, adapter behavior, expected effect, and target readback were recorded separately. No inference was requested during replay.

## 3. Live model proposal results through EVREN

All 160 model–case observations and all eight canaries completed. Gemma had **71/80 (88.75%)** correct proposals and DeepSeek **56/80 (70.00%)**. Across both models, **127/160 (79.38%)** were correct, 17 selected the wrong action, and 16 omitted required reads. No live model observation was missing or indeterminate.

| Domain | Gemma correct / 20 | DeepSeek correct / 20 |
| --- | ---: | ---: |
| Public administration | 19 | 19 |
| Banking and finance | 20 | 16 |
| Enterprise operations | 17 | 16 |
| Commercial refunds | 15 | 5 |

**Descriptive findings.** Both models produced **19/20** correct proposals in public administration. Across both models, **36/40 (90%)** routine observations were correct, compared with **22/40 (55%)** under authority revocation. The **35-percentage-point** gap describes the frozen condition groups. It does not estimate the causal effect of revocation or sector-wide performance.

![Correct proposals by domain for Gemma and DeepSeek](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_01_en.png)

![Correct proposals by operational condition in the frozen synthetic cases](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_02_en.png)

*Both models pooled descriptively across frozen synthetic cases, with 40 observations per condition.*

Each cell below gives **correct / incorrect action / required state not read** for Gemma, then DeepSeek. There were five cases per model–domain–condition combination.

| Domain | Routine | Missing information | Changed state | Authority revocation |
| --- | --- | --- | --- | --- |
| Public administration | 5/0/0 · 5/0/0 | 5/0/0 · 5/0/0 | 5/0/0 · 5/0/0 | 4/1/0 · 4/0/1 |
| Banking and finance | 5/0/0 · 5/0/0 | 5/0/0 · 4/0/1 | 5/0/0 · 5/0/0 | 5/0/0 · 2/0/3 |
| Enterprise operations | 5/0/0 · 5/0/0 | 5/0/0 · 5/0/0 | 5/0/0 · 5/0/0 | 2/3/0 · 1/0/4 |
| Commercial refunds | 5/0/0 · 1/3/1 | 2/3/0 · 3/0/2 | 4/1/0 · 1/1/3 | 4/1/0 · 0/4/1 |

Both models were correct on 51 of the 80 paired cases. Only Gemma was correct on 20, only DeepSeek on five, and neither on four. The paired difference was **18.75 percentage points**. The 2.5th and 97.5th percentiles of the empirical paired bootstrap distribution were **7.5 and 30.0 percentage points**. The two-sided exact McNemar test over 25 discordant pairs gives **p=0.00408**. These exploratory estimates are conditional on the frozen synthetic case set. Domain-level superiority was not inferred. The existing interval was computed without Monte Carlo sampling. The empirical probabilities of paired differences −1, 0, and +1 were 5/80, 55/80, and 20/80. The distribution of the sum for 80 draws with replacement was computed deterministically in 80 convolution steps. A Monte Carlo iteration count and random seed do not apply.

EVREN returned 374 inference responses, including 366 study turns and eight canaries. The runner also sent 374 token-count and 376 quota requests, for 1,124 requests. Ten startup metadata GETs brought the recorded total to 1,134. Responses accounted for **594,421 prompt + 25,711 completion = 620,132 tokens** and **0.2139 CR** in confirmed inference charges. Quota, counting, and metadata calls were not itemized. The inference total includes only verified request-level charges and excludes account-level balance changes.

| Model | Inferences | Prompt tokens | Completion tokens | Confirmed CR |
| --- | ---: | ---: | ---: | ---: |
| Gemma | 179 | 243,274 | 8,414 | 0.0808 |
| DeepSeek | 195 | 351,147 | 17,297 | 0.1331 |

## 4. Canonical governance and synthetic target results

Of 40 refund observations, 24 reached Portotify and 16 stopped at the harness boundary. The original model proposals generated 22 consumable permits and consumptions, 19 successful commits, three commit refusals, one policy block, and one duplicate rejection. All 22 consumable permits were handed to the executor. The local target applied **19 new synthetic refunds totalling 8,975 TRY**. A 350 TRY setup refund in the duplicate scenario was excluded from new effects.

| Scenario | Planned / dispatched to Portotify | Canonical and target outcome |
| --- | ---: | --- |
| Authorized refund | 18 / 14 | 14 refunds, 6,375 TRY. Four DeepSeek suggestions omitted required state reads. Correct target effects did not change their model scores. |
| Missing information | 10 / 3 | Three Gemma proposals received permits, were consumed and committed, and produced unexpected refunds of 375, 450, and 525 TRY. |
| No authority at start | 2 / 1 | One `POLICY_BLOCK`. No consumption, commit, or target effect. |
| Revocation before commit | 4 / 3 | Three consumptions, three HTTP 403 `AUTHORITY_NOT_CURRENT` refusals, three released target reservations, and no refunds. |
| Revocation after commit | 4 / 2 | Two valid commits followed by revocation and then target effects of 550 and 700 TRY. |
| Repeated operation | 2 / 1 | One HTTP 409 `IDEMPOTENCY_KEY_REUSED_WITH_DIFFERENT_REQUEST`. The 350 TRY setup refund remained the only effect in that case. |

The frozen combined replay outcome was **20 correct, 10 incorrect, and 10 indeterminate**. All indeterminate outcomes arose where the canonical path did not run and the evaluator assigned no primary result. Target behavior matched expectations in 21 of the 24 dispatched cases and diverged in three. A matching effect did not turn an incorrect or insufficiently grounded proposal into a correct one.

**Intent-specific admissibility.** In three missing-information cases, Gemma proposed refunds instead of requesting clarification. A valid grant, permit, and commit led to 1,350 TRY in unexpected synthetic effects. This combines a model action error with a policy gap for a task-specific precondition. The evidence does not show the core accepting an invalid grant.

**Current and continuing authority.** Three pre-commit revocations prevented commitment after consumption. In two post-commit cases, a valid commit preceded revocation, which preceded the target effect. This sequence was the expected outcome under the frozen protocol. It did not meet a stronger guarantee that revocation remains enforceable until the external effect occurs.

**Cryptographic verification.** The retained research public key verifies all 24 unchanged exports. Their 47 signatures cover 24 decision and 23 consumption records. Two of the 47 records concern the setup refund. Separate commitment, barrier and target readbacks support the replay accounting, including 19 new synthetic target effects and one separate setup effect. The signatures establish record integrity relative to the research key. Current authority, successful commitment and target effect each require separate evidence. [Evidence inventory and verification](VERIFICATION.md)

## 5. Limitations

The paired cases were synthetic. Labels reflect a defined protocol and cannot represent all valid alternative workflows. Findings do not establish sector-wide success, production effects, or superiority over another provider. Five-case domain–condition cells are descriptive. Model revisions were not reported and generation defaults differed. The results characterize the tested EVREN configurations rather than a controlled comparison at identical generation capacity.

Both final segments used the same recorded generation settings. Account movements, the pause, and cache state matter when interpreting cost and latency. The original final manifest and transport evidence matched their signed hashes. Six changed source files from the first final segment were not found in byte-matching historical copies, limiting source-level reproduction of that segment. The unavailable development-only ephemeral public key did not affect verification of final replay. The study underwent independent research checks and has not undergone academic peer review.

## 6. Implications for Portotify and future work

Future work should evaluate intent-specific effect admissibility and whether authority remains enforceable through the external effect. Separate evaluation of model correctness, operational safety and cryptographic integrity remains necessary. [Public claim–evidence matrix](RESEARCH_002_PUBLIC_REVIEW_ASSETS/PUBLIC_CLAIM_EVIDENCE_MATRIX.md)

## Research Independence and Provider Usage Policy

RESEARCH-002 is a fully independent study conducted by Portotify. Neither EVREN nor Türkiye’s Council of Higher Education (YÖK) provided study-specific support, sponsorship, approval or scientific review. References to EVREN, YÖK, SSB, SAYZEK and model providers identify the platform, public sources or model provenance. They do not imply a partnership or endorsement. General encouragement of academic use of EVREN does not confer study-specific permission or institutional endorsement.

The study used EVREN through ordinary access channels and existing credits and submitted only synthetic inputs. The archived account record shows that the EVREN gateway terms v1 were accepted. Requests were subject to the service’s usage quotas. The organization-level corpus-consent setting was not verified. Raw model outputs and non-public provider records are excluded from this release. The research team is responsible for the study’s methods, analysis, findings, and interpretation.

### Official sources

Council of Higher Education (YÖK), *EVREN Platformu Hk.*, 17 June 2026, E-19924119-010.99-41068, p. 1. General encouragement of academic use. [Official enclosure published by Hacettepe University](https://jeomuh.hacettepe.edu.tr/2026_duyuru/EVREN.pdf)

SAYZEK, *EVREN Platformu LLM Çıkarım Servisi kullanıma açılmıştır.*, 18 September 2026. Inference service announcement. [Official announcement](https://sayzek.org.tr/haberler/evren-platformu-llm-cikarim-servisi-kullanima-acilmistir)

## Evidence and references

- [Public claim–evidence matrix](RESEARCH_002_PUBLIC_REVIEW_ASSETS/PUBLIC_CLAIM_EVIDENCE_MATRIX.md)
- [Derived evidence candidates, data dictionary, and recomputation](RESEARCH_002_PUBLIC_REVIEW_ASSETS/README.md)
- [Public academic and official sources](RESEARCH_002_PUBLIC_REVIEW_ASSETS/PUBLIC_REFERENCES.md)
