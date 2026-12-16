"""Sağlıklı Yaşam Kompleksi - Randevu ve Gelir Takip Sistemi
İleri Yazılım Teknikleri Ödevi

Çalıştırmak için:  python main.py
"""

from datetime import datetime

import depolama
import raporlar
from modeller import HizmetRandevusu, Randevu, TARIH_FORMATI, SAAT_FORMATI

# Hizmet adı: (ücret, maliyet)  -> kâr = ücret - maliyet
HIZMETLER = {
    "Masaj": (800, 300),
    "Sauna": (400, 120),
    "Yoga Dersi": (350, 100),
    "Pilates": (450, 150),
    "Cilt Bakımı": (900, 400),
    "Kişisel Antrenman": (700, 250),
    "Beslenme Danışmanlığı": (600, 150),
}

ILK_SAAT = 9    # ilk randevu 09:00
SON_SAAT = 17   # son randevu 17:00 (her randevu 1 saat sürer)


# ---------------------------------------------------------------- Girdi yardımcıları
def turkce_kucult(metin):
    """Türkçe harflere uygun küçük harfe çevirme (I -> ı, İ -> i)."""
    return metin.replace("İ", "i").replace("I", "ı").lower()


def isim_al(mesaj="Müşteri adı soyadı: "):
    while True:
        isim = " ".join(input(mesaj).split())
        if isim and all(parca.isalpha() for parca in isim.split()):
            return isim
        print("[!] İsim boş olamaz ve yalnızca harflerden oluşmalıdır.")


def tarih_al(mesaj="Tarih (GG.AA.YYYY): "):
    while True:
        giris = input(mesaj).strip()
        try:
            tarih = datetime.strptime(giris, TARIH_FORMATI)
        except ValueError:
            print("[!] Geçersiz tarih. Örnek: 25.12.2026")
            continue
        if tarih.date() < datetime.now().date():
            print("[!] Geçmiş bir tarihe randevu verilemez.")
            continue
        return tarih.strftime(TARIH_FORMATI)


def saat_al(mesaj=f"Saat ({ILK_SAAT:02d}:00 - {SON_SAAT:02d}:00, tam saat): "):
    while True:
        giris = input(mesaj).strip()
        try:
            saat = datetime.strptime(giris, SAAT_FORMATI)
        except ValueError:
            print("[!] Geçersiz saat. Örnek: 14:00")
            continue
        if saat.minute != 0 or not (ILK_SAAT <= saat.hour <= SON_SAAT):
            print(f"[!] Randevular {ILK_SAAT:02d}:00 ile {SON_SAAT:02d}:00 arasında, "
                  "tam saatlerde verilir.")
            continue
        return saat.strftime(SAAT_FORMATI)


def hizmet_sec():
    """Kullanıcıya hizmet listesini gösterir; (ad, ücret, maliyet) döndürür."""
    adlar = list(HIZMETLER)
    print("\nHizmetler:")
    for sira, ad in enumerate(adlar, start=1):
        print(f"  {sira}) {ad:<22}{HIZMETLER[ad][0]} TL")
    while True:
        try:
            secim = int(input("Hizmet numarası: "))
        except ValueError:
            print("[!] Lütfen bir sayı girin.")
            continue
        if 1 <= secim <= len(adlar):
            ad = adlar[secim - 1]
            ucret, maliyet = HIZMETLER[ad]
            return ad, ucret, maliyet
        print("[!] Listedeki numaralardan birini girin.")


# ---------------------------------------------------------------- Yardımcı fonksiyonlar
def yeni_id_uret(randevular):
    return max((r.randevu_id for r in randevular), default=0) + 1


def cakisma_var_mi(randevular, tarih, saat):
    """Aynı gün ve saatte başka bir AKTİF randevu var mı?"""
    return any(r.aktif_mi() and r.ayni_zaman_mi(tarih, saat) for r in randevular)


def randevu_sec(randevular, eylem):
    """Aktif randevular arasından kullanıcının seçtiği randevuyu döndürür."""
    aktifler = [r for r in randevular if r.aktif_mi()]
    if not aktifler:
        print("[!] İşlem yapılabilecek aktif randevu yok.")
        return None
    randevulari_listele(aktifler, "Aktif randevular")
    while True:
        giris = input(f"{eylem} randevu no (vazgeçmek için boş bırakın): ").strip()
        if giris == "":
            return None
        try:
            no = int(giris)
        except ValueError:
            print("[!] Lütfen bir sayı girin.")
            continue
        for r in aktifler:
            if r.randevu_id == no:
                return r
        print("[!] Bu numarada aktif bir randevu yok.")


# ---------------------------------------------------------------- Menü işlemleri
def randevu_ekle(randevular):
    print("\n--- Randevu Ekle ---")
    musteri = isim_al()
    tarih = tarih_al()
    saat = saat_al()

    if cakisma_var_mi(randevular, tarih, saat):
        print(f"[!] {tarih} {saat} saatinde zaten aktif bir randevu var. "
              "Lütfen başka bir saat seçin.")
        return

    hizmet, ucret, maliyet = hizmet_sec()
    randevu = HizmetRandevusu(yeni_id_uret(randevular), musteri, tarih, saat,
                              hizmet, ucret, maliyet)
    randevular.append(randevu)
    depolama.kaydet(randevular)
    print(f"[+] Randevu eklendi: {randevu}")


def randevulari_listele(randevular, baslik="Tüm randevular"):
    print(f"\n--- {baslik} ---")
    if not randevular:
        print("Gösterilecek randevu yok.")
        return
    for r in sorted(randevular, key=lambda x: x.zaman()):
        print(r)
    print(f"Toplam: {len(randevular)} randevu")


def randevu_ara(randevular):
    print("\n--- Randevu Ara ---")
    aranan = turkce_kucult(input("Müşteri adı (veya bir kısmı): ").strip())
    if not aranan:
        print("[!] Arama metni boş olamaz.")
        return
    bulunanlar = [r for r in randevular
                  if aranan in turkce_kucult(r.musteri_adi)]
    randevulari_listele(bulunanlar, f"Arama sonucu: '{aranan}'")


def randevu_iptal_et(randevular):
    print("\n--- Randevu İptal Et ---")
    randevu = randevu_sec(randevular, "İptal edilecek")
    if randevu is None:
        return
    onay = input(f"'{randevu.musteri_adi}' randevusu iptal edilsin mi? (e/h): ")
    if turkce_kucult(onay.strip()) == "e":
        randevu.iptal_et()
        depolama.kaydet(randevular)
        print("[+] Randevu iptal edildi.")
    else:
        print("İşlem iptal edildi, randevu korunuyor.")


def randevu_tamamla(randevular):
    print("\n--- Randevu Tamamla ---")
    randevu = randevu_sec(randevular, "Tamamlanacak")
    if randevu is None:
        return
    randevu.tamamla()
    depolama.kaydet(randevular)
    print(f"[+] Randevu tamamlandı olarak işaretlendi. "
          f"Kazanç: {randevu.ucret:.0f} TL")


def gelir_kar_hesapla(randevular):
    print("\n--- Gelir / Kâr Raporu ---")
    ozet = raporlar.gelir_ozeti(randevular)
    if ozet is None:
        print("Henüz tamamlanmış bir randevu yok.")
        return
    print(f"Tamamlanan randevu sayısı : {ozet['adet']}")
    print(f"Toplam gelir              : {ozet['toplam_gelir']:.2f} TL")
    print(f"Toplam kâr                : {ozet['toplam_kar']:.2f} TL")
    print(f"Kâr yüzdesi               : %{ozet['kar_yuzdesi']:.2f}")
    print(f"Ortalama ücret (NumPy)    : {ozet['ortalama_ucret']:.2f} TL")

    print("\nHizmet türlerine göre rapor (Pandas):")
    print(raporlar.hizmet_tablosu(randevular).to_string(index=False))


# ---------------------------------------------------------------- Ana döngü
def menuyu_goster():
    print("\n=========== RANDEVU TAKİP SİSTEMİ ===========")
    print("1) Randevu Ekle")
    print("2) Randevuları Listele")
    print("3) Randevu Ara")
    print("4) Randevu İptal Et")
    print("5) Randevu Tamamla")
    print("6) Gelir / Kâr Hesapla")
    print("0) Çıkış")


def main():
    randevular = depolama.yukle()
    print(f"{len(randevular)} randevu kaydı yüklendi.")

    islemler = {
        "1": randevu_ekle,
        "2": randevulari_listele,
        "3": randevu_ara,
        "4": randevu_iptal_et,
        "5": randevu_tamamla,
        "6": gelir_kar_hesapla,
    }

    while True:
        menuyu_goster()
        secim = input("Seçiminiz: ").strip()
        if secim == "0":
            print("Çıkış yapılıyor. Kayıtlar randevular.json dosyasında saklandı.")
            break
        islem = islemler.get(secim)
        if islem is None:
            print("[!] Geçersiz seçim, lütfen menüdeki numaralardan birini girin.")
            continue
        try:
            islem(randevular)
        except Exception as hata:  # beklenmeyen hatada program kapanmasın
            print(f"[!] Beklenmeyen bir hata oluştu: {hata}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram sonlandırıldı.")
