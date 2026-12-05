from algorithms.fifo import fifo


def surecleri_al():
    processes = []

    adet = int(input("Kaç süreç gireceksiniz? "))

    for i in range(1, adet + 1):
        print(f"\nP{i} süreci")

        arrival = int(input("Geliş zamanı: "))
        burst = int(input("CPU çalışma süresi: "))

        processes.append({
            "pid": f"P{i}",
            "arrival": arrival,
            "burst": burst
        })

    return processes


def tablo_goster(results):
    print("\n========== SONUÇ TABLOSU ==========")
    print("PID | Geliş | Burst | Başlama | Bitiş | Bekleme | Tamamlanma")

    for r in results:
        print(
            f"{r['pid']:3} | "
            f"{r['arrival']:5} | "
            f"{r['burst']:5} | "
            f"{r['start']:7} | "
            f"{r['completion']:5} | "
            f"{r['waiting']:7} | "
            f"{r['turnaround']:11}"
        )

    avg_waiting = sum(r["waiting"] for r in results) / len(results)
    avg_turnaround = sum(r["turnaround"] for r in results) / len(results)

    print("\nOrtalama bekleme:", round(avg_waiting, 2))
    print("Ortalama tamamlanma:", round(avg_turnaround, 2))


def gantt_goster(gantt):
    print("\n========== GANTT ŞEMASI ==========")

    for pid, start, end in gantt:
        print(f"| {pid} ({start}-{end}) ", end="")

    print("|")


def main():
    print("===================================")
    print("       BASİT SÜREÇ ZAMANLAYICI")
    print("===================================")

    print("\n1 - FIFO (FCFS)")

    secim = input("\nAlgoritma seçiniz: ")

    if secim == "1":
        processes = surecleri_al()

        results, gantt = fifo(processes)

        tablo_goster(results)
        gantt_goster(gantt)

    else:
        print("Geçersiz seçim!")


if __name__ == "__main__":
    main()
