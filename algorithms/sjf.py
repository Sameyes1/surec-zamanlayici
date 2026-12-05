"""
SJF (Shortest Job First - Non-Preemptive) Süreç Zamanlama Algoritması
---------------------------------------------------------------------
Hazırlayan: İbrahim Mahmut Doğan (<OKUL_NO>) - İşletim Sistemleri, Bilgisayar Mühendisliği
2. Kişi modülü. Entegrasyon (4. kişi) için sözleşme:

    sjf(processes) -> (results, gantt)

    processes : list[dict]  -> her eleman {"pid": str, "arrival": int, "burst": int}
    results   : list[dict]  -> her süreç için:
                  pid, arrival, burst, start, completion,
                  turnaround (tamamlanma - geliş), waiting (turnaround - burst)
    gantt     : list[tuple] -> (pid, başlangıç, bitiş)  ; CPU boşsa pid = "IDLE"
"""


def sjf(processes):
    # Doğrulama
    for p in processes:
        if p["burst"] <= 0:
            raise ValueError(f"{p['pid']}: burst süresi 0'dan büyük olmalı")
        if p["arrival"] < 0:
            raise ValueError(f"{p['pid']}: geliş zamanı negatif olamaz")

    if not processes:
        return [], []

    # Orijinal listeyi bozmamak için indeksleriyle birlikte kopyala
    # Eşitlik durumunda (tie-breaking): önce burst, sonra arrival, sonra giriş sırası (idx)
    remaining = [
        {
            "pid": p["pid"],
            "arrival": p["arrival"],
            "burst": p["burst"],
            "idx": i,
        }
        for i, p in enumerate(processes)
    ]

    time = 0
    results = []
    gantt = []

    while remaining:
        # Mevcut zamanda hazır (gelmiş) olan süreçleri filtrele
        ready = [p for p in remaining if p["arrival"] <= time]

        # CPU boşta bekliyorsa en erken gelecek sürece kadar zamanı ilerlet
        if not ready:
            next_arrival = min(p["arrival"] for p in remaining)
            gantt.append(("IDLE", time, next_arrival))
            time = next_arrival
            ready = [p for p in remaining if p["arrival"] <= time]

        # Hazır süreçler arasından en kısa burst süresine sahip olanı seç
        chosen = min(ready, key=lambda p: (p["burst"], p["arrival"], p["idx"]))
        remaining.remove(chosen)

        start = time
        completion = start + chosen["burst"]
        turnaround = completion - chosen["arrival"]
        waiting = turnaround - chosen["burst"]

        gantt.append((chosen["pid"], start, completion))
        results.append({
            "pid": chosen["pid"],
            "arrival": chosen["arrival"],
            "burst": chosen["burst"],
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
    # Test 1: Klasik ders örneği (hepsi t=0'da gelir - konvoy etkisini kırar)
    t1 = [
        {"pid": "P1", "arrival": 0, "burst": 24},
        {"pid": "P2", "arrival": 0, "burst": 3},
        {"pid": "P3", "arrival": 0, "burst": 3},
    ]
    r, _ = sjf(t1)
    assert [x["pid"] for x in r] == ["P2", "P3", "P1"]
    assert [x["waiting"] for x in r] == [0, 3, 6]
    assert [x["completion"] for x in r] == [3, 6, 30]
    assert averages(r)[0] == 3.0

    # Test 2: Farklı geliş zamanları
    t2 = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 8},
        {"pid": "P4", "arrival": 3, "burst": 6},
    ]
    r, _ = sjf(t2)
    assert [x["pid"] for x in r] == ["P1", "P2", "P4", "P3"]
    assert [x["completion"] for x in r] == [5, 8, 14, 22]
    assert [x["waiting"] for x in r] == [0, 4, 5, 12]

    # Test 3: CPU boşta kalma (IDLE) durumu
    t3 = [
        {"pid": "P1", "arrival": 2, "burst": 2},
        {"pid": "P2", "arrival": 10, "burst": 1},
    ]
    r, g = sjf(t3)
    assert g == [("IDLE", 0, 2), ("P1", 2, 4), ("IDLE", 4, 10), ("P2", 10, 11)]

    # Test 4: Eşit burst süresinde geliş zamanı / giriş sırası korunumu
    t4 = [
        {"pid": "P1", "arrival": 2, "burst": 4},
        {"pid": "P2", "arrival": 1, "burst": 4},
        {"pid": "P3", "arrival": 0, "burst": 5},
    ]
    r, _ = sjf(t4)
    assert [x["pid"] for x in r] == ["P3", "P2", "P1"]

    # Test 5: Hatalı giriş
    try:
        sjf([{"pid": "P1", "arrival": 0, "burst": 0}])
        assert False, "ValueError bekleniyordu"
    except ValueError:
        pass

    try:
        sjf([{"pid": "P1", "arrival": -1, "burst": 3}])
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
    sonuc, gantt = sjf(ornek)
    print_report(sonuc, gantt)