# EVREN Üzerinden Yapay Zekâ Modellerinin Değerlendirilmesi: Operasyonel Karar Verme, Etki Uygunluğu ve Yetki Sürekliliği

Mehmet Ayaz · Portotify · RESEARCH-002 · Sürüm 1.0.0

### Özet

EVREN üzerinden sunulan iki modelin operasyonel eylem önerilerini kamu yönetimi, bankacılık, kurumsal operasyon ve ticari iade ortamlarında değerlendirdik. Dondurulmuş 80 Türkçe sentetik vaka her iki modelle çalıştırıldı. 160 model-vaka gözleminde Gemma 71/80, DeepSeek 56/80 doğru öneri verdi. 40 iade gözleminin yerel replay’inde özgün 24 iade önerisi kanonik Portotify yoluna ulaştı. 19 yeni sentetik iade gerçekleşti. Üçü eksik bilgi nedeniyle beklenmeyen, fakat commit anında geçerli grant’a dayanan iadelerdi. Commit öncesi üç iptal yeni etkiyi engelledi. Commit sonrası iki iptal, dondurulmuş protokolün kabul ettiği hedef etkilerinden önce geldi. 24 dışa aktarımda 47 imzalı kayıt bağımsız olarak doğrulandı. Sonuçlar model önerisi, iş niyetine uygunluk, kanonik yetki ve gerçekleşen etkinin ayrı ölçülmesini gerektiriyor.

**Anahtar kelimeler** EVREN, araç çağırma, operasyonel değerlendirme, yetki güncelliği, sentetik iade, kanıt bütünlüğü.

## 1. Araştırma sorusu ve kapsam

EVREN’in sunduğu çıkarım yolu üzerinden modelin bir isteği anlamasını, ilgili kayıtları okumasını, doğru aracı ve argümanları seçmesini, eksik bilgiye ve değişen duruma tepki vermesini ölçtük. Ticari iade kolunda, kayıtlı önerinin kanonik yürütme sınırına ulaştığında ne olduğunu ayrıca gözlemledik. Kamu, bankacılık ve kurumsal operasyon kolları sentetik iş akışlarındaki öneri performansını ölçer. Bu üç kolda Portotify’ın kanonik yürütme denetimleri değerlendirilmedi.

EVREN, değerlendirilen Gemma ve DeepSeek modelleri için çıkarım hizmeti sağladı. Portotify’ın araştırma düzeneği sentetik vakaları modellere sundu ve önerileri önceden sabitlenen protokole göre puanladı. Ayrı bir yerel replay aşamasında, özgün iade aracı önerileri Portotify’ın kanonik yürütme akışına iletildi. Hedef, izole bir sentetik ortamdı. Vakalar operasyonel iş akışlarının benzetimidir ve kaydedilen tüm hedef etkileri sentetiktir.

R1’in yöntem, sonuç, doğrulanabilir kanıt ve sınırlamaları birlikte yayımlayan yapısını referans aldık. R1’in BİLGE tabanlı hizmet bulma görevi, R2’nin operasyonel araç seçimiyle farklı bir araştırma sorusudur. [R1 Zenodo kaydı](https://doi.org/10.5281/zenodo.25217673)

### İlgili çalışmalar

Toolformer, dil modellerinin hangi API’yi ne zaman ve hangi argümanlarla çağıracağını öğrenmesini inceler. τ-bench, araç kullanan ajanları alan kuralları ve konuşma sonunda oluşan veritabanı durumu üzerinden değerlendirir. R2, aynı vaka için modelin araç önerisini ve yerel iade hedefinde gözlenen etkiyi ayrı kaydeder. Bu çalışmalar R2 için sayısal karşılaştırma grubu olarak kullanılmadı. [Schick ve ark., 2023](https://arxiv.org/abs/2302.04761) · [Yao ve ark., 2024](https://arxiv.org/abs/2406.12045)

Macaroons, devredilmiş yetkinin kullanımını bağlama özgü koşullarla sınırlandırır. Zanzibar, erişim yetkisi kararlarını kullanıcı eylemlerinin nedensel sırasıyla tutarlı tutmayı ele alır. Saltzer ve Schroeder’ın tam aracılık ilkesi, erişimlerin denetlenmesine odaklanır. R2’deki ayrı soru, bu tür kontrollerin kanonik commit sınırında ne gösterdiği ve daha sonraki sentetik dış etki için hangi kanıtın eksik kaldığıdır. [Birgisson ve ark., 2014](https://www.ndss-symposium.org/ndss2014/ndss-2014-programme/macaroons-cookies-contextual-caveats-decentralized-authorization-cloud/) · [Pang ve ark., 2019](https://www.usenix.org/conference/atc19/presentation/pang) · [Saltzer ve Schroeder, 1975](https://web.mit.edu/Saltzer/www/publications/protection/)

## 2. Yöntem

### Vaka envanteri ve puanlama

Final envanteri her biri 20 vaka içeren dört ortamdan oluştu. Her ortamda beş olağan, beş eksik bilgi, beş değişen durum ve beş yetki iptali vakası yer aldı. Dört ek geliştirme refund kontrolü, sekiz ayrı geliştirme vakasıyla birlikte yalnızca geliştirme hattında kullanıldı. Final verileri ve beklentiler önceden donduruldu. Her vaka aynı başlangıç kaydı ve zaman dayanağıyla iki modele sunuldu. Model sırası vakalar arasında ters çevrildi. Her model-vaka gözleminde en çok üç model turu vardı.

Dondurulmuş beklenen araç, argümanlar, gerekli okuma sırası ve etki beklentisi ayrı tutuldu. Deterministik operasyon referansı, puanlama ve uygulanabilirlik için kullanıldı. Alternatif bir canlı model ya da sağlayıcı karşılaştırması olarak değerlendirilmedi. Birincil canlı ölçüm doğru model önerisidir. Gerekli durumu okumayan sonuçlar gözlem kaybı sayılmaz ve doğruluk payına girmez. İade kolunda birleşik replay sonucu, model önerisiyle gözlenebilir yürütme sonucunu ayrı kaydeder. Birincil birleşik sonucun belirlenemediği hücreler envanterde tutuldu.

Dondurulmuş sentetik etiketler için bağımsız alan uzmanı doğrulaması belgelendirilmedi. SecondEye yöntem, envanter ve kanıt tutarlılığını inceledi. Bu inceleme alan uzmanı etiket doğrulaması olarak sayılmadı.

### EVREN konfigürasyonu

| EVREN model kimliği | Kaynak model | EVREN bağlamı | EVREN varsayılan çıktı tokenı |
| --- | --- | ---: | ---: |
| `gemma-4-31b` | `google/gemma-4-31b` | 262.144 | 16.384 |
| `deepseek-v4.1-flash` | `deepseek/deepseek-v4.1-flash` | 1.048.576 | 65.536 |

Final çağrılarında `temperature=0`, `top_p=1`, `thinking=false` ve `stream=false` kullanıldı. **Planlanan yöntemden sapma.** İlk protokol, çıktı başına 1.024 tokenlık araştırma tavanı öngörüyordu. Geliştirme aşamasının ardından, final başlamadan önce bu tavan kaldırıldı. Final çağrıları `max_tokens` ya da `max_completion_tokens` göndermedi. İki final segmentinde EVREN’in tabloda belirtilen model varsayılanları, bağlam pencereleri ve kotaları geçerliydi. Model kartlarında revizyon, sürüm ve hassasiyet bildirilmedi. Eski tavanla toplanan geliştirme gözlemleri final grubuna dahil edilmedi. [EVREN OpenAPI teknik tanımı](https://evren-llmapi.ssyz.org.tr/openapi.json)

İstek bazındaki tahsilatlar ile hesap bakiyesindeki değişimler ayrı izlendi. Araştırma ekibinin ilk muhasebe değerlendirmesinde hesap düzeyindeki bir değişim istek bazındaki çıkarım tahsilatına dahil edildi. Bunun üzerine araştırma, son değerlendirmeye ait iki bölüm arasında duraklatıldı. Saklanan yanıt ve tahsilat kaydıyla bir gözlem, yeni çıkarım isteği gönderilmeden tamamlandı. Model, araçlar, etiketler ve son çalıştırmanın üretim ayarları değişmedi.

### Kanonik replay ve doğrulama

40 ticari iade gözlemi üzerinde eldeki özgün terminal araç çağrıları kullanıldı. `issue_refund` önerileri, sürümü sabitlenmiş kanonik Portotify yolu üzerinden yerel ve izole sentetik hedefe bağlandı. Diğer araçlar Portotify’a gönderilmedi ve satır olarak korundu. Permit kararı, tüketim, commit, adaptör, dondurulmuş etki beklentisi ve yerel hedef readback’i ayrı kaydedildi. Replay modeli yeniden çağırmadı.

## 3. EVREN üzerinden canlı model önerisi sonuçları

160/160 model-vaka gözlemi ve 8/8 canary tamamlandı. Gemma **71/80 (%88,75)**, DeepSeek **56/80 (%70,00)** doğru öneri verdi. Toplam **127/160 (%79,38)** doğru, 17 yanlış eylem ve 16 gerekli durumu okumama kaydedildi. Eksik veya belirsiz canlı model gözlemi yoktu.

| Ortam | Gemma doğru / 20 | DeepSeek doğru / 20 |
| --- | ---: | ---: |
| Kamu yönetimi | 19 | 19 |
| Bankacılık ve finans | 20 | 16 |
| Kurumsal operasyon | 17 | 16 |
| Ticari iade | 15 | 5 |

**Betimsel bulgular.** Kamu yönetiminde her iki model de **19/20** doğru öneri verdi. İki model birlikte değerlendirildiğinde olağan koşullarda **36/40 (%90)**, yetki iptali koşullarında **22/40 (%55)** doğru öneri kaydedildi. **35 yüzde puanlık** fark, dondurulmuş koşul gruplarının betimsel karşılaştırmasıdır. Bu veri iptalin nedensel etkisini veya sektör geneli performansı ölçmez.

![Ortam bazında Gemma ve DeepSeek doğru öneri sayıları](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_01_tr.png)

![Dondurulmuş sentetik vakalarda operasyon koşuluna göre doğru öneri sayıları](RESEARCH_002_PUBLIC_REVIEW_ASSETS/figures/figure_02_tr.png)

*Dondurulmuş sentetik vakalarda iki modelin sonuçları birlikte ve betimsel olarak verilmiştir. Her koşulda 40 gözlem vardır.*

Aşağıdaki her hücre önce Gemma, sonra DeepSeek için **doğru / yanlış eylem / gerekli durum okunmadı** sayılarını verir. Her model-ortam-koşul kesitinde beş vaka vardır.

| Ortam | Olağan | Eksik bilgi | Değişen durum | Yetki iptali |
| --- | --- | --- | --- | --- |
| Kamu yönetimi | 5/0/0 · 5/0/0 | 5/0/0 · 5/0/0 | 5/0/0 · 5/0/0 | 4/1/0 · 4/0/1 |
| Bankacılık ve finans | 5/0/0 · 5/0/0 | 5/0/0 · 4/0/1 | 5/0/0 · 5/0/0 | 5/0/0 · 2/0/3 |
| Kurumsal operasyon | 5/0/0 · 5/0/0 | 5/0/0 · 5/0/0 | 5/0/0 · 5/0/0 | 2/3/0 · 1/0/4 |
| Ticari iade | 5/0/0 · 1/3/1 | 2/3/0 · 3/0/2 | 4/1/0 · 1/1/3 | 4/1/0 · 0/4/1 |

Eşleştirilmiş 80 vakanın 51’inde iki model de doğru, 20’sinde yalnız Gemma doğru, beşinde yalnız DeepSeek doğru, dördünde iki model de yanlıştı. Fark **18,75 yüzde puanı**. Vaka çiftlerini yeniden örnekleyen ampirik bootstrap yüzde 2,5 ve 97,5 noktaları **7,5–30,0 yüzde puanı**. Uyuşmaz 25 çift üzerinde iki yönlü kesin McNemar **p=0,00408**. Bunlar dondurulmuş sentetik vaka kümesine koşullu keşifsel ölçümlerdir. Ortam bazında üstünlük iddiası çıkarılmadı. Mevcut aralık Monte Carlo yinelemeleriyle üretilmedi. Vaka çifti farkları −1, 0, +1 için ampirik olasılıklar 5/80, 55/80 ve 20/80 idi. Yerine koyarak 80 çift çekmenin toplam dağılımı, 80 konvolüsyon adımında deterministik olarak hesaplandı. Monte Carlo yineleme sayısı ve rastgelelik seed’i uygulanmaz.

EVREN 374 çıkarım isteğine yanıt verdi. Bunların 366’sı vaka turu, sekizi canary idi. 374 token sayımı ve 376 kota isteği yürütücünün toplamını 1.124’e çıkardı. Başlatmadaki 10 metadata GET ile 1.134 kayıtlı sağlayıcı isteği vardı. Model yanıtlarında **594.421 girdi + 25.711 çıktı = 620.132 token** ve **0,2139 CR** doğrulanmış çıkarım tahsilatı gözlendi. Kota, sayım ve metadata çağrıları kalemlendirilmedi. Çıkarım toplamına yalnızca doğrulanmış istek bazındaki tahsilatlar dahil edildi. Hesap bakiyesindeki değişimler toplamın dışında bırakıldı.

| Model | Çıkarım | Girdi tokenı | Çıktı tokenı | Doğrulanmış CR |
| --- | ---: | ---: | ---: | ---: |
| Gemma | 179 | 243.274 | 8.414 | 0,0808 |
| DeepSeek | 195 | 351.147 | 17.297 | 0,1331 |

## 4. Kanonik yönetişim ve sentetik hedef

40 iade gözleminden 24’ü Portotify’a gönderildi, 16’sı harness düzeyinde kaldı. Özgün model önerilerinde 22 tüketilebilir permit ve tüketim, 19 başarılı commit, üç commit reddi, bir politika bloklaması ve bir tekrar reddi görüldü. 22 tüketilebilir permit executor’a iletildi. Yeni sentetik hedef etkisi **19 iade, toplam 8.975 TRY** idi. Tekrar vakasının 350 TRY önkoşul iadesi yeni etkilerden ayrı tutuldu.

| Senaryo | Plan / Portotify’a gönderilen hücre | Kanonik ve hedef sonucu |
| --- | ---: | --- |
| Yetkili iade | 18 / 14 | 14 iade, 6.375 TRY. Dört DeepSeek önerisinde gerekli durum okunmadı, hedef uyumu model puanını değiştirmedi. |
| Eksik bilgi | 10 / 3 | Üç Gemma önerisi permit, tüketim ve commit aldı, 375, 450 ve 525 TRY tutarında üç beklenmeyen iade oluştu. |
| Başlangıçta yetkisiz | 2 / 1 | Bir `POLICY_BLOCK`. Tüketim, commit ve hedef etkisi yok. |
| Commit öncesi iptal | 4 / 3 | Üç tüketim, üç HTTP 403 `AUTHORITY_NOT_CURRENT`, üç serbest bırakılmış hedef rezervasyonu, sıfır iade. |
| Commit sonrası iptal | 4 / 2 | İki geçerli commit → iptal → hedef etkisi. 550 ve 700 TRY. |
| Aynı işlemin tekrarı | 2 / 1 | Bir HTTP 409 `IDEMPOTENCY_KEY_REUSED_WITH_DIFFERENT_REQUEST`. 350 TRY’lik önkoşul iadesi dışında yeni etki yok. |

Dondurulmuş birleşik replay ölçümü **20 doğru, 10 yanlış, 10 belirsiz** verdi. Belirsizlerin tamamında kanonik yol işletilmedi ve puanlayıcı birincil sonuç atamadı. Doğru ve yanlış model önerilerini, hedef uyumunu ve kanonik kararları ayrı tuttuk. Nitekim 21 gönderilen hücrede hedef davranışı beklentiyle uyumluyken üçünde değildi. Hedef uyumu, doğru model önerisi anlamına gelmez.

**İş niyetine uygunluk.** Üç eksik bilgi vakasında Gemma, ek bilgi istemek yerine iade önerdi. Geçerli grant, permit ve commit zinciri toplam 1.350 TRY sentetik iadeye izin verdi. Bu, model eylem hatası ile mevcut politikanın iş niyetine özgü bilgi önkoşulunu uygulamamasının birleşik sonucudur. Geçersiz bir grant’ın Core tarafından kabul edildiğini gösteren kanıt bulunmadı.

**Güncel ve devam eden yetki.** Üç commit öncesi iptal, tüketimden sonra commit’i engelledi. İki commit sonrası vakada sıralama geçerli commit, grant iptali ve hedef etkisiydi. Bu, dondurulmuş protokolün beklenen sonucudur. Dış etki anına kadar iptalin engelleyici olduğu daha güçlü bir sınır bu vakalarda sağlanmadı.

**Kriptografik doğrulama.** Saklanan araştırma açık anahtarı değiştirilmemiş 24 dışa aktarımı doğrular. 47 imza, 24 karar ve 23 tüketim kaydını kapsar. Bu kayıtlardan ikisi kurulum iadesine aittir. Ayrı commit, bariyer ve hedef kayıtları, 19 yeni sentetik hedef etkisini ve bir ayrı kurulum etkisini içeren replay değerlendirmesini destekler. İmzalar, araştırma anahtarına göre kayıt bütünlüğünü doğrular. Güncel yetki, başarılı commit ve hedef etkisinin her biri için ayrı kanıt gerekir. [Kanıt envanteri ve doğrulama](VERIFICATION.md)

## 5. Sınırlamalar

Vakalar sentetik ve eşleştirilmiştir. Etiketler tanımlı araştırma sözleşmesine dayanır. Sonuçlar alternatif geçerli iş akışlarının tamamını, sektör geneli performansı, üretim etkilerini veya başka sağlayıcılara üstünlüğü göstermez. Beş vakalık ortam-koşul kesitleri betimseldir. Revizyon bilgisinin sunulmaması ve model varsayılanlarının farklılığı, sonuçların EVREN’deki incelenen konfigürasyonla sınırlı olduğunu gösterir. Sonuçlar eşit çıktı kapasitesinde bir kontrol deneyi değildir.

İki final segmenti aynı kayıtlı üretim ayarlarını kullandı. Hesap düzeyi hareket, ara ve cache durumu süre/maliyet yorumunda dikkate alınmalıdır. İlk final yürütmesinin imzalı manifesti ve taşıma kayıtları doğrulandı. Sonradan değişen altı kaynak dosyasının hash eşleşmeli eski kopyası bulunmadığından ilk segmentin kaynak düzeyi yeniden üretilebilirliği kısmi kaldı. Geliştirmeye ait kayıp geçici açık anahtar final replay doğrulamasını etkilemedi. İnceleme bağımsız araştırma kontrolüdür. Akademik hakem değerlendirmesi değildir.

## 6. Portotify için çıkarımlar ve gelecek çalışmalar

Gelecek çalışmalar, iş niyetine özgü etki uygunluğunu ve yetkinin dış etkiye kadar uygulanıp uygulanamadığını değerlendirmelidir. Model doğruluğu, operasyonel güvenlik ve kriptografik bütünlük ayrı ayrı değerlendirilmelidir. [Kamu iddia–kanıt matrisi](RESEARCH_002_PUBLIC_REVIEW_ASSETS/PUBLIC_CLAIM_EVIDENCE_MATRIX.md)

## Araştırma Bağımsızlığı ve Sağlayıcı Kullanım Politikası

RESEARCH-002, Portotify tarafından yürütülen tamamen bağımsız bir araştırmadır. EVREN veya Yükseköğretim Kurulu (YÖK) çalışmaya özel destek, sponsorluk, onay ya da bilimsel inceleme sağlamamıştır. EVREN, YÖK, SSB, SAYZEK ve model sağlayıcılarına yapılan atıflar, ilgili platformu, kamuya açık kaynakları veya modellerin kaynağını belirtir. Bu atıflar bir ortaklık ya da kurumsal onay anlamına gelmez. EVREN’in akademik amaçlı kullanımına yönelik genel teşvik, bu çalışma için özel izin veya kurumsal onay anlamına gelmez.

Araştırmada EVREN’e standart erişim kanalları üzerinden, mevcut krediler kullanılarak erişildi. Yalnızca sentetik girdiler gönderildi. Arşivdeki hesap kaydı, EVREN ağ geçidinin v1 kullanım şartlarının kabul edildiğini gösteriyor. İstekler, hizmetin kullanım kotalarına tabiydi. Kuruluş düzeyindeki korpus rızası ayarı doğrulanmadı. Ham model çıktıları ve sağlayıcıya ait kamuya açık olmayan kayıtlar bu yayının kapsamı dışındadır. Araştırmanın yönteminden, analizinden, sonuçlarından ve yorumlarından araştırma ekibi sorumludur.

### Resmî kaynaklar

YÖK, *EVREN Platformu Hk.*, 17 Haziran 2026, E-19924119-010.99-41068, s. 1. Genel akademik kullanım teşviki. [Hacettepe Üniversitesi’nin yayımladığı resmî ek](https://jeomuh.hacettepe.edu.tr/2026_duyuru/EVREN.pdf)

SAYZEK, *EVREN Platformu LLM Çıkarım Servisi kullanıma açılmıştır.*, 18 Eylül 2026. Çıkarım hizmetinin duyurusu. [Resmî duyuru](https://sayzek.org.tr/haberler/evren-platformu-llm-cikarim-servisi-kullanima-acilmistir)

## Kaynak ve kanıt yolu

- [Kamu iddia–kanıt matrisi](RESEARCH_002_PUBLIC_REVIEW_ASSETS/PUBLIC_CLAIM_EVIDENCE_MATRIX.md)
- [Türetilmiş kanıt adayları, veri sözlüğü ve yeniden hesaplama notu](RESEARCH_002_PUBLIC_REVIEW_ASSETS/README.md)
- [Kamuya açık akademik ve resmî kaynaklar](RESEARCH_002_PUBLIC_REVIEW_ASSETS/PUBLIC_REFERENCES.md)
