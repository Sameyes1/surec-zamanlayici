"""
FIFO (FCFS) Canlı Demo
----------------------
Kullanıcıdan süreç bilgilerini alır, FIFO algoritmasını çalıştırır
ve sonuç tablosunu + Gantt şemasını gösterir.

Çalıştırma (proje kök klasöründen):
    python fifo_demo.py

Hazırlayan: Ada Uzunpınar (1240606063) - İşletim Sistemleri, Bilgisayar Mühendisliği
"""

from algorithms.fifo import fifo, print_report


def tam_sayi_oku(mesaj, minimum):
    """Kullanıcıdan geçerli bir tam sayı alana kadar tekrar sorar."""
    while True:
        deger = input(mesaj).strip()
        try:
            sayi = int(deger)
        except ValueError:
            print("  Hata: Lütfen tam sayı girin.")
            continue
        if sayi < minimum:
            print(f"  Hata: Değer en az {minimum} olmalı.")
            continue
        return sayi


def surecleri_oku():
    adet = tam_sayi_oku("Kaç süreç girilecek? ", 1)
    surecler = []
    for i in range(1, adet + 1):
        print(f"\n--- P{i} ---")
        arrival = tam_sayi_oku("  Geliş zamanı (arrival): ", 0)
        burst = tam_sayi_oku("  CPU süresi (burst)    : ", 1)
        surecler.append({"pid": f"P{i}", "arrival": arrival, "burst": burst})
    return surecler


def ornek_veri():
    return [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 8},
        {"pid": "P4", "arrival": 3, "burst": 6},
    ]


def main():
    print("=== FIFO (FCFS) Süreç Zamanlama Demosu ===\n")
    print("1) Süreçleri kendim gireyim")
    print("2) Örnek veriyi kullan")
    secim = ""
    while secim not in ("1", "2"):
        secim = input("Seçiminiz (1/2): ").strip()

    surecler = surecleri_oku() if secim == "1" else ornek_veri()

    print("\nGirilen süreçler:")
    for p in surecler:
        print(f"  {p['pid']}: geliş={p['arrival']}, burst={p['burst']}")

    print("\n=== FIFO SONUCU ===\n")
    sonuclar, gantt = fifo(surecler)
    print_report(sonuclar, gantt)


if __name__ == "__main__":
    main()
