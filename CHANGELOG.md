# Değişiklik Günlüğü (Changelog)

Bu dosyada **Emanet-i Nebevî** külliyatındaki tüm önemli içerik, görsel ve altyapı güncellemeleri kaydedilir.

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
