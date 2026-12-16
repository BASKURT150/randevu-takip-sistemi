"""Randevuları JSON dosyasına kaydeder ve dosyadan okur."""

import json
import os

from modeller import HizmetRandevusu

DOSYA_YOLU = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "randevular.json")


def kaydet(randevular, dosya_yolu=DOSYA_YOLU):
    """Tüm randevuları JSON dosyasına yazar. Başarılıysa True döner."""
    try:
        with open(dosya_yolu, "w", encoding="utf-8") as dosya:
            json.dump([r.sozluge_cevir() for r in randevular],
                      dosya, ensure_ascii=False, indent=2)
        return True
    except OSError as hata:
        print(f"[!] Dosyaya kaydedilemedi: {hata}")
        return False


def yukle(dosya_yolu=DOSYA_YOLU):
    """JSON dosyasından randevuları okur. Dosya yoksa veya bozuksa boş liste döner."""
    if not os.path.exists(dosya_yolu):
        return []
    try:
        with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            veriler = json.load(dosya)
        return [HizmetRandevusu.sozlukten_olustur(v) for v in veriler]
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as hata:
        print(f"[!] Kayıt dosyası okunamadı ({hata}).")
        yedek = dosya_yolu + ".bozuk"
        try:
            os.replace(dosya_yolu, yedek)
            print(f"[!] Bozuk dosya '{os.path.basename(yedek)}' adıyla saklandı, "
                  "boş kayıtla devam ediliyor.")
        except OSError:
            pass
        return []
    except OSError as hata:
        print(f"[!] Dosya açılamadı: {hata}")
        return []
