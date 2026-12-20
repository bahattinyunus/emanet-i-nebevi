# Değişiklik Günlüğü (Changelog)

Bu dosyada **Emanet-i Nebevî** külliyatındaki tüm önemli içerik, görsel ve altyapı güncellemeleri kaydedilir.

## [1.3.0] - 2026-12-19

### Büyük İçerik Genişlemesi (4 Yeni Kapsamlı Modül)
* **Diplomatik Mektuplar ve Antlaşmalar:** `01-veda-hutbesi-ve-emanetler/diplomatik-mektuplar-ve-antlasmalar.md` — Hudeybiye Antlaşması maddeleri, 8 hükümdara davet mektubu (Herakleios tam metni dâhil) ve Necran Emanname'si.
* **Şemâil-i Şerîf ve Günlük Hayat:** `03-usve-i-hasene-ahlaki/semail-ve-gunluk-hayat.md` — Hilye-i Şerîf, konuşma/dinleme nezaketi, tebessüm ve mizah, temizlik, giyim ve sofra adabı.
* **Nebevî Dualar ve Zikirler:** `03-usve-i-hasene-ahlaki/nebevi-dualar-ve-zikirler.md` — Sahîh kaynaklı *cevâmiu'l-kelim* dualar, *Seyyidü'l-İstiğfâr*, sığınma ve şükür duaları.
* **Kırk Hadis Seçkisi:** `04-hadis-usulu-ve-okuma-rehberi/kirk-hadis-seckisi.md` — Tamamı `[SAHÎH]` ve `[HASEN]` kaynaklı, 4 tematik bölümde derlenmiş 40 temel hadis.

### Amiral Gemisi README.md
* Ana `README.md` kapsamlı biçimde genişletildi: görsel modül vitrini, 10 temel Nebevî ilke özeti, 3 okuyucu profili rehberi, külliyat istatistikleri, sıhhat metodolojisi tablosu, GitHub Pages rehberi ve Sık Sorulan Sorular (SSS) bölümü eklendi.

## [1.2.0] - 2026-12-19

### Görsel Setinin Tamamlanması
* Kalan 3 modül için aynı tezhip/atmosferik paletle özgün 16:9 banner görselleri eklendi: `03-usve-i-hasene-banner.jpg`, `04-hadis-usulu-banner.jpg`, `05-egitim-ders-banner.jpg`.

### Eklenen İlmî Modüller
* **Örnek Sahâbe Portreleri:** `02-kronolojik-siyer/sahabe-portreleri.md` — 10 örnek sahâbînin kaynaklı portreleri ve temel dersleri.
* **İktisat, Ticaret ve Emek Ahlâkı:** `03-usve-i-hasene-ahlaki/ekonomi-ve-ticaret-ahlaki.md` — Alın teri, şeffaf ticaret, işçi hakları, Medine Pazarı ve infak dengesi.
* **Meşhur Zayıf ve Mevzu Rivayetler:** `04-hadis-usulu-ve-okuma-rehberi/meshur-zayif-ve-mevzu-rivayetler.md` — Halk arasında yaygın uydurma/zayıf sözler, sahîh asılları ve 4 adımlı teyit rehberi.
* **Ders ve Oturum Şablonu:** `05-egitim-ve-ders-notlari/ders-sunum-sablonu.md` — 75 dakikalık okuma grubu akışı ve kopyalanabilir haftalık not şablonu.

### Web Okuma Portalı ve Otomasyon
* `scripts/build_site.py` — Tam metin aramalı, koyu/açık temalı, mobil uyumlu, Mermaid ve sıhhat rozeti destekli sıfır bağımlılıklı statik web külliyatı üreticisi.
* `.github/workflows/deploy-pages.yml` — GitHub Pages otomatik derleme ve yayın iş akışı.
* `scripts/validate_repo.py` — UTF-8 (BOM'suz) kodlama kontrolü, H1/breadcrumb/gezinme denetimi ve `--json` rapor desteği eklendi.

## [1.1.0] - 2026-12-18

### Eklenen İçerikler
* **Medine Vesikası:** `01-veda-hutbesi-ve-emanetler/medine-vesikasi.md` — Çoğulcu toplum, altı temel ilke, kaynak/sıhhat notu ve Veda Hutbesi karşılaştırması.
* **Büyük Siyer Kronolojisi ve Coğrafî Özet:** `02-kronolojik-siyer/kronoloji-ve-harita-ozeti.md` — Mermaid akış diyagramları, Mekke–Medine karşılaştırması, gazveler/antlaşmalar tablosu ve coğrafya özeti.
* **Seviyeli Kaynakça ve Okuma Listesi:** `05-egitim-ve-ders-notlari/kaynakca-ve-okuma-listesi.md` — Başlangıç/orta/ileri seviye eserler, klasik kaynaklar ve güvenilir dijital doğrulama araçları.
* **Soru ve Değerlendirme Bankası:** `05-egitim-ve-ders-notlari/soru-ve-degerlendirme-bankasi.md` — 4 dönemlik, tıklanabilir cevap anahtarlı öz değerlendirme testleri ve açık uçlu müzakere soruları.
* **Modül Dizin Sayfaları:** Beş ana klasörün her biri için öğrenme hedefleri ve okuma sırası içeren `README.md` dosyaları.

### Görsel ve Gezinme Geliştirmeleri
* `assets/images/` altında depo ve modüller için özel olarak üretilmiş özgün, anikonik İslâmî tezhip/atmosferik banner görselleri.
* Tüm içerik dosyalarının üst ve alt kısımlarına tutarlı konum (*breadcrumb*) ve önceki/sonraki sayfa gezinme bağlantıları.
* `README.md` için rozetler (*badges*), kahraman görseli (*hero banner*), görsel öğrenme yol haritası (Mermaid) ve güncel içerik istatistikleri.

### Altyapı ve Kalite Güvencesi
* `scripts/validate_repo.py` — İç bağlantıları, görsel dosyalarını, dosya isimlendirme kurallarını ve `README.md` kapsamını denetleyen sıfır bağımlılıklı Python doğrulama betiği.
* `.github/workflows/validate-repo.yml` — Her push ve PR'da çalışan GitHub Actions doğrulama iş akışı.
* `.github/ISSUE_TEMPLATE/` (kaynak tashihi ve yeni içerik önerisi formları) ve `.github/pull_request_template.md`.
* `LICENSE` (CC BY-SA 4.0), `CODE_OF_CONDUCT.md` ve `.gitignore`.

## [1.0.0] - 2026-12-18

### İlk Yayın
* 5 ana modül (Veda Hutbesi ve Emanetler, Kronolojik Siyer, Üsve-i Hasene Ahlâkı, Hadis Usulü ve Okuma Rehberi, Eğitim ve Ders Notları) ve 14 temel içerik dosyası.
* `README.md` ve `CONTRIBUTING.md` (sıhhat etiketleme ve kaynak gösterim standartları).
