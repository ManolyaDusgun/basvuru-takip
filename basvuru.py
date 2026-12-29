"""Komut satırından iş başvurusu takip aracı."""
import json
from datetime import date
from pathlib import Path

DOSYA = Path(__file__).with_name("basvurular.json")
DURUMLAR = ["başvuruldu", "mülakat", "teklif", "ret"]


def yukle():
    """Kayıtları dosyadan okur; dosya yoksa boş liste döner."""
    if not DOSYA.exists():
        return []
    try:
        return json.loads(DOSYA.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        raise SystemExit(f"{DOSYA.name} bozuk. Dosyayı kontrol et.")


def kaydet(kayitlar):
    DOSYA.write_text(json.dumps(kayitlar, ensure_ascii=False, indent=2), encoding="utf-8")


def yazdir(kayitlar):
    if not kayitlar:
        print("Kayıt yok.")
    for k in kayitlar:
        print(f"[{k['id']}] {k['sirket']} | {k['pozisyon']} | {k['durum']} | {k['tarih']}")


def ekle(kayitlar):
    sirket = input("Şirket: ").strip()
    pozisyon = input("Pozisyon: ").strip()
    if not sirket or not pozisyon:
        print("Şirket ve pozisyon boş olamaz.")
        return
    yeni_id = max((k["id"] for k in kayitlar), default=0) + 1
    kayitlar.append({"id": yeni_id, "sirket": sirket, "pozisyon": pozisyon,
                     "durum": DURUMLAR[0], "tarih": date.today().isoformat()})
    kaydet(kayitlar)
    print(f"Eklendi (no: {yeni_id}).")


def ara(kayitlar):
    aranan = input("Şirket veya pozisyon: ").strip().casefold()
    yazdir([k for k in kayitlar
            if aranan in k["sirket"].casefold() or aranan in k["pozisyon"].casefold()])


def guncelle(kayitlar):
    try:
        no = int(input("Kayıt no: "))
        for i, durum in enumerate(DURUMLAR, 1):
            print(f"{i}) {durum}")
        secim = int(input("Yeni durum: "))
    except ValueError:
        print("Sayı girmelisin.")
        return
    if not 1 <= secim <= len(DURUMLAR):
        print("Geçersiz durum.")
        return
    for k in kayitlar:
        if k["id"] == no:
            k["durum"] = DURUMLAR[secim - 1]
            kaydet(kayitlar)
            print("Güncellendi.")
            return
    print("Kayıt bulunamadı.")


def main():
    islemler = {"1": ekle, "2": yazdir, "3": ara, "4": guncelle}
    kayitlar = yukle()
    while True:
        print("\n1) Ekle  2) Listele  3) Ara  4) Durum güncelle  0) Çıkış")
        secim = input("Seçim: ").strip()
        if secim == "0":
            break
        if secim in islemler:
            islemler[secim](kayitlar)
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()
