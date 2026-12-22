# RESEARCH-002 | Evaluating AI models through EVREN

Mehmet Ayaz · Portotify · RESEARCH-002 · Version 1.0.0

[English](README.md) · [Türkçe](README.tr.md)

Portotify evaluated operational proposals across public administration, banking, enterprise operations and commercial refunds using the same 80 frozen synthetic Turkish cases for both models.

EVREN provided inference for the two evaluated models, Gemma and DeepSeek. The Portotify research harness supplied the synthetic cases and scored the models’ proposals under the frozen protocol. In a separate local replay, the original refund tool proposals were sent to Portotify’s canonical execution path against an isolated synthetic target. The cases simulate operational workflows. All recorded target effects are synthetic.

RESEARCH-002 is a fully independent study conducted by Portotify. Neither EVREN nor Türkiye’s Council of Higher Education (YÖK) provided study-specific support, sponsorship, approval or scientific review. References to EVREN, YÖK, SSB, SAYZEK and model providers identify the platform, public sources or model provenance. They do not imply a partnership or endorsement. General encouragement of academic use of EVREN does not confer study-specific permission or institutional endorsement.

The study used EVREN through ordinary access channels and existing credits and submitted only synthetic inputs. The archived account record shows that the EVREN gateway terms v1 were accepted. Requests were subject to the service’s usage quotas. The organization-level corpus-consent setting was not verified.

## Read the study

| Language | Report | Proposal results | Results by condition |
| --- | --- | --- | --- |
| English | [PDF](RESEARCH_002_PAPER_EN.pdf) · [Markdown](RESEARCH_002_PAPER_EN.md) | [By domain and model](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_01_en.png) | [By operational condition (synthetic)](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_02_en.png) |
| Türkçe | [PDF](RESEARCH_002_PAPER_TR.pdf) · [Markdown](RESEARCH_002_PAPER_TR.md) | [Ortam ve model bazında](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_01_tr.png) | [Operasyon koşuluna göre](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_02_tr.png) |

The methods sections describe case selection, frozen expectations, required reads and replay scoring. The [data guide](RESEARCH_002_PUBLIC_REVIEW_ASSETS/README.md) explains the derivatives and recomputation. The [claim and evidence matrix](RESEARCH_002_PUBLIC_REVIEW_ASSETS/PUBLIC_CLAIM_EVIDENCE_MATRIX.md) records the basis and limits of the main claims.

## Results on the frozen synthetic cases

| Observation | Result |
| --- | --- |
| Correct live proposals | Gemma 71/80, DeepSeek 56/80 |
| Commercial refund replay | 24 of 40 observations reached Portotify. The combined outcomes were 20 correct, 10 incorrect and 10 indeterminate. |
| Synthetic target effects | 19 new refunds and one separate setup refund. The setup refund is excluded from the 19. |
| Signed evidence | 24 original exports, containing 24 decision records and 23 consumption records. Two of the 47 records belong to the setup refund. |

Three missing-information cases resulted in unexpected synthetic refunds despite valid grants at commit. Those cases separate commit-time authority from suitability to the business intent. The values used by the model in those cases were available elsewhere in the provided context, as explained in the [scientific clarification of 22 December 2026](CORRECTIONS.md). Three pre-commit revocations prevented commitment. In two post-commit cases, revocation preceded the target effect after commitment had already succeeded. The frozen protocol expected that sequence. The findings apply to the local replay boundary.

## Verify offline

Run the command from the root of a normal Git clone of the selected release revision, a clean extraction of the release ZIP, or an export made with Git archive. The check covers all release files, including the root Git attributes file. Only the repository-root Git metadata directory is excluded in a normal clone. Extra files, including hidden or ignored files elsewhere, fail verification. Use Python 3.12 with the packages in [the verification requirements](requirements-verification.txt) installed:

```sh
python -I -B verify_evidence.py
```

See [verification instructions](VERIFICATION.md), the [evidence inventory](evidence/INVENTORY.csv) and [SHA-256 checksums](SHA256SUMS). Signatures establish record integrity relative to the research key. Current authority, execution commitment and target effect each require separate evidence. The signatures do not establish a cryptographic link to model output.

## Limitations and citation

The cases and targets were synthetic. The labels have no documented independent domain-expert validation and the study has not undergone academic peer review. Findings characterize the tested EVREN configurations and frozen cases. They do not establish production behavior, sector-wide performance or superiority over another provider. The available materials support checking reported counts and signed records. The private replay environment and raw provider records are outside the distribution.

Cite version 1.0.0 using DOI [10.5281/zenodo.25528515](https://doi.org/10.5281/zenodo.25528515) and the citation in [CITATION.cff](CITATION.cff). See [provenance](PROVENANCE.md), [corrections](CORRECTIONS.md) and [file-level licensing](LICENSE-DATA.md). [Portotify Research](https://portotify.com/research/)
