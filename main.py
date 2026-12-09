import json
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd


DOSYA_YOLU = Path(__file__).with_name("randevular.json")

HIZMETLER = {
    "Masaj": {"ucret": 1000, "maliyet": 400},
    "Cilt Bakimi": {"ucret": 800, "maliyet": 300},
    "Yoga": {"ucret": 500, "maliyet": 150},
    "Pilates": {"ucret": 600, "maliyet": 200},
    "Fizyoterapi": {"ucret": 1200, "maliyet": 600},
}


class Kayit:

    def __init__(self, kayit_id):
        self.id = int(kayit_id)


class Randevu(Kayit):

    def __init__(self, kayit_id, musteri, tarih, saat, hizmet,
                 ucret=None, durum="Bekliyor"):
        super().__init__(kayit_id)
        self.musteri = musteri
        self.tarih = tarih
        self.saat = saat
        self.hizmet = hizmet
        self.ucret = int(ucret if ucret is not None else HIZMETLER[hizmet]["ucret"])
        self.durum = durum

    def sozluk(self):
        return {
            "id": self.id,
            "musteri": self.musteri,
            "tarih": self.tarih,
            "saat": self.saat,
            "hizmet": self.hizmet,
            "ucret": self.ucret,
            "durum": self.durum,
        }


def randevulari_yukle():
    if not DOSYA_YOLU.exists():
        return []
    try:
        with DOSYA_YOLU.open("r", encoding="utf-8") as dosya:
            veriler = json.load(dosya)
        return [
            Randevu(
                veri["id"], veri["musteri"], veri["tarih"], veri["saat"],
                veri["hizmet"], veri["ucret"], veri["durum"]
            )
            for veri in veriler
        ]
    except (json.JSONDecodeError, TypeError, KeyError, ValueError) as hata:
        print(f"Uyarı: JSON dosyası okunamadı: {hata}")
        print("Program boş listeyle başlatıldı. Dosyanın yedeğini kontrol edin.")
        return []


def randevulari_kaydet(randevular):
    with DOSYA_YOLU.open("w", encoding="utf-8") as dosya:
        json.dump([r.sozluk() for r in randevular], dosya,
                  ensure_ascii=False, indent=4)


def tarih_saat_dogrula(tarih, saat):
    try:
        datetime.strptime(tarih, "%d.%m.%Y")
        datetime.strptime(saat, "%H:%M")
        return True
    except ValueError:
        print("Hatalı tarih veya saat! Tarih GG.AA.YYYY, saat SS:DD biçiminde olmalı.")
        return False


def randevu_ekle(randevular):
    print("\n--- Randevu Ekle ---")
    musteri = input("Müşteri adı: ").strip()
    if not musteri:
        print("Müşteri adı boş bırakılamaz.")
        return

    tarih = input("Tarih (GG.AA.YYYY): ").strip()
    saat = input("Saat (SS:DD): ").strip()
    if not tarih_saat_dogrula(tarih, saat):
        return

    print("Hizmetler:")
    for ad, bilgi in HIZMETLER.items():
        print(f"- {ad}: {bilgi['ucret']} TL")
    hizmet = input("Hizmet adı: ").strip().title()
    if hizmet not in HIZMETLER:
        print("Listede olmayan bir hizmet seçtiniz.")
        return

    cakisma = any(
        r.tarih == tarih and r.saat == saat and r.durum == "Bekliyor"
        for r in randevular
    )
    if cakisma:
        print("Bu gün ve saatte aktif bir randevu zaten var. Başka saat seçin.")
        return

    yeni_id = max((r.id for r in randevular), default=0) + 1
    randevular.append(Randevu(yeni_id, musteri, tarih, saat, hizmet))
    randevulari_kaydet(randevular)
    print(f"Randevu eklendi. Randevu numarası: {yeni_id}")


def randevulari_listele(randevular):
    print("\n--- Randevu Listesi ---")
    if not randevular:
        print("Kayıtlı randevu bulunmuyor.")
        return
    for r in sorted(randevular, key=lambda x: (x.tarih, x.saat, x.id)):
        print(f"No:{r.id} | {r.musteri} | {r.tarih} {r.saat} | "
              f"{r.hizmet} | {r.ucret} TL | {r.durum}")


def randevu_ara(randevular):
    aranan = input("Aranacak müşteri adı: ").strip().casefold()
    if not aranan:
        print("Arama alanı boş bırakılamaz.")
        return
    bulunanlar = [r for r in randevular if aranan in r.musteri.casefold()]
    if not bulunanlar:
        print("Bu isimle eşleşen randevu bulunamadı.")
        return
    for r in bulunanlar:
        print(f"No:{r.id} | {r.musteri} | {r.tarih} {r.saat} | "
              f"{r.hizmet} | {r.ucret} TL | {r.durum}")


def randevu_sec(randevular, islem):
    try:
        secilen_id = int(input("Randevu numarası: "))
    except ValueError:
        print("Lütfen sayısal bir randevu numarası girin.")
        return None
    randevu = next((r for r in randevular if r.id == secilen_id), None)
    if randevu is None:
        print("Bu numarayla kayıtlı randevu bulunamadı.")
        return None
    if randevu.durum != "Bekliyor":
        print(f"Bu randevu {randevu.durum.lower()} durumunda olduğu için {islem} yapılamaz.")
        return None
    return randevu


def randevu_iptal(randevular):
    print("\n--- Randevu İptal ---")
    r = randevu_sec(randevular, "iptal")
    if r:
        r.durum = "İptal"
        randevulari_kaydet(randevular)
        print("Randevu iptal edildi.")


def randevu_tamamla(randevular):
    print("\n--- Randevu Tamamla ---")
    r = randevu_sec(randevular, "tamamlama")
    if r:
        r.durum = "Tamamlandı"
        randevulari_kaydet(randevular)
        print("Randevu tamamlandı olarak işaretlendi.")


def gelir_kar_hesapla(randevular):
    print("\n--- Gelir / Kâr Raporu ---")
    tamamlanan = [r for r in randevular if r.durum == "Tamamlandı"]
    if not tamamlanan:
        print("Gelir ve kâr hesabı için tamamlanmış randevu bulunmuyor.")
        return

    gelir = sum(r.ucret for r in tamamlanan)
    maliyet = sum(HIZMETLER[r.hizmet]["maliyet"] for r in tamamlanan)
    kar = gelir - maliyet
    kar_yuzdesi = (kar / gelir * 100) if gelir else 0

    ortalama_ucret = float(np.mean([r.ucret for r in tamamlanan]))

    print(f"Tamamlanan randevu sayısı: {len(tamamlanan)}")
    print(f"Toplam gelir: {gelir:.2f} TL")
    print(f"Toplam maliyet: {maliyet:.2f} TL")
    print(f"Toplam kâr: {kar:.2f} TL")
    print(f"Kâr yüzdesi: %{kar_yuzdesi:.2f}")
    print(f"Ortalama hizmet ücreti (NumPy): {ortalama_ucret:.2f} TL")

    satirlar = []
    for r in tamamlanan:
        hizmet_maliyeti = HIZMETLER[r.hizmet]["maliyet"]
        satirlar.append({
            "Hizmet": r.hizmet,
            "Gelir (TL)": r.ucret,
            "Kâr (TL)": r.ucret - hizmet_maliyeti,
        })
    tablo = pd.DataFrame(satirlar)
    rapor = tablo.groupby("Hizmet").agg(
        Tamamlanan_Randevu=("Hizmet", "count"),
        Gelir_TL=("Gelir (TL)", "sum"),
        Kar_TL=("Kâr (TL)", "sum"),
    )
    print("\nHizmet türlerine göre rapor (Pandas):")
    print(rapor.to_string())


def menu():
    randevular = randevulari_yukle()
    while True:
        print("\n========== SAĞLIKLI YAŞAM KOMPLEKSİ ==========")
        print("1- Randevu Ekle")
        print("2- Randevuları Listele")
        print("3- Randevu Ara")
        print("4- Randevu İptal Et")
        print("5- Randevu Tamamla")
        print("6- Gelir / Kâr Hesapla")
        print("0- Çıkış")
        secim = input("Seçiminiz: ").strip()

        try:
            if secim == "1":
                randevu_ekle(randevular)
            elif secim == "2":
                randevulari_listele(randevular)
            elif secim == "3":
                randevu_ara(randevular)
            elif secim == "4":
                randevu_iptal(randevular)
            elif secim == "5":
                randevu_tamamla(randevular)
            elif secim == "6":
                gelir_kar_hesapla(randevular)
            elif secim == "0":
                randevulari_kaydet(randevular)
                print("Programdan çıkılıyor. Görüşmek üzere!")
                break
            else:
                print("Geçersiz seçim. Menüden 0-6 arasında bir seçenek girin.")
        except (OSError, KeyError, ValueError) as hata:
            print(f"İşlem sırasında bir hata oluştu: {hata}")


if __name__ == "__main__":
    menu()
