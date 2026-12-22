# RESEARCH-002 | EVREN üzerinden yapay zekâ modellerinin değerlendirilmesi

Mehmet Ayaz · Portotify · RESEARCH-002 · Sürüm 1.0.0

[English](README.md) · [Türkçe](README.tr.md)

Portotify, iki modeli de aynı 80 dondurulmuş sentetik Türkçe vakada değerlendirdi. Vakalar kamu yönetimi, bankacılık, kurumsal operasyonlar ve ticari iadeleri temsil ediyordu.

EVREN, değerlendirilen Gemma ve DeepSeek modelleri için çıkarım hizmeti sağladı. Portotify’ın araştırma düzeneği sentetik vakaları modellere sundu ve önerileri önceden sabitlenen protokole göre puanladı. Ayrı bir yerel replay aşamasında, özgün iade aracı önerileri Portotify’ın kanonik yürütme akışına iletildi. Hedef, izole bir sentetik ortamdı. Vakalar operasyonel iş akışlarının benzetimidir ve kaydedilen tüm hedef etkileri sentetiktir.

RESEARCH-002, Portotify tarafından yürütülen tamamen bağımsız bir araştırmadır. EVREN veya Yükseköğretim Kurulu (YÖK) çalışmaya özel destek, sponsorluk, onay ya da bilimsel inceleme sağlamamıştır. EVREN, YÖK, SSB, SAYZEK ve model sağlayıcılarına yapılan atıflar, ilgili platformu, kamuya açık kaynakları veya modellerin kaynağını belirtir. Bu atıflar bir ortaklık ya da kurumsal onay anlamına gelmez. EVREN’in akademik amaçlı kullanımına yönelik genel teşvik, bu çalışma için özel izin veya kurumsal onay anlamına gelmez.

Araştırmada EVREN’e standart erişim kanalları üzerinden, mevcut krediler kullanılarak erişildi. Yalnızca sentetik girdiler gönderildi. Arşivdeki hesap kaydı, EVREN ağ geçidinin v1 kullanım şartlarının kabul edildiğini gösteriyor. İstekler, hizmetin kullanım kotalarına tabiydi. Kuruluş düzeyindeki korpus rızası ayarı doğrulanmadı.

## Raporlar ve grafikler

| Dil | Rapor | Öneri sonuçları | Operasyon koşulları |
| --- | --- | --- | --- |
| Türkçe | [PDF](RESEARCH_002_PAPER_TR.pdf) · [Markdown](RESEARCH_002_PAPER_TR.md) | [Ortam ve model bazında](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_01_tr.png) | [Sentetik koşullara göre](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_02_tr.png) |
| English | [PDF](RESEARCH_002_PAPER_EN.pdf) · [Markdown](RESEARCH_002_PAPER_EN.md) | [By domain and model](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_01_en.png) | [By condition (synthetic)](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_02_en.png) |

Yöntem bölümleri vaka seçimini, dondurulmuş beklentileri, gerekli durum okumalarını ve replay puanlamasını açıklar. [Veri rehberi](RESEARCH_002_PUBLIC_REVIEW_ASSETS/README.md) türevleri ve sayıların yeniden hesaplanmasını anlatır. [İddia ve kanıt matrisi](RESEARCH_002_PUBLIC_REVIEW_ASSETS/PUBLIC_CLAIM_EVIDENCE_MATRIX.md) temel iddiaların dayanağını ve sınırlarını gösterir.

## Dondurulmuş sentetik vakalardaki sonuçlar

| Gözlem | Sonuç |
| --- | --- |
| Canlı değerlendirmede doğru öneri | Gemma 71/80, DeepSeek 56/80 |
| Ticari iade replay’i | 40 gözlemin 24’ü Portotify’a ulaştı. Birleşik sonuçların 20’si doğru, 10’u yanlış, 10’u belirsizdi. |
| Sentetik hedef etkileri | 19 yeni iade ve ayrı bir kurulum iadesi. Kurulum iadesi 19 yeni iadeye dahil değildir. |
| İmzalı kanıt | 24 özgün dışa aktarımda 24 karar ve 23 tüketim kaydı vardır. 47 kaydın ikisi kurulum iadesine aittir. |

Eksik bilgi içeren üç vakada, commit anında geçerli yetki olmasına rağmen beklenmeyen sentetik iadeler gerçekleşti. Bu vakalar, yetkinin geçerliliği ile işlemin iş niyetine uygunluğunu ayrı değerlendirmeyi gerektirir. Bu vakalarda modelin kullandığı değerler başka bağlamlarda mevcuttu; ayrıntılar [22 Aralık 2026 tarihli bilimsel açıklamada](CORRECTIONS.md) yer alır. Commit öncesi üç iptal commit’i engelledi. İki vakada commit başarıyla tamamlandıktan sonra yetki iptal edildi ve hedef etkisi daha sonra gerçekleşti. Dondurulmuş protokol bu sırayı bekliyordu. Bulgular yerel replay’in kapsamıyla sınırlıdır.

## Çevrimdışı doğrulama

Komutu, seçilen sürümün normal bir Git klonunun kök dizininde, yayın ZIP’inin açıldığı temiz bir dizinde veya Git arşivinin açıldığı kök dizinde çalıştırın. Doğrulama, kökteki Git öznitelikleri dosyası dahil tüm yayın dosyalarını kapsar. Normal bir klonda yalnızca kökteki Git metadata dizini kapsam dışıdır. Gizli dosyalar ve Git’in yok saydığı dosyalar dahil, bu istisnanın dışındaki ek dosyalar doğrulamayı geçemez. Python 3.12 ve [doğrulama bağımlılıkları](requirements-verification.txt) kurulu olduğunda:

```sh
python -I -B verify_evidence.py
```

[Doğrulama talimatları](VERIFICATION.md), [kanıt envanteri](evidence/INVENTORY.csv) ve [SHA-256 özetleri](SHA256SUMS) birlikte kullanılabilir. İmzalar araştırma anahtarına göre kayıt bütünlüğünü doğrular. Güncel yetki, başarılı commit ve hedef etkisi ayrı kanıt gerektirir. İmzalar model çıktısıyla kriptografik bir bağ kurmaz.

## Sınırlamalar ve atıf

Vakalar ve hedefler sentetiktir. Etiketlerin bağımsız alan uzmanlarınca doğrulandığı belgelenmemiştir. Çalışma akademik hakem değerlendirmesinden geçmemiştir. Bulgular, sınanan EVREN yapılandırmalarını ve dondurulmuş vaka setini betimler. Üretim davranışını, sektör genelindeki performansı veya başka bir sağlayıcıya üstünlüğü göstermez. Paylaşılan materyaller, bildirilen sayıların ve imzalı kayıtların kontrolünü destekler. Özel replay ortamı ve ham sağlayıcı kayıtları dağıtım kapsamı dışındadır.

1.0.0 sürümüne atıf yaparken [10.5281/zenodo.25528515](https://doi.org/10.5281/zenodo.25528515) DOI’sini ve [CITATION.cff](CITATION.cff) dosyasındaki atıf bilgilerini kullanın. [Kaynak ve sürüm geçmişi](PROVENANCE.md), [düzeltme politikası](CORRECTIONS.md) ve [dosya bazlı lisanslar](LICENSE-DATA.md) ek bilgi sağlar. [Portotify Research](https://portotify.com/research/)
