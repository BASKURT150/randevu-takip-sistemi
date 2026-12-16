"""NumPy ve Pandas ile gelir / kâr raporları."""

import numpy as np
import pandas as pd

from modeller import Randevu


def tamamlananlari_getir(randevular):
    return [r for r in randevular if r.durum == Randevu.TAMAMLANDI]


def gelir_ozeti(randevular):
    """Tamamlanan hizmetlerin toplam gelir, kâr, kâr yüzdesi ve ortalama ücretini
    NumPy ile hesaplar. Tamamlanan randevu yoksa None döner."""
    tamamlanan = tamamlananlari_getir(randevular)
    if not tamamlanan:
        return None

    ucretler = np.array([r.ucret for r in tamamlanan], dtype=float)
    karlar = np.array([r.kar() for r in tamamlanan], dtype=float)

    toplam_gelir = float(np.sum(ucretler))
    toplam_kar = float(np.sum(karlar))
    return {
        "adet": len(tamamlanan),
        "toplam_gelir": toplam_gelir,
        "toplam_kar": toplam_kar,
        # Kâr yüzdesi = toplam kâr / toplam gelir * 100
        "kar_yuzdesi": toplam_kar / toplam_gelir * 100 if toplam_gelir else 0.0,
        "ortalama_ucret": float(np.mean(ucretler)),
    }


def hizmet_tablosu(randevular):
    """Hizmet türüne göre tamamlanan randevu sayısı, gelir ve kâr (Pandas).
    Tamamlanan randevu yoksa None döner."""
    tamamlanan = tamamlananlari_getir(randevular)
    if not tamamlanan:
        return None

    df = pd.DataFrame([
        {"Hizmet": r.hizmet, "Gelir": r.ucret, "Kar": r.kar()}
        for r in tamamlanan
    ])
    tablo = (
        df.groupby("Hizmet")
          .agg(Tamamlanan=("Hizmet", "count"),
               Gelir=("Gelir", "sum"),
               Kar=("Kar", "sum"))
          .sort_values("Gelir", ascending=False)
          .reset_index()
    )
    tablo = tablo.rename(columns={"Tamamlanan": "Tamamlanan Adet",
                                  "Gelir": "Gelir (TL)",
                                  "Kar": "Kâr (TL)"})
    return tablo
