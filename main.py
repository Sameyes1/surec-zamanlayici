from algorithms.fifo import fifo
from algorithms.sjf import sjf
from algorithms.round_robin import round_robin


def surecleri_al():
    processes = []

    while True:
        try:
            adet = int(input("Kac surec gireceksiniz? "))
            if adet > 0:
                break
            print("Surec sayisi en az 1 olmalidir.")
        except ValueError:
            print("Lutfen gecerli bir tam sayi girin.")

    for i in range(1, adet + 1):
        print(f"\nP{i} sureci")

        while True:
            try:
                arrival = int(input("Gelis zamani: "))
                if arrival >= 0:
                    break
                print("Gelis zamani negatif olamaz.")
            except ValueError:
                print("Lutfen tam sayi girin.")

        while True:
            try:
                burst = int(input("CPU calisma suresi: "))
                if burst > 0:
                    break
                print("Calisma suresi sifirdan buyuk olmalidir.")
            except ValueError:
                print("Lutfen tam sayi girin.")

        processes.append({
            "pid": f"P{i}",
            "arrival": arrival,
            "burst": burst
        })

    return processes


def tablo_goster(results):
    if not results:
        print("\nGosterilecek sonuc bulunamadi.")
        return

    print("\n" + "=" * 76)
    print("SUREC SONUC TABLOSU")
    print("=" * 76)

    print(
        f"{'PID':<8}"
        f"{'Gelis':<10}"
        f"{'Burst':<10}"
        f"{'Baslama':<10}"
        f"{'Bitis':<10}"
        f"{'Bekleme':<10}"
        f"{'Tamamlanma':<12}"
    )

    print("-" * 76)

    for r in results:
        print(
            f"{r['pid']:<8}"
            f"{r['arrival']:<10}"
            f"{r['burst']:<10}"
            f"{r['start']:<10}"
            f"{r['completion']:<10}"
            f"{r['waiting']:<10}"
            f"{r['turnaround']:<12}"
        )

    avg_waiting = sum(r["waiting"] for r in results) / len(results)
    avg_turnaround = sum(r["turnaround"] for r in results) / len(results)

    print("-" * 76)
    print(f"Ortalama bekleme suresi: {avg_waiting:.2f}")
    print(f"Ortalama tamamlanma suresi: {avg_turnaround:.2f}")
    print("=" * 76)


def gantt_goster(gantt):
    if not gantt:
        print("\nGantt semasi olusturulamadi.")
        return

    print("\n" + "=" * 60)
    print("GANTT SEMASI")
    print("=" * 60)

    ust = ""
    alt = ""

    for pid, start, end in gantt:
        genislik = max(len(str(pid)) + 2, 7)
        ust += "+" + "-" * genislik
        alt += f"|{str(pid):^{genislik}}"

    ust += "+"

    print(ust)
    print(alt + "|")
    print(ust)

    zaman = str(gantt[0][1])

    for pid, start, end in gantt:
        genislik = max(len(str(pid)) + 2, 7)
        bosluk = genislik + 1 - len(str(end))
        zaman += " " * bosluk + str(end)

    print(zaman)
    print("=" * 60)

    print("\nZaman araliklari:")
    for pid, start, end in gantt:
        print(f"{start} - {end}: {pid}")


def quantum_al():
    while True:
        try:
            quantum = int(input("Quantum (zaman dilimi) degerini girin: "))
            if quantum > 0:
                return quantum
            print("Quantum sifirdan buyuk olmalidir.")
        except ValueError:
            print("Lutfen gecerli bir tam sayi girin.")


def sonuclari_goster(algoritma_adi, sonuc):
    results, gantt = sonuc

    print(f"\n\n######## {algoritma_adi} ########")
    tablo_goster(results)
    gantt_goster(gantt)


def algoritma_calistir(secim, processes):
    if secim == "1":
        sonuc = fifo(processes)
        sonuclari_goster("FIFO (FCFS)", sonuc)

    elif secim == "2":
        sonuc = sjf(processes)
        sonuclari_goster("SJF", sonuc)

    elif secim == "3":
        quantum = quantum_al()
        sonuc = round_robin(processes, quantum)
        sonuclari_goster("ROUND ROBIN", sonuc)


def karsilastir(processes):
    quantum = quantum_al()

    sonuclari = [
        ("FIFO (FCFS)", fifo(processes)),
        ("SJF", sjf(processes)),
        ("ROUND ROBIN", round_robin(processes, quantum))
    ]

    print("\n" + "=" * 65)
    print("ALGORITMA KARSILASTIRMASI")
    print("=" * 65)
    print(f"{'Algoritma':<22}{'Ort. Bekleme':<20}{'Ort. Tamamlanma':<20}")
    print("-" * 65)

    for ad, (results, gantt) in sonuclari:
        ort_bekleme = sum(r["waiting"] for r in results) / len(results)
        ort_tamamlanma = sum(r["turnaround"] for r in results) / len(results)

        print(f"{ad:<22}{ort_bekleme:<20.2f}{ort_tamamlanma:<20.2f}")

    print("=" * 65)

    for ad, sonuc in sonuclari:
        sonuclari_goster(ad, sonuc)


def main():
    print("\n" + "=" * 50)
    print("       BASIT SUREC ZAMANLAYICI")
    print("=" * 50)

    while True:
        print("\nALGORITMA MENUSU")
        print("1 - FIFO (FCFS)")
        print("2 - SJF")
        print("3 - Round Robin")
        print("4 - Tum algoritmalari karsilastir")
        print("0 - Cikis")

        secim = input("\nSeciminiz: ").strip()

        if secim == "0":
            print("Programdan cikiliyor.")
            break

        elif secim in ("1", "2", "3", "4"):
            try:
                processes = surecleri_al()

                if secim == "4":
                    karsilastir(processes)
                else:
                    algoritma_calistir(secim, processes)

            except ValueError as hata:
                print(f"\nGiris veya algoritma hatasi: {hata}")

            except Exception as hata:
                print(f"\nBeklenmeyen bir hata olustu: {hata}")

        else:
            print("Gecersiz secim! Tekrar deneyin.")


if __name__ == "__main__":
    main()
