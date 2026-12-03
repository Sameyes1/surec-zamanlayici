"""
FIFO (FCFS - First Come First Served) Süreç Zamanlama Algoritması
-----------------------------------------------------------------
Hazırlayan: Ada Uzunpınar (1240606063) - İşletim Sistemleri, Bilgisayar Mühendisliği
1. Kişi modülü. Entegrasyon (4. kişi) için sözleşme:

    fifo(processes) -> (results, gantt)

    processes : list[dict]  -> her eleman {"pid": str, "arrival": int, "burst": int}
    results   : list[dict]  -> her süreç için:
                  pid, arrival, burst, start, completion,
                  turnaround (tamamlanma - geliş), waiting (turnaround - burst)
    gantt     : list[tuple] -> (pid, başlangıç, bitiş)  ; CPU boşsa pid = "IDLE"

Diğer algoritmalar (SJF, Round Robin) da AYNI giriş/çıkış biçimini kullanmalı.
"""


def fifo(processes):
    # Doğrulama (4. kişinin hata kontrolü için de faydalı)
    for p in processes:
        if p["burst"] <= 0:
            raise ValueError(f"{p['pid']}: burst süresi 0'dan büyük olmalı")
        if p["arrival"] < 0:
            raise ValueError(f"{p['pid']}: geliş zamanı negatif olamaz")

    # Geliş zamanına göre sırala (eşitlikte girilme sırası korunur; sorted kararlıdır)
    queue = sorted(processes, key=lambda p: p["arrival"])

    time = 0
    results = []
    gantt = []

    for p in queue:
        # CPU boşta bekliyorsa süreç gelene kadar zamanı ilerlet
        if time < p["arrival"]:
            gantt.append(("IDLE", time, p["arrival"]))
            time = p["arrival"]

        start = time
        completion = start + p["burst"]
        turnaround = completion - p["arrival"]
        waiting = turnaround - p["burst"]

        gantt.append((p["pid"], start, completion))
        results.append({
            "pid": p["pid"],
            "arrival": p["arrival"],
            "burst": p["burst"],
            "start": start,
            "completion": completion,
            "turnaround": turnaround,
            "waiting": waiting,
        })
        time = completion

    return results, gantt


def averages(results):
    n = len(results)
    return (
        sum(r["waiting"] for r in results) / n,
        sum(r["turnaround"] for r in results) / n,
    )


def print_report(results, gantt):
    print(f"{'PID':<6}{'Geliş':<8}{'Burst':<8}{'Başlama':<9}{'Bitiş':<8}{'Tamamlanma':<12}{'Bekleme':<8}")
    for r in results:
        print(f"{r['pid']:<6}{r['arrival']:<8}{r['burst']:<8}{r['start']:<9}"
              f"{r['completion']:<8}{r['turnaround']:<12}{r['waiting']:<8}")
    avg_w, avg_t = averages(results)
    print(f"\nOrtalama bekleme süresi    : {avg_w:.2f}")
    print(f"Ortalama tamamlanma süresi : {avg_t:.2f}")

    # Basit metin tabanlı Gantt şeması
    print("\nGantt:")
    bar, times = "", ""
    for pid, start, end in gantt:
        # Her hücre, hem süreç adına hem de zaman değerinin hanesine yetecek genişlikte
        width = max(len(pid) + 4, len(str(start)) + 2)
        bar += "|" + pid.center(width - 1)
        times += str(start).ljust(width)
    bar += "|"
    times += str(gantt[-1][2])
    print(bar)
    print(times)

# ---------------------------------------------------------------
# Testler
# ---------------------------------------------------------------
def run_tests():
    # Test 1: Klasik ders örneği (hepsi t=0'da gelir)
    t1 = [
        {"pid": "P1", "arrival": 0, "burst": 24},
        {"pid": "P2", "arrival": 0, "burst": 3},
        {"pid": "P3", "arrival": 0, "burst": 3},
    ]
    r, _ = fifo(t1)
    assert [x["waiting"] for x in r] == [0, 24, 27]
    assert [x["completion"] for x in r] == [24, 27, 30]
    assert averages(r)[0] == 17.0

    # Test 2: Farklı geliş zamanları
    t2 = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 8},
        {"pid": "P4", "arrival": 3, "burst": 6},
    ]
    r, _ = fifo(t2)
    assert [x["completion"] for x in r] == [5, 8, 16, 22]
    assert [x["waiting"] for x in r] == [0, 4, 6, 13]

    # Test 3: CPU boşta kalma (IDLE) durumu
    t3 = [
        {"pid": "P1", "arrival": 2, "burst": 2},
        {"pid": "P2", "arrival": 10, "burst": 1},
    ]
    r, g = fifo(t3)
    assert g == [("IDLE", 0, 2), ("P1", 2, 4), ("IDLE", 4, 10), ("P2", 10, 11)]

    # Test 4: Girişler sırasız verilirse
    t4 = [
        {"pid": "P2", "arrival": 4, "burst": 2},
        {"pid": "P1", "arrival": 0, "burst": 3},
    ]
    r, _ = fifo(t4)
    assert [x["pid"] for x in r] == ["P1", "P2"]

    # Test 5: Hatalı giriş
    try:
        fifo([{"pid": "P1", "arrival": 0, "burst": 0}])
        assert False, "ValueError bekleniyordu"
    except ValueError:
        pass

    print("Tüm testler başarılı.\n")


if __name__ == "__main__":
    run_tests()

    ornek = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 8},
        {"pid": "P4", "arrival": 3, "burst": 6},
    ]
    sonuc, gantt = fifo(ornek)
    print_report(sonuc, gantt)
