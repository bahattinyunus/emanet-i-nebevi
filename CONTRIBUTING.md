# Katkı Rehberi ve Kaynak Doğrulama Standartları

**Emanet-i Nebevî** külliyatına katkı sunma niyetiniz için teşekkür ederiz. Bu depo, Hz. Peygamber'in (s.a.v.) hayatı ve mirasına dair bir **emanet bilinci** ile hazırlanmaktadır. Dolayısıyla burada yapılacak her ekleme veya düzeltme, yalnızca teknik bir GitHub katkısı değil; **ilmî ve ahlâkî bir sorumluluk** taşır.

> *"Kim benim adıma bilerek yalan söylerse cehennemdeki yerine hazırlansın."* `[SAHÎH / MÜTEVÂTİR]`  
> — **(Buhârî, İlim, 38; Müslim, Mukaddime, 3)**

---

## 1. Temel İlkeler

1. **Birincil Kaynak Esası:** Her hadis ve siyer bilgisi mutlaka temel kaynaklara (Kütüb-i Sitte, Muvatta, Müsned, İbn Hişâm, İbn Sa'd, Taberî vb.) dayandırılmalıdır. İkincil veya çağdaş eserlerden yapılan alıntılarda bile rivayetin asıl kaynağı belirtilmelidir.
2. **Sıhhat Şeffaflığı:** Hiçbir rivayet sıhhat derecesi belirtilmeden eklenemez. Zayıf veya ihtilaflı bir rivayet, tarihî bütünlük veya uyarı amacıyla alınıyorsa bu durum açıkça etiketlenmeli ve gerekçelendirilmelidir.
3. **Mevzu (Uydurma) Rivayet Yasağı:** Muhaddislerin mevzu (uydurma) olduğuna hükmettiği rivayetler, **yalnızca** [sihhat-kriterleri.md](04-hadis-usulu-ve-okuma-rehberi/sihhat-kriterleri.md) gibi metodoloji bölümlerinde "uydurma olduğu belirtilerek sakındırma" amacıyla örneklenebilir. Delil veya menkıbe olarak kesinlikle kullanılamaz.
4. **Kur'an ve Bütünlük Gözetimi:** Bir rivayet eklenirken ilgili Kur'an ayetleri ve aynı konudaki diğer sahih rivayetlerle çelişmeyecek şekilde bağlamı (*esbâbü'l-vürûd*) korunmalıdır.
5. **Üslup ve Hürmet (Ta'zim):** Akademik nesnellik ve ilmî titizlik ile manevi nezaket bir arada tutulur. Mezhebî veya fikrî polemiklerden kaçınılır; farklı klasik/çağdaş yaklaşımlar saygılı bir dille aktarılır.

---

## 2. Sıhhat Etiketleme Sistemi

Depo genelinde tüm rivayetler aşağıdaki üç standart etiketten biriyle işaretlenir:

| Etiket | Tanım | Kullanım Kuralı |
| :--- | :--- | :--- |
| `[SAHÎH]` | Buhârî ve/veya Müslim'de yer alan (*Müttefekun Aleyh* dâhil) yahut muteber muhaddislerce beş sıhhat şartını taşıdığı kabul edilen rivayetler. | İtikad, ahkâm, ahlâk ve siyerde doğrudan temel delil olarak kullanılır. |
| `[HASEN]` | Sahîh şartlarını genel olarak taşımakla birlikte râvilerinden birinin zabt (hafıza/tespit) derecesi bir miktar hafif olan, ancak kabul edilebilir (*makbûl*) rivayetler. | Delil ve destekleyici metin olarak kullanılır; mümkünse muhaddisin hükmü (örn. *Tirmizî: hasen-sahîh*) parantez içinde belirtilir. |
| `[İHTİLAFLI / ZAYIF]` | Senedinde kopukluk veya râvi tenkidi bulunan, yahut klasik/çağdaş âlimler arasında sıhhati tartışmalı olan rivayetler. | Siyer kronolojisinde meşhur bir aktarım olduğu için yer veriliyorsa **mutlaka** kısa bir *tenkit/açıklama notu* eklenir. Hüküm ve inanç temellendirmesinde kullanılmaz. |

> **Not:** Ayetler için sıhhat etiketi kullanılmaz; doğrudan sure adı ve `sureNo/ayetNo` (örn. `Ahzâb, 33/21`) yazılır.

---

## 3. Kaynak Gösterim Standardı

### Kur'an-ı Kerim
* **Biçim:** `Sure Adı, SureNo/AyetNo`
* **Örnek:** `Kalem, 68/4` veya `Enbiyâ, 21/107`

### Hadis Kaynakları
* **Biçim:** `Müellif/Eser, Kitap (Bölüm), Bâb/Hadis No` *(Concordance / Wensinck veya standart DİB tertibi tercih edilir; farklı bir neşir kullanıldıysa parantez içinde belirtilir.)*
* **Örnekler:**
  * `Buhârî, Bed'ü'l-Vahy, 1`
  * `Müslim, İmân, 93`
  * `Tirmizî, Birr ve's-Sıla, 16`
  * `Ebû Dâvûd, Edeb, 60`
  * `Muvatta, Hüsnü'l-Huluk, 8`
  * `Ahmed b. Hanbel, Müsned, 2/381` *(cilt/sayfa)*

### Siyer, Tarih ve Şerh Kaynakları
* **Biçim:** `Müellif, Eser Adı, Cilt/Sayfa` *(veya bölüm adı)*
* **Örnekler:**
  * `İbn Hişâm, es-Sîretü'n-Nebeviyye, 1/133`
  * `İbn Sa'd, et-Tabakâtü'l-Kübrâ, 1/128`
  * `İbn Hacer, Fethu'l-Bârî, 1/9`

---

## 4. Hadis / Rivayet Ekleme Şablonu

Yeni bir modüle veya mevcut bir başlığa rivayet eklerken aşağıdaki Markdown şablonunu kullanın:

```markdown
> *"[Rivayetin Türkçe meâli buraya açık ve doğru biçimde yazılır.]"* `[SAHÎH]`  
> — **(Kaynak, Kitap, Bâb/No)**

* **Bağlam / Vürûd Sebebi:** *(Varsa rivayetin hangi olay üzerine söylendiği)*
* **Sened / Sıhhat Notu:** *(Özellikle `[HASEN]` ve `[İHTİLAFLI / ZAYIF]` etiketli rivayetlerde zorunludur)*
* **Ana İlke ve Çıkarım:** *(Rivayetin günümüze ve konunun bütünlüğüne bakan yönü)*
```

---

## 5. Dosya ve İsimlendirme Kuralları

* Tüm dosya ve klasör adları **küçük harf**, **ASCII karakterler** (Türkçe karakter olmadan: `ç->c`, `ğ->g`, `ı->i`, `ö->o`, `ş->s`, `ü->u`) ve **tire (`-`)** ile ayrılmış olmalıdır.
* Yeni bir dosya ekleniyorsa, [README.md](README.md) içindeki *İçerik Haritası* ve *Dizin Mimarisi* güncellenmelidir.
* Göreli (relative) Markdown bağlantıları kullanılmalıdır (örn. `[Sıhhat Kriterleri](../04-hadis-usulu-ve-okuma-rehberi/sihhat-kriterleri.md)`).

---

## 6. Pull Request (PR) Süreci ve Kontrol Listesi

1. Depoyu fork'layın ve açıklayıcı bir dal (*branch*) oluşturun (örn. `icerik/medine-vesikasi-ekleme` veya `tashih/tirmizi-kaynak-no`).
2. Değişikliklerinizi küçük, odaklı commit'ler hâlinde kaydedin.
3. PR açmadan önce aşağıdaki kontrol listesini doğrulayın:

- [ ] Eklenen tüm hadis ve siyer bilgilerinin birincil kaynağı yazıldı.
- [ ] Her rivayetin yanında doğru sıhhat etiketi (`[SAHÎH]`, `[HASEN]`, `[İHTİLAFLI / ZAYIF]`) yer alıyor.
- [ ] `[İHTİLAFLI / ZAYIF]` rivayetler için açıklayıcı tenkit notu eklendi.
- [ ] Kaynak numaraları ve kitap/bâb adları teyit edildi.
- [ ] Üslup, akademik titizlik ve ta'zim (hürmet) dengesine uygun.
- [ ] Yeni dosya eklendiyse [README.md](README.md) ve ilgili bağlantılar güncellendi.
- [ ] Türkçe imlâ, noktalama ve Markdown biçimlendirmesi kontrol edildi.

---

## 7. Hata Bildirimi (Issue)

Bir kaynak numarasında yanlışlık, kırık bağlantı, eksik sıhhat notu veya metin/tercüme hatası fark ederseniz lütfen **Issue** açarak:
1. Dosya adını ve ilgili başlığı,
2. Mevcut ifadeyi,
3. Önerilen düzeltmeyi ve dayandığı kaynağı

kısaca paylaşın. İlmin emanetine ortak olduğunuz için teşekkürler.
