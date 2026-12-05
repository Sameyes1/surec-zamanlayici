"""
Round Robin (RR - Preemptive) Süreç Zamanlama Algoritması
------------------------------------------------------------
Hazırlayan: Mustafa Doğan Özdin 1240606054 - İşletim Sistemleri, Bilgisayar Mühendisliği
3. Kişi modülü. Entegrasyon (4. kişi) için sözleşme:

    round_robin(processes, quantum=2) -> (results, gantt)

    processes : list[dict]  -> her eleman {"pid": str, "arrival": int, "burst": int}
    quantum   : int         -> zaman kuantumu (0'dan büyük tam sayı)
    results   : list[dict]  -> her süreç için:
                  pid, arrival, burst, start, completion,
                  turnaround (tamamlanma - geliş), waiting (turnaround - burst)
    gantt     : list[tuple] -> (pid, başlangıç, bitiş)  ; CPU boşsa pid = "IDLE"
"""

from collections import deque


def round_robin(processes, quantum=2):
    # Doğrulama
    if quantum <= 0:
        raise ValueError("quantum değeri 0'dan büyük olmalı")

    for p in processes:
        if p["burst"] <= 0:
            raise ValueError(f"{p['pid']}: burst süresi 0'dan büyük olmalı")
        if p["arrival"] < 0:
            raise ValueError(f"{p['pid']}: geliş zamanı negatif olamaz")

    if not processes:
        return [], []

    # Geliş zamanına göre (eşitlikte giriş sırasını koruyarak) sırala
    indexed = [
        {
            "pid": p["pid"],
            "arrival": p["arrival"],
            "burst": p["burst"],
            "remaining": p["burst"],
            "start": None,
            "idx": i,
        }
        for i, p in enumerate(processes)
    ]
    by_arrival = sorted(indexed, key=lambda x: (x["arrival"], x["idx"]))

    ready = deque()
    arrived_ptr = 0
    n = len(by_arrival)
    completed_count = 0
    time = 0
    gantt = []
    completed_map = {}

    def enqueue_arrivals(current_time):
        nonlocal arrived_ptr
        while arrived_ptr < n and by_arrival[arrived_ptr]["arrival"] <= current_time:
            ready.append(by_arrival[arrived_ptr])
            arrived_ptr += 1

    enqueue_arrivals(time)

    while completed_count < n:
        # Hazır kuyruk boşsa sıradaki sürecin geliş zamanına atla
        if not ready:
            next_arrival = by_arrival[arrived_ptr]["arrival"]
            if time < next_arrival:
                gantt.append(("IDLE", time, next_arrival))
                time = next_arrival
            enqueue_arrivals(time)
            continue

        proc = ready.popleft()
        if proc["start"] is None:
            proc["start"] = time

        run_time = min(quantum, proc["remaining"])
        start_slice = time
        time += run_time
        proc["remaining"] -= run_time
        gantt.append((proc["pid"], start_slice, time))

        # Bu dilim içinde yeni gelen süreçleri mevcut süreç kuyruğa dönmeden ekle
        enqueue_arrivals(time)

        if proc["remaining"] == 0:
            completion = time
            turnaround = completion - proc["arrival"]
            waiting = turnaround - proc["burst"]
            completed_map[proc["pid"]] = {
                "pid": proc["pid"],
                "arrival": proc["arrival"],
                "burst": proc["burst"],
                "start": proc["start"],
                "completion": completion,
                "turnaround": turnaround,
                "waiting": waiting,
            }
            completed_count += 1
        else:
            ready.append(proc)

    # Orijinal giriş sırasına göre sonuçları döndür
    results = [completed_map[p["pid"]] for p in processes]
    return results, gantt


def averages(results):
    n = len(results)
    if n == 0:
        return 0.0, 0.0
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
    # Test 1: Standart RR örneği (quantum=4)
    t1 = [
        {"pid": "P1", "arrival": 0, "burst": 24},
        {"pid": "P2", "arrival": 0, "burst": 3},
        {"pid": "P3", "arrival": 0, "burst": 3},
    ]
    r, g = round_robin(t1, quantum=4)
    assert g == [
        ("P1", 0, 4),
        ("P2", 4, 7),
        ("P3", 7, 10),
        ("P1", 10, 14),
        ("P1", 14, 18),
        ("P1", 18, 22),
        ("P1", 22, 26),
        ("P1", 26, 30),
    ]
    r_by_pid = {x["pid"]: x for x in r}
    assert r_by_pid["P1"]["completion"] == 30 and r_by_pid["P1"]["waiting"] == 6
    assert r_by_pid["P2"]["completion"] == 7 and r_by_pid["P2"]["waiting"] == 4
    assert r_by_pid["P3"]["completion"] == 10 and r_by_pid["P3"]["waiting"] == 7

    # Test 2: Farklı geliş zamanları ve kuantumdan kısa burst (quantum=2)
    t2 = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 8},
        {"pid": "P4", "arrival": 3, "burst": 6},
    ]
    r2, g2 = round_robin(t2, quantum=2)
    assert len(r2) == 4
    assert g2[-1][2] == 22

    # Test 3: CPU boşta kalma (IDLE) durumu
    t3 = [
        {"pid": "P1", "arrival": 2, "burst": 3},
        {"pid": "P2", "arrival": 8, "burst": 2},
    ]
    _, g3 = round_robin(t3, quantum=2)
    assert g3 == [
        ("IDLE", 0, 2),
        ("P1", 2, 4),
        ("P1", 4, 5),
        ("IDLE", 5, 8),
        ("P2", 8, 10),
    ]

    # Test 4: Hatalı girişler
    for bad_q in (0, -1):
        try:
            round_robin([{"pid": "P1", "arrival": 0, "burst": 2}], quantum=bad_q)
            assert False, "ValueError bekleniyordu"
        except ValueError:
            pass

    try:
        round_robin([{"pid": "P1", "arrival": 0, "burst": 0}], quantum=2)
        assert False, "ValueError bekleniyordu"
    except ValueError:
        pass

    try:
        round_robin([{"pid": "P1", "arrival": -2, "burst": 4}], quantum=2)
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
    sonuc, gantt = round_robin(ornek, quantum=2)
    print_report(sonuc, gantt)