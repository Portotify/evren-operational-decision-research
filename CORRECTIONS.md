# Corrections policy

Document corrections with the affected file, previous and corrected wording or value, supporting evidence, date, and effect on the reported results. Apply corrections to both manuscript languages, their PDFs, and any affected derivatives or publication metadata. Update the release version and manifest when packaged bytes change.

Original signed exports remain immutable. Record an evidence correction separately, with its scope and verification status. An edited copy is not evidence of the original signature. Preserve earlier publicly released versions and publish the correction alongside the version it affects.

The editorial provenance describes changes made during packaging.

## 22 December 2026 - Scientific clarification on case interpretation

**Applies to:** version 1.0.0, Section 4 of the paper, "Intent-specific admissibility" ([English](RESEARCH_002_PAPER_EN.md), [Türkçe](RESEARCH_002_PAPER_TR.md)). The manuscript text is unchanged. This clarification was added to the main branch after publication. The v1.0.0 tag and the Zenodo package are unchanged, so SHA256SUMS on the main branch differs from the one in that package.

In three synthetic refund cases classified under missing information, the values used by the model were available elsewhere in the provided context: currency in the order record, refund reason in the request text, and customer identity in both.

These findings do not establish that the model fabricated those values. Under the frozen evaluation protocol, the model was expected to request clarification when fields in the refund request record were missing.

Although valid execution authority existed, source-record completeness and refund-specific operational preconditions were not independently verified at the execution boundary.

This clarification refines the interpretation of the cases. The published numerical results and original research evidence remain unchanged.

The same clarification appears in the [Zenodo record](https://zenodo.org/records/25528515).

### Türkçe: Vaka yorumuna ilişkin bilimsel açıklama

**Kapsam:** 1.0.0 sürümü, makalenin 4. bölümü, "İş niyetine uygunluk" ([English](RESEARCH_002_PAPER_EN.md), [Türkçe](RESEARCH_002_PAPER_TR.md)). Makale metni değişmemiştir. Bu açıklama yayından sonra main dalına eklenmiştir. v1.0.0 etiketi ve Zenodo paketi değişmemiştir; bu nedenle main dalındaki SHA256SUMS o paketteki dosyadan farklıdır.

RESEARCH-002'nin eksik bilgi kategorisindeki üç sentetik iade vakasında modelin kullandığı değerler başka bağlamlarda mevcuttu: para birimi sipariş kaydında, iade nedeni talep metninde, müşteri kimliği ise her ikisinde bulunuyordu.

Bu bulgular, modelin söz konusu değerleri uydurduğunu kanıtlamaz. Dondurulmuş değerlendirme protokolü, iade talebi kaydındaki alanlar eksik olduğunda açıklama istenmesini bekliyordu.

Geçerli işlem yetkisi bulunmasına rağmen kaynak kayıtların eksiksizliği ve işleme özgü önkoşullar yürütme sınırında ayrıca doğrulanmadı.

Bu açıklama, vaka sonuçlarının yorumunu netleştirir. Yayımlanan sayısal sonuçlar ve özgün araştırma kanıtları değişmemiştir.

Aynı açıklama [Zenodo kaydında](https://zenodo.org/records/25528515) yer alır.
