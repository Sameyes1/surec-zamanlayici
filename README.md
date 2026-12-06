# Basit Süreç Zamanlayıcı (Process Scheduler)

**Ders:** İşletim Sistemleri · **Bölüm:** Bilgisayar Mühendisliği

Bu proje; **FIFO (FCFS)**, **Shortest Job First (SJF)** ve **Round Robin** algoritmalarını kullanarak süreçleri zamanlar. Sonuçları tablo ve Gantt şeması olarak gösterir, ayrıca üç algoritmayı ortalama bekleme ve tamamlanma sürelerine göre karşılaştırır.

**Dil:** Python 3 (ek paket gerekmez)

## Proje Ekibi

| Ad Soyad | Okul No | Görev |
|----------|---------|-------|
| Ada Uzunpınar | 1240606063 | FIFO (FCFS) algoritması |
| İbrahim Mahmut Doğan | 1240606009 | Shortest Job First (SJF) algoritması |
| Mustafa Doğan Özdin | 1240606054 | Round Robin algoritması |
| Can Şahinkayası | 1240606038 | Arayüz, Gantt şeması ve entegrasyon |

## Kurulum

Programı çalıştırmak için bilgisayarında **Python 3.10 veya üzeri** kurulu olmalıdır. Başka bir kütüphane yüklemeye gerek yoktur.

1. **Python'u kur** (kurulu değilse):
   - Windows: [python.org/downloads](https://www.python.org/downloads/) adresinden indir. Kurulum ekranında **"Add python.exe to PATH"** kutusunu işaretle.
   - macOS / Linux: Python 3 çoğunlukla kuruludur; değilse paket yöneticinle kur.
2. **Kurulumu kontrol et:**
   ```bash
   python --version
   ```
   Windows'ta `python` çalışmazsa `py --version`, macOS/Linux'ta `python3 --version` dene. Aşağıdaki komutlarda da aynı şekilde `python` yerine uygun olanı kullan.
3. **Projeyi indir:** GitHub sayfasındaki yeşil **Code** düğmesinden *Download ZIP* ile indirip klasöre çıkar, ya da:
   ```bash
   git clone <repo-linki>
   ```
4. **Terminali proje klasöründe aç** (`main.py` dosyasının bulunduğu klasör):
   ```bash
   cd surec-zamanlayici
   ```

## Çalıştırma

```bash
python main.py
```

Program bir menü açar:

```
1 - FIFO (FCFS)
2 - SJF
3 - Round Robin
4 - Tum algoritmalari karsilastir
0 - Cikis
```

1. Menüden bir algoritma seç.
2. Süreç sayısını, ardından her sürecin **geliş zamanını** ve **CPU çalışma süresini (burst)** gir.
3. Round Robin (veya karşılaştırma) seçtiysen **quantum** (zaman dilimi) değerini gir.
4. Program süreç sonuç tablosunu (başlama, bitiş, bekleme ve tamamlanma süreleri, ortalamalar) ve **Gantt şemasını** ekrana basar.

Hatalı girişlerde (harf, negatif sayı, sıfır burst gibi) program uyarı verip tekrar sorar.

### Testleri çalıştırma

Algoritmaların entegrasyon testleri:

```bash
python -m unittest discover -s . -p "test_main.py" -v
```

Her algoritmanın kendi testleri ve örnek çıktısı:

```bash
python algorithms/fifo.py
python algorithms/sjf.py
python algorithms/round_robin.py
```

Hepsinde başarılı sonuç, `OK` veya `Tüm testler başarılı.` çıktısıdır.

FIFO için ayrıca küçük bir canlı demo da vardır:

```bash
python fifo_demo.py
```

## Klasör Yapısı

```
surec-zamanlayici/
├── main.py                  # Ana program: menü, tablo ve Gantt şeması
├── fifo_demo.py             # FIFO için canlı demo
├── test_main.py             # Entegrasyon testleri
├── README.md
├── algorithms/
│   ├── fifo.py              # FIFO (FCFS) algoritması
│   ├── sjf.py               # Shortest Job First algoritması
│   └── round_robin.py       # Round Robin algoritması
└── report/                  # Algoritma raporları
    ├── fifo.md
    ├── sjf.md
    ├── round_robin.md
    └── images/              # Rapor görselleri (test ekran görüntüleri)
```

## Veri Yapısı

Üç algoritma da aynı giriş ve çıkış biçimini kullanır.

**Giriş:** süreç listesi

```python
processes = [
    {"pid": "P1", "arrival": 0, "burst": 5},
    {"pid": "P2", "arrival": 1, "burst": 3},
]
```

**Çıkış:** `(results, gantt)`

```python
results = [
    {"pid": "P1", "arrival": 0, "burst": 5,
     "start": 0, "completion": 5, "turnaround": 5, "waiting": 0},
    ...
]
gantt = [("P1", 0, 5), ("P2", 5, 8)]   # (süreç, başlangıç, bitiş); CPU boşsa "IDLE"
```

| Alan | Anlamı |
|------|--------|
| `arrival` | Geliş zamanı |
| `burst` | CPU çalışma süresi |
| `start` | İlk çalışmaya başladığı an |
| `completion` | Bitiş zamanı |
| `turnaround` | Tamamlanma süresi = completion − arrival |
| `waiting` | Bekleme süresi = turnaround − burst |

## Algoritmalar Kısaca

- **FIFO (FCFS):** Süreçler geliş sırasına göre çalışır, kesilmez (non-preemptive). Basit ve adildir, ancak uzun süreç öndeyse kısa süreçler uzun bekler (konvoy etkisi).
- **SJF:** Hazır süreçler arasından en kısa burst süresine sahip olan seçilir. Ortalama bekleme süresini düşürür; uzun süreçler açlık (starvation) yaşayabilir.
- **Round Robin:** Her süreç sırayla bir zaman dilimi (time quantum) kadar çalışır, bitmezse kuyruğun sonuna gider. Etkileşimli sistemler için uygundur.

Ayrıntılı açıklamalar, formüller ve test sonuçları için `report/` klasöründeki raporlara bakınız.
