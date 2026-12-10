# GCP CDL Exam Trainer

Google Cloud **Cloud Digital Leader (CDL)** sertifika sınavına hazırlık için masaüstü pratik uygulaması.
Hazır Türkçe soru bankası, gerçek sınavı taklit eden süreli mod ve ilerleme takibi içerir.
**Tamamen çevrimdışı çalışır**: internet erişimi, hesap veya ek paket gerekmez.

> *English summary: an offline Tkinter desktop quiz app for the Google Cloud Cloud Digital Leader exam, with a
> built-in bilingual (Turkish/English) question bank, timed exam simulation and progress tracking.
> No dependencies beyond Python.*

## Özellikler

- **147 hazır CDL sorusu (Türkçe + İngilizce)**: [resmi sınav rehberinin](https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf)
  (12 Ağustos 2026 sürümü) 6 bölümüne ve 14 alt başlığına (1.1–6.2) göre dağıtılmıştır; bölüm ağırlıkları rehberdekine
  yakındır (%18 × 5 bölüm + %10). Sorular iş senaryosu biçimindedir; yapay zekâ ajanları, Gemini, Model Armor,
  Google Security Operations, AlloyDB/BigQuery Omni gibi güncel konuları kapsar. 16 soru "iki seçenek seçin" tipindedir.
- **Sınav hazırlık skoru**: ana ekranda, bölümlerin resmi ağırlıklarıyla birleştirilmiş bir tahmin. Yalnızca kolay
  bölümleri çalışmak skoru şişirmez; hiç çözülmemiş bölüm 0 puan alır ve en çok çalışılacak alan gösterilir.
- **Türkçe / English / İki dilli**: tüm sorular ve açıklamalar iki dilde. Gerçek sınav İngilizce olduğu için
  sınava yaklaştıkça English modunda çalışmanız önerilir. Herhangi bir soruda `T` tuşuyla dili anında değiştirin.
- **Arayüz dili TR / EN**: ana ekranın sağ üstündeki `TR | EN` düğmesiyle menüler, düğmeler ve mesajlar
  Türkçe ya da İngilizce olur. Soru dili ayrı bir ayardır; örneğin arayüz Türkçe, sorular English olabilir.
- **Pratik modu**: her sorudan sonra anında doğru/yanlış ve açıklama.
- **Sınav simülasyonu**: gerçek sınava benzer süreli (rehbere göre 50–60 soru / 90 dk; uygulama 55 soruyu baz alır), sorular alan ağırlıklarına göre dağıtılır,
  işaretleme (⚑) ve soru listesi ile gezinme.
- **Akıllı tekrar**: daha önce yanlış yaptığınız veya hiç görmediğiniz sorulara öncelik; "yalnızca yanlışlarım" modu.
- **İlerleme**: alan bazında başarı oranı ve oturum geçmişi.
- **JSON içe/dışa aktarma**: kendi sorularınızı ekleyin.

## Soruların güvenilirliği

Her hazır soruda, sınav rehberindeki alt başlık kodu (`objective`, ör. `2.3`), doğru cevabı destekleyen **resmi Google Cloud dokümantasyonu linki** (`source_url`) ve o sayfada
geçmesi gereken **anahtar ifadeler** (`check`) bulunur. Pratik modunda açıklamanın altında kaynak linki gösterilir;
şüphelendiğiniz bir soruyu oradan kendiniz doğrulayabilirsiniz.

`tools/check_sources.py` betiği tüm kaynak sayfalarını indirip bu ifadelerin hâlâ dokümanda geçtiğini kontrol eder.
Google dokümanları değiştiğinde hangi soruların gözden geçirilmesi gerektiğini gösterir (internet gerekir;
uygulamanın kendisi çevrimdışı çalışır):

```bash
python tools/check_sources.py
```

Bu kontrol, doğru cevaptaki bilginin resmi kaynakta geçtiğini doğrular; sorunun gerçek sınavla aynı olduğunu garanti
etmez. Sorular özgündür, gerçek sınav soruları değildir. Ek pratik için Google'ın resmi
[örnek soruları](https://cloud.google.com/learn/certification/cloud-digital-leader) en güvenilir kaynaktır.

### Soru kalitesi kuralları

Sorular gerçek sınav gibi bilgiyle çözülsün, sınav tekniğiyle (ipucu avlayarak) çözülmesin diye
`tests/test_quality.py` şu kuralları denetler:

- Doğru cevap çoğunlukla en uzun şık olmamalı (sorulara göre %30'un altında).
- "always / never / only" gibi kesin ifadeler yanlış şıklarda belirgin şekilde daha sık geçmemeli.
- Doğru cevabın konumu dengeli dağılmalı.
- Bankanın en az %8'i "iki seçenek seçin" tipinde olmalı (şu an 16 soru).
- Aynı kavramı soran neredeyse aynı iki soru olmamalı.
- Soru kökleri gerçek sınav gibi senaryo olmalı: şirket bağlamı ve "Google'ın önerdiği yöntem", "en az
  operasyon yükü", "en düşük maliyet" gibi kısıtlar (ortalama 220 karakterin üzerinde, 150 karakterin altında kök yok).

Yeni soru eklerken `python -m unittest discover -s tests` komutunu çalıştırın.

## Kurulum

Tek gereksinim **Python 3.10+**. [python.org](https://www.python.org/downloads/) kurulumu Tkinter'ı içerir;
kurulumda **"Add python.exe to PATH"** seçeneğini işaretleyin.

**Windows:** `start-windows.bat` dosyasına çift tıklayın. Başka kurulum adımı yoktur.
Masaüstünde simgeli bir kısayol isterseniz `create-desktop-shortcut.bat` dosyasını bir kez çalıştırın.

**macOS / Linux:**

```bash
./start.sh
```

veya doğrudan `python3 main.py`. Linux'ta Tkinter yoksa: `sudo apt install python3-tk`

## Klavye kısayolları

| Tuş | İşlev |
|---|---|
| `1`–`5` | Seçenek seç / işaretle |
| `Enter` | Kontrol et / sonraki soru |
| `←` `→` | Önceki / sonraki soru |
| `T` | Sorunun dilini değiştir (Türkçe ⇄ English) |

## Kendi sorularınızı eklemek (JSON)

```json
[
  {
    "exam": "CDL",
    "domain": 2,
    "topic": "Cloud Storage",
    "difficulty": "orta",
    "question": "Soru metni…",
    "options": ["A seçeneği", "B seçeneği", "C seçeneği", "D seçeneği"],
    "correct": [0],
    "explanation": "Neden A doğru…",
    "source_url": "https://cloud.google.com/…",
    "en": {
      "question": "Question text…",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "explanation": "Why A is correct…"
    }
  }
]
```

`correct` 0 tabanlı indeks listesidir; birden fazla doğru cevap için `[0, 2]` gibi yazın.
`en` alanı isteğe bağlıdır; seçenekler Türkçedekiyle aynı sırada olmalıdır. Yoksa soru Türkçe gösterilir.
Seçenekler her oturumda karıştırılır.

## Proje yapısı

```
main.py                 Başlatıcı
examtrainer/exams.py    Sınav tanımları, alanlar ve ağırlıklar
examtrainer/store.py    Soru bankası, istatistik ve ayar dosyaları
examtrainer/engine.py   Soru seçimi, karıştırma, puanlama
examtrainer/gui.py      Tkinter arayüzü
examtrainer/i18n.py     Arayüz metinleri (Türkçe / English)
examtrainer/assets/     Uygulama simgesi
questions/cdl.json      Hazır CDL soru bankası
tests/                  Birim testleri (python -m unittest discover -s tests)
tools/check_sources.py  Soruları resmi dokümantasyonla karşılaştırır
data/                   İlerleme verileri (otomatik oluşur, git'e girmez)
```

## Notlar

- **Önceki ACE sürümü** (Associate Cloud Engineer, 360 soru) silinmedi: `ace-edition` dalında duruyor.
  Geri dönmek için: `git checkout ace-edition`.

- Alan adları ve ağırlıkları resmi rehbere göre yaklaşıktır; Google sınavı zaman zaman günceller.
  Güncel rehber: <https://cloud.google.com/learn/certification/cloud-digital-leader>
- Google geçme notunu açıklamaz; uygulama %70'i hedef olarak kullanır.
- Bu proje Google ile bağlantılı değildir; sorular özgün pratik sorularıdır, gerçek sınav soruları değildir.

## Lisans

[MIT](LICENSE). Google Cloud, Google Cloud Platform ve Cloud Digital Leader, Google LLC'nin ticari markalarıdır;
bu proje Google ile bağlantılı değildir ve Google tarafından onaylanmamıştır.
