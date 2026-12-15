# Randevu Takip Sistemi

Bir sağlıklı yaşam kompleksi için terminal üzerinden çalışan, Python ile yazılmış basit randevu ve gelir/kâr takip programı. (İleri Yazılım Teknikleri dersi ödevi)

## Ne Yapar?

| Menü | İşlem |
|------|-------|
| 1 | **Randevu Ekle** – müşteri adı, tarih, saat ve hizmet bilgisini kaydeder |
| 2 | **Randevuları Listele** – tüm randevuları tarih sırasına göre gösterir |
| 3 | **Randevu Ara** – müşteri adına göre (büyük/küçük harf fark etmez) arar |
| 4 | **Randevu İptal Et** – seçilen aktif randevuyu iptal eder |
| 5 | **Randevu Tamamla** – seçilen aktif randevuyu "tamamlandı" yapar |
| 6 | **Gelir / Kâr Hesapla** – toplam gelir, kâr, kâr yüzdesi, ortalama ücret ve hizmet bazlı tablo |

Kurallar:
- Her randevu 1 saat sürer; randevular 09:00 – 17:00 arasında tam saatlerde verilir.
- Aynı gün ve aynı saatte iki **aktif** randevu oluşturulamaz (iptal/tamamlanan randevular saati engellemez).
- Geçmiş tarihe randevu eklenemez.
- Hatalı girişte program kapanmaz, uyarı verip tekrar sorar.

## Hizmetler ve Ücretler

| Hizmet | Ücret (TL) | Maliyet (TL) | Kâr (TL) |
|--------|-----------:|-------------:|---------:|
| Masaj | 800 | 300 | 500 |
| Sauna | 400 | 120 | 280 |
| Yoga Dersi | 350 | 100 | 250 |
| Pilates | 450 | 150 | 300 |
| Cilt Bakımı | 900 | 400 | 500 |
| Kişisel Antrenman | 700 | 250 | 450 |
| Beslenme Danışmanlığı | 600 | 150 | 450 |

**Kâr yüzdesi** = (toplam kâr / toplam gelir) × 100. Hizmet türleri `main.py` içindeki `HIZMETLER` sözlüğünden değiştirilebilir.

## Nasıl Çalıştırılır?

Python 3.9+ gerekir.

```bash
pip install -r requirements.txt
python main.py
```

Program açıldığında `randevular.json` dosyasındaki kayıtlar otomatik yüklenir; her ekleme/iptal/tamamlama işleminden sonra dosya otomatik güncellenir.

## Proje Yapısı

```
main.py          -> menü, girdi kontrolleri ve randevu işlemleri (fonksiyonlar)
modeller.py      -> Randevu (temel sınıf) ve HizmetRandevusu (kalıtım) sınıfları
depolama.py      -> JSON kaydetme / yükleme
raporlar.py      -> NumPy ve Pandas ile gelir / kâr raporları
randevular.json  -> 20 örnek randevu kaydı
```

## Kullanılan Konular

- **Fonksiyonlar:** her menü işlemi için ayrı fonksiyon (`randevu_ekle`, `randevu_ara`, ...).
- **OOP ve kalıtım:** `HizmetRandevusu`, `Randevu` sınıfından türetilmiştir (`super().__init__`, `sozluge_cevir` metodunun genişletilmesi).
- **Hata kontrolü:** `try/except` ile geçersiz tarih, saat, sayı, bozuk veya eksik JSON dosyası yönetilir.
- **JSON:** randevular `randevular.json` dosyasında saklanır, program yeniden açıldığında kaybolmaz.
- **NumPy:** tamamlanan hizmetlerin ortalama ücreti (`np.mean`), toplam gelir ve kâr (`np.sum`).
- **Pandas:** `groupby` ile hizmet türüne göre tamamlanan adet, gelir ve kâr tablosu.

## Örnek Veri

`randevular.json` içinde 20 randevu vardır: 12 tamamlanmış, 3 iptal edilmiş ve 5 aktif.
