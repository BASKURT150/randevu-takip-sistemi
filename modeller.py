"""Randevu sınıfları (OOP + kalıtım).

Randevu            -> temel sınıf (müşteri, tarih, saat, durum)
HizmetRandevusu    -> Randevu'dan türer (hizmet, ücret, maliyet ve kâr bilgisi ekler)
"""

from datetime import datetime

TARIH_FORMATI = "%d.%m.%Y"
SAAT_FORMATI = "%H:%M"


class Randevu:
    """Temel sınıf: her randevuda bulunan ortak bilgiler ve durum işlemleri."""

    AKTIF = "aktif"
    TAMAMLANDI = "tamamlandı"
    IPTAL = "iptal"

    def __init__(self, randevu_id, musteri_adi, tarih, saat, durum=AKTIF):
        self.randevu_id = randevu_id
        self.musteri_adi = musteri_adi
        self.tarih = tarih  # "GG.AA.YYYY"
        self.saat = saat    # "SS:DD"
        self.durum = durum

    def aktif_mi(self):
        return self.durum == Randevu.AKTIF

    def tamamla(self):
        self.durum = Randevu.TAMAMLANDI

    def iptal_et(self):
        self.durum = Randevu.IPTAL

    def ayni_zaman_mi(self, tarih, saat):
        """Verilen tarih ve saat bu randevununkiyle aynı mı?"""
        return self.tarih == tarih and self.saat == saat

    def zaman(self):
        """Sıralama için datetime nesnesi döndürür."""
        return datetime.strptime(f"{self.tarih} {self.saat}",
                                 f"{TARIH_FORMATI} {SAAT_FORMATI}")

    def sozluge_cevir(self):
        """JSON'a yazmak için sözlüğe çevirir."""
        return {
            "randevu_id": self.randevu_id,
            "musteri_adi": self.musteri_adi,
            "tarih": self.tarih,
            "saat": self.saat,
            "durum": self.durum,
        }

    def __str__(self):
        return (f"#{self.randevu_id:<3} {self.tarih} {self.saat}  "
                f"{self.musteri_adi:<20} [{self.durum}]")


class HizmetRandevusu(Randevu):
    """Randevu sınıfını genişletir: hizmet türü, ücret ve maliyet bilgisi tutar."""

    def __init__(self, randevu_id, musteri_adi, tarih, saat,
                 hizmet, ucret, maliyet, durum=Randevu.AKTIF):
        super().__init__(randevu_id, musteri_adi, tarih, saat, durum)
        self.hizmet = hizmet
        self.ucret = ucret
        self.maliyet = maliyet

    def kar(self):
        """Bu hizmetten elde edilen kâr (ücret - maliyet)."""
        return self.ucret - self.maliyet

    def sozluge_cevir(self):
        veri = super().sozluge_cevir()
        veri.update({
            "hizmet": self.hizmet,
            "ucret": self.ucret,
            "maliyet": self.maliyet,
        })
        return veri

    @classmethod
    def sozlukten_olustur(cls, veri):
        """JSON'dan okunan sözlükten nesne üretir."""
        return cls(
            randevu_id=int(veri["randevu_id"]),
            musteri_adi=str(veri["musteri_adi"]),
            tarih=str(veri["tarih"]),
            saat=str(veri["saat"]),
            hizmet=str(veri["hizmet"]),
            ucret=float(veri["ucret"]),
            maliyet=float(veri["maliyet"]),
            durum=veri.get("durum", Randevu.AKTIF),
        )

    def __str__(self):
        return (f"#{self.randevu_id:<3} {self.tarih} {self.saat}  "
                f"{self.musteri_adi:<20} {self.hizmet:<22} "
                f"{self.ucret:>6.0f} TL  [{self.durum}]")
