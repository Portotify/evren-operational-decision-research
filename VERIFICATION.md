# Offline evidence verification

Run the command from the root of a normal Git clone of the selected release revision, a clean extraction of the release ZIP, or an exported Git archive. For the ZIP, first compare its SHA-256 digest with the trusted companion digest. Use Python 3.12 with the dependency listed in [requirements-verification.txt](requirements-verification.txt).

```sh
python -I -B verify_evidence.py
```

The command requires no network, Portotify backend, database or provider account. The wrapper checks every packaged file against [SHA256SUMS](SHA256SUMS). It then checks the exact inputs against [the evidence manifest](evidence/SHA256SUMS) and invokes the pinned verifier for each export. Success ends with:

```text
Verified 24 exports and 47 signatures. Authority, commitment and target effect were not evaluated.
```

The manifests use SHA-256 over raw file bytes. Each line uses a lowercase hexadecimal digest, a space and an asterisk, and a relative path. The root manifest includes the root Git attributes file and excludes itself. The only checkout inventory exception is a normal root .git metadata directory, recognized by its HEAD and config files and its objects and refs directories. A root .git file and linked worktrees are outside this mode. Other unexpected entries, including hidden, ignored, nested Git metadata and linked entries, fail verification. The evidence manifest lists the 24 unchanged exports, the retained public key and the exact verifier. The wrapper validates the expected set before verifying signatures.

## Türkçe doğrulama

Komutu, seçilen sürümün normal bir Git klonunun kök dizininde, yayın ZIP’inin açıldığı temiz bir dizinde veya Git arşivinin açıldığı kök dizinde çalıştırın. ZIP’in SHA-256 özetini önce güvenilir eşlikçi özetle karşılaştırın. Python 3.12 ve [doğrulama bağımlılıkları](requirements-verification.txt) kurulu olmalıdır.

```sh
python -I -B verify_evidence.py
```

Kök manifesti .gitattributes dosyasını kapsar, kendisini kapsamaz. Normal bir klonda tek istisna, kökteki .git metadata dizinidir. Betik bu dizini HEAD ve config dosyaları ile objects ve refs dizinlerinden tanır. Kökte .git dosyası kullanan bağlı çalışma ağaçları bu kapsamda değildir. Diğer beklenmedik dosya ve dizinler reddedilir. Bunlara gizli veya Git’in yok saydığı dosyalar, iç içe Git metadata’sı ve bağlantılı girdiler dahildir. Başarılı doğrulama 24 dışa aktarım ve 47 imza bildirir. İmzalar güncel yetkiyi, başarılı commit’i veya hedef etkisini doğrulamaz.

## Reading the inventory

[INVENTORY.csv](evidence/INVENTORY.csv) lists one row per export. Signed decision and consumption columns are counted from the JSON. Commitment and synthetic target columns summarize the corresponding separate replay records. The ZIP carries those summaries and the public replay CSV. It does not carry the private commitment, target or provider records themselves.

| Quantity | Count |
| --- | ---: |
| Signed decision records | 24 |
| Signed consumption records | 23 |
| Total signed records | 47 |
| Signed records attributable to the setup refund | 2 |
| New model-driven synthetic target effects, separately evidenced | 19 |
| Separate synthetic setup effect | 1 |
| Signed consumptions followed by a refused commitment | 3 |

Signature verification establishes integrity relative to the retained research public key. Verification of the presented chain establishes linkage among the supplied records. Current execution authority, success of an execution commitment, and target effect are separate questions. The signing key is for the local experiment. The evidence does not cryptographically authenticate the model output or prove corpus completeness.

Keep the export bytes unchanged. The R1 verifier supports other input formats, but this package's batch command is bounded to the R2 signed effect exports. See [provenance](PROVENANCE.md) and [file-level rights](REDISTRIBUTION.csv).
