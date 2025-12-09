# Hasta Kayıt Uygulaması (Tkinter + SQLite)

Bu proje, veri yapılarını ve GUI uygulamalarını öğrenirken geliştirdiğim **basit bir hasta kayıt sistemi**dir. Python, Tkinter ve SQLite kullanılarak hazırlanmıştır. Amacı; hasta ekleme, güncelleme, silme, ve kayıtlar arasında gezinti gibi temel CRUD operasyonlarını gerçek bir uygulama şeklinde göstermektir.

---

## 🎯 Özellikler

* Hasta ekleme (ad, soyad, T.C., cinsiyet, doğum tarihi, kilo, boy, şikayet, ilaçlar, kronik hastalıklar, poliklinik)
* Kayıtları SQLite veritabanında saklama (`hasta_bilgileri.db`) ve tablo oluşturma
* Kayıt güncelleme ve silme
* Kayıtlar arasında "önceki" / "sonraki" dolaşma
* Form üzerinde kronik hastalıklar için checkbox'lar
* VKİ (BMI) otomatik hesaplama ve hatalı boy girişinde uyarı
* Veritabanını tamamen silme seçeneği (onaylı)

---

## 🧭 Proje Yapısı

```
project_root/
├─ main.py                  # Uygulamayı başlatan kontrol kodu (controller)
├─ form.py                  # Tkinter tabanlı Form sınıfı ve UI bileşenleri
├─ hasta.py                 # Hasta sınıfı (model), VKİ hesaplama vb.
└─ hasta_bilgileri.db       # SQLite veritabanı (runtime oluşturulur)
```

> Not: Dosya adları senin gönderdiğin kaynak kodlarına göre uyarlanmıştır. Eğer farklıysa lütfen düzenle.

---

## 🔧 Gereksinimler

* Python 3.8+
* Tkinter (çoğu Python dağıtımında varsayılan gelir)
* sqlite3 (Python içinde gelir)

Kurulum (örnek):

```bash
# sanal ortam oluştur (opsiyonel)
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\\Scripts\\activate    # Windows


python main.py
```

---

## 🚀 Kullanım — Adım Adım

1. Depoyu klonla veya dosyaları proje klasörüne koy.
2. Terminal/komut istemcisinden proje dizinine geç:

   ```bash
   cd project_root
   ```
3. Uygulamayı başlat:

   ```bash
   python main.py
   ```
4. Açılan arayüzde hasta bilgilerini gir:

   * Ad, Soyad, T.C. No
   * Doğum tarihi (gün/ay/yıl), cinsiyet seçimi
   * Kilo (kg) ve boy (m) → VKİ otomatik hesaplanır
   * Kronik hastalıkları checkbox ile işaretle
   * Poliklinik ve şikayet alanlarını doldur
5. **HASTA KAYDET** butonuna basarak kayıt oluştur.
6. Kayıtlar arası gezinmek için `<<<` ve `>>>` butonlarını kullan.
7. Bir kaydı silmek için ilgili kayıt aktifken **KAYIT SİL** tuşuna bas.
8. Tüm veritabanını silmek için **DOSYAYI SİL** tuşunu kullan (onay kutusu çıkar).

---

## 🧩 Veritabanı Şeması (hasta_sayfası_1)

Tablo `hasta_sayfası_1` şu alanları içerir:

* `ID` INTEGER PRIMARY KEY AUTOINCREMENT
* `AD` TEXT
* `SOYAD` TEXT
* `TC_NO` TEXT
* `CİNSİYET` TEXT
* `DOĞUM_TARİHİ` DATE
* `BOY` REAL
* `KİLO` REAL
* `VKİ` REAL
* `KRONİK_HASTALIKLAR` TEXT
* `İLAÇLAR` TEXT
* `POLİKLİNİK` TEXT
* `ŞİKAYET` TEXT

(Uygulama ilk çalıştırmada tabloyu otomatik oluşturur.)
---

