# FIFO (FCFS) Algoritması – Rapor Bölümü

| | |
|---|---|
| **Ders** | İşletim Sistemleri |
| **Bölüm** | Bilgisayar Mühendisliği |
| **Hazırlayan** | Ada Uzunpınar |
| **Okul No** | 1240606063 |
| **Proje** | Basit Süreç Zamanlayıcı (Grup Ödevi) |
| **Görev** | 1. Kişi – FIFO (FCFS) Algoritması |

## 1. Giriş

FIFO (First In, First Out), diğer adıyla FCFS (First Come, First Served), işletim sistemlerindeki en basit CPU zamanlama algoritmasıdır. Mantığı gündelik hayattaki kuyruk düzenine benzer: CPU'ya ilk gelen süreç ilk hizmet alır. Algoritma **kesintisiz (non-preemptive)** çalışır; yani bir süreç CPU'yu aldıktan sonra işi bitene kadar CPU'yu bırakmaz.

## 2. Algoritmanın Çalışma Mantığı

1. Süreçler **geliş zamanlarına (arrival time)** göre sıralanır. Geliş zamanı aynı olan süreçlerde girilme sırası korunur.
2. Sıradaki süreç, hazır olduğunda CPU'ya verilir ve **burst süresi** boyunca kesintisiz çalışır.
3. Süreç bitince sıradaki sürece geçilir.
4. Sıradaki süreç henüz gelmediyse CPU **boşta (IDLE)** bekler ve zaman, sürecin geliş anına kadar ilerletilir.
5. Tüm süreçler tamamlanana kadar işlem tekrarlanır.

### Kullanılan Formüller

| Büyüklük | Formül |
|----------|--------|
| Başlama zamanı | max(Mevcut zaman, Geliş zamanı) |
| Bitiş zamanı (Completion) | Başlama zamanı + Burst süresi |
| Tamamlanma süresi (Turnaround) | Bitiş zamanı − Geliş zamanı |
| Bekleme süresi (Waiting) | Tamamlanma süresi − Burst süresi |
| Ortalama bekleme süresi | Tüm bekleme sürelerinin toplamı / Süreç sayısı |
| Ortalama tamamlanma süresi | Tüm tamamlanma sürelerinin toplamı / Süreç sayısı |

## 3. Gerçekleştirim (Python)

Algoritma `algorithms/fifo.py` dosyasında `fifo(processes)` fonksiyonu olarak yazılmıştır.

- **Giriş:** `{"pid", "arrival", "burst"}` alanlarını içeren sözlüklerden oluşan liste.
- **Çıkış:** `(results, gantt)`. `results` her sürecin başlama, bitiş, tamamlanma ve bekleme sürelerini; `gantt` ise `(pid, başlangıç, bitiş)` demetlerini içerir.
- Süreçler `sorted` ile geliş zamanına göre sıralanır (Python'un sıralaması kararlı olduğundan eşit geliş zamanlarında girilme sırası korunur).
- CPU boşta kaldığında Gantt şemasına `IDLE` kaydı eklenir.
- Geçersiz girişlerde (burst ≤ 0 veya negatif geliş zamanı) `ValueError` fırlatılır.

## 4. Test Sonuçları

### Test 1: Tüm süreçler t = 0'da geliyor

| Süreç | Geliş | Burst | Başlama | Bitiş | Tamamlanma | Bekleme |
|-------|-------|-------|---------|-------|------------|---------|
| P1 | 0 | 24 | 0 | 24 | 24 | 0 |
| P2 | 0 | 3 | 24 | 27 | 27 | 24 |
| P3 | 0 | 3 | 27 | 30 | 30 | 27 |

- Ortalama bekleme süresi: (0 + 24 + 27) / 3 = **17.00**
- Ortalama tamamlanma süresi: (24 + 27 + 30) / 3 = **27.00**

Gantt şeması:

```
| P1 | P2 | P3 |
0    24   27   30
```

**Yorum:** Uzun süreç (P1) başta olduğu için kısa süreçler çok bekledi. Aynı süreçler P2, P3, P1 sırasıyla gelseydi bekleme süreleri 0, 3 ve 6 olur, ortalama bekleme **3.00**'a düşerdi. Bu durum FIFO'nun **konvoy etkisini** (convoy effect) açıkça gösterir.

![FIFO test çıktısı](images/fifo_test.png)

### Test 2: Farklı geliş zamanları

| Süreç | Geliş | Burst | Başlama | Bitiş | Tamamlanma | Bekleme |
|-------|-------|-------|---------|-------|------------|---------|
| P1 | 0 | 5 | 0 | 5 | 5 | 0 |
| P2 | 1 | 3 | 5 | 8 | 7 | 4 |
| P3 | 2 | 8 | 8 | 16 | 14 | 6 |
| P4 | 3 | 6 | 16 | 22 | 19 | 13 |

- Ortalama bekleme süresi: (0 + 4 + 6 + 13) / 4 = **5.75**
- Ortalama tamamlanma süresi: (5 + 7 + 14 + 19) / 4 = **11.25**

Gantt şeması:

```
| P1 | P2 | P3 | P4 |
0    5    8    16   22
```

### Test 3: CPU'nun boşta kalması

Süreçler: P1 (geliş 2, burst 2) ve P2 (geliş 10, burst 1).

```
| IDLE | P1 | IDLE | P2 |
0      2    4      10   11
```

P1 gelmeden önce (0–2) ve P1 ile P2 arasında (4–10) CPU boşta kalmıştır. Kod bu aralıkları doğru biçimde `IDLE` olarak işaretlemektedir.

### Test 4 ve Test 5: Sıralama ve hata kontrolü

- **Sırasız giriş:** Süreçler geliş zamanından bağımsız bir sırayla girilse bile P1 (geliş 0) önce, P2 (geliş 4) sonra çalıştırılmıştır.
- **Hatalı giriş:** Burst süresi 0 olan süreç verildiğinde program beklenen şekilde `ValueError` üretmiştir.

Tüm testler `python algorithms/fifo.py` komutuyla çalıştırılmış ve **başarıyla geçmiştir**.

## 5. Avantajlar ve Dezavantajlar

**Avantajlar**
- Anlaşılması ve gerçekleştirilmesi çok basittir.
- Süreçler geliş sırasına göre işlendiği için adildir; hiçbir süreç sonsuza kadar bekletilmez (açlık yaşanmaz).
- Bağlam değiştirme (context switch) sayısı azdır, dolayısıyla ek yükü düşüktür.

**Dezavantajlar**
- Konvoy etkisi vardır: Uzun bir süreç kısa süreçleri uzun süre bekletebilir.
- Ortalama bekleme süresi, SJF gibi algoritmalara göre genellikle daha yüksektir.
- Kesintisiz olduğu için etkileşimli ve zaman paylaşımlı sistemlere uygun değildir; yanıt süresi kötü olabilir.

## 6. Sonuç

FIFO algoritması basit ve adil olmakla birlikte, performansı süreçlerin geliş sırasına çok bağlıdır. Yapılan testlerde algoritma bekleme ve tamamlanma sürelerini doğru hesaplamış, CPU boşta kalma durumunu doğru yönetmiş ve hatalı girişleri yakalamıştır. SJF ve Round Robin ile karşılaştırıldığında, özellikle Test 1'deki gibi uzun sürecin başta olduğu durumlarda ortalama bekleme süresi bakımından dezavantajlı olduğu görülmüştür.
