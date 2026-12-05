# Basit Süreç Zamanlayıcı (Process Scheduler)

**Ders:** İşletim Sistemleri · **Bölüm:** Bilgisayar Mühendisliği

İşletim Sistemleri dersi grup ödevi. Bu proje; **FIFO (FCFS)**, **Shortest Job First (SJF)** ve **Round Robin** algoritmalarını kullanarak süreçleri zamanlar, sonuçları tablo ve Gantt şeması olarak gösterir.

**Dil:** Python 3

## Ekip ve Görev Dağılımı

| Kişi | Ad Soyad / Okul No | Görev | Dosya | Durum |
|------|--------------------|-------|-------|-------|
| 1. Kişi | Ada Uzunpınar / 1240606063 | FIFO (FCFS) algoritması | `algorithms/fifo.py` | ✅ Tamamlandı |
| 2. Kişi | İbrahim Mahmut Doğan / 1240606009 | Shortest Job First (SJF) | `algorithms/sjf.py` | ✅ Tamamlandı |
| 3. Kişi | Mustafa Doğan Özdin / 1240606054  | Round Robin | `algorithms/round_robin.py` | ✅ Tamamlandı |
| 4. Kişi | Can Şahinkayası / 1240606038 | Arayüz, Gantt şeması, entegrasyon | `main.py` | ✅ Tamamlandı |

## Klasör Yapısı

```
process-scheduler/
├── README.md
├── .gitignore
├── main.py                  # 4. kişi: arayüz + entegrasyon
├── fifo_demo.py             # 1. kişi: FIFO için canlı demo
├── algorithms/
│   ├── __init__.py
│   ├── fifo.py
│   ├── sjf.py               # 2. kişi
│   └── round_robin.py       # 3. kişi
└── report/
    ├── fifo.md
    ├── sjf.md
    ├── round_robin.md
    └── images/              # rapor görselleri (test ekran görüntüleri)
```

## Veri Sözleşmesi (ÖNEMLİ – tüm algoritmalar uymalı)

Entegrasyonun sorunsuz olması için her algoritma aynı giriş ve çıkış biçimini kullanır.

**Giriş:** süreç listesi

```python
processes = [
    {"pid": "P1", "arrival": 0, "burst": 5},
    {"pid": "P2", "arrival": 1, "burst": 3},
]
```

**Çıkış:** `(results, gantt)` demeti

```python
results = [
    {"pid": "P1", "arrival": 0, "burst": 5,
     "start": 0, "completion": 5, "turnaround": 5, "waiting": 0},
    ...
]
gantt = [("P1", 0, 5), ("P2", 5, 8)]   # (pid, başlangıç, bitiş); CPU boşsa pid = "IDLE"
```

| Alan | Anlamı |
|------|--------|
| `arrival` | Geliş zamanı |
| `burst` | CPU çalışma süresi |
| `start` | İlk çalışmaya başladığı an |
| `completion` | Bitiş zamanı |
| `turnaround` | Tamamlanma süresi = completion − arrival |
| `waiting` | Bekleme süresi = turnaround − burst |

**Fonksiyon imzaları:**

```python
fifo(processes)                      -> (results, gantt)
sjf(processes)                       -> (results, gantt)
round_robin(processes, quantum)      -> (results, gantt)
```

**Notlar**
- Round Robin'de bir süreç Gantt'ta birden fazla parçaya bölünebilir (ör. `("P1", 0, 2)`, `("P1", 6, 8)`); liste biçimi aynı kalır.
- Geçersiz girişte (`burst <= 0`, negatif `arrival`) `ValueError` fırlatılmalıdır.
- Her algoritma dosyasında, `fifo.py` gibi, `if __name__ == "__main__":` altında kendi testleri bulunmalıdır.

## Çalıştırma

Her algoritmanın kendi testlerini çalıştırmak için (proje kök dizininden):

```bash
python algorithms/fifo.py
python algorithms/sjf.py
python algorithms/round_robin.py
```

FIFO canlı demosu (süreç bilgilerini kullanıcıdan alır):

```bash
python fifo_demo.py
```

Ana program (4. kişi tamamlayınca):

```bash
python main.py
```

## Git İş Akışı

1. Herkes kendi dalında çalışır:
   ```bash
   git checkout -b sjf          # veya round-robin, arayuz
   ```
2. Değişiklikler commit'lenir ve push edilir:
   ```bash
   git add .
   git commit -m "SJF algoritması eklendi"
   git push origin sjf
   ```
3. GitHub'da **Pull Request** açılır, ekipten biri bakıp `main`'e birleştirir.
4. Başkasının dosyasını değiştirmeyin; sorun varsa sahibine haber verin.

## Algoritmalar Kısaca

- **FIFO (FCFS):** Süreçler geliş sırasına göre çalışır, kesilmez (non-preemptive). Basit ve adildir, ancak uzun süreç öndeyse kısa süreçler uzun bekler (konvoy etkisi).
- **SJF:** Hazır süreçler arasından en kısa burst süresine sahip olan seçilir. Ortalama bekleme süresini düşürür; uzun süreçler açlık (starvation) yaşayabilir.
- **Round Robin:** Her süreç sırayla bir zaman dilimi (time quantum) kadar çalışır, bitmezse kuyruğun sonuna gider. Etkileşimli sistemler için uygundur.
