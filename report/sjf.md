# SJF Algoritması – Rapor Bölümü

> Bu dosya 2. kişi tarafından doldurulacaktır.

# SJF (Shortest Job First) Algoritması – Rapor Bölümü

| | |
|---|---|
| **Ders** | İşletim Sistemleri |
| **Bölüm** | Bilgisayar Mühendisliği |
| **Hazırlayan** | İbrahim Mahmut Doğan |
| **Okul No** | 1240606009 |
| **Proje** | Basit Süreç Zamanlayıcı (Grup Ödevi) |
| **Görev** | 2. Kişi – Shortest Job First (SJF) Algoritması |

## 1. Giriş

SJF (Shortest Job First – En Kısa İş Önce), hazır kuyruğunda bekleyen süreçler arasından CPU çalışma süresi (`burst`) en kısa olan sürece öncelik veren CPU zamanlama algoritmasıdır. Bu projede algoritmanın **kesintisiz (non-preemptive)** sürümü gerçekleştirilmiştir; yani CPU'ya atanan bir süreç `burst` süresi tamamlanana kadar kesilmeden çalışır.

## 2. Algoritmanın Çalışma Mantığı

1. Mevcut zamanda (`time`) sisteme ulaşmış (`arrival <= time`) olan ve henüz tamamlanmamış süreçler hazır kuyruğu olarak belirlenir.
2. Hazır kuyruğu boşsa CPU **boşta (IDLE)** bekler ve zaman, kalan süreçler arasındaki en erken geliş zamanına ilerletilir.
3. Hazır kuyruğu doluysa en küçük `burst` süresine sahip süreç seçilir. `burst` süreleri eşitse sırasıyla geliş zamanı (`arrival`) küçük olan ve giriş sırası önce olan süreç tercih edilir.
4. Seçilen süreç `burst` süresi boyunca kesintisiz çalışır, sonuç metrikleri hesaplanır ve tüm süreçler bitene kadar döngü devam eder.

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

Algoritma `algorithms/sjf.py` dosyasında `sjf(processes)` fonksiyonu olarak yazılmıştır.

- **Giriş:** `{"pid", "arrival", "burst"}` alanlarını içeren sözlüklerden oluşan liste.
- **Çıkış:** `(results, gantt)`. `results` her sürecin başlama, bitiş, tamamlanma ve bekleme sürelerini; `gantt` ise `(pid, başlangıç, bitiş)` demetlerini içerir.
- Dışarıdan gelen süreç listesini bozmamak için veriler kopyalanarak işlenir.
- CPU boşta kaldığında Gantt şemasına `IDLE` kaydı eklenir.
- Geçersiz girişlerde (`burst <= 0` veya negatif `arrival`) `ValueError` fırlatılır.

## 4. Test Sonuçları

### Test 1: Tüm süreçler t = 0'da geliyor

| Süreç | Geliş | Burst | Başlama | Bitiş | Tamamlanma | Bekleme |
|-------|-------|-------|---------|-------|------------|---------|
| P2 | 0 | 3 | 0 | 3 | 3 | 0 |
| P3 | 0 | 3 | 3 | 6 | 6 | 3 |
| P1 | 0 | 24 | 6 | 30 | 30 | 6 |

- Ortalama bekleme süresi: (0 + 3 + 6) / 3 = **3.00**
- Ortalama tamamlanma süresi: (3 + 6 + 30) / 3 = **13.00**

Gantt şeması:
| P2 | P3 | P1 |
0    3    6    30

**Yorum:** Aynı veri setinde FIFO algoritması **17.00** ortalama bekleme süresi üretirken, SJF kısa süreçleri (P2 ve P3) öne alarak ortalama bekleme süresini **3.00**'a düşürmüş ve **konvoy etkisini (convoy effect)** ortadan kaldırmıştır.

![SJF test çıktısı](images/sjf_test.png)

### Test 2: Farklı geliş zamanları

| Süreç | Geliş | Burst | Başlama | Bitiş | Tamamlanma | Bekleme |
|-------|-------|-------|---------|-------|------------|---------|
| P1 | 0 | 5 | 0 | 5 | 5 | 0 |
| P2 | 1 | 3 | 5 | 8 | 7 | 4 |
| P4 | 3 | 6 | 8 | 14 | 11 | 5 |
| P3 | 2 | 8 | 14 | 22 | 20 | 12 |

- Ortalama bekleme süresi: (0 + 4 + 5 + 12) / 4 = **5.25**
- Ortalama tamamlanma süresi: (5 + 7 + 11 + 20) / 4 = **10.75**

Gantt şeması:

| P1 | P2 | P4 | P3 |
0    5    8    14   22


**Yorum:** t = 5 anında P1 tamamlandığında kuyrukta P2 (burst 3), P3 (burst 8) ve P4 (burst 6) hazırdır. Algoritma en kısa burst süresine sahip P2'yi, ardından P4'ü ve son olarak P3'ü çalıştırarak FIFO'ya (5.75) kıyasla daha düşük ortalama bekleme süresi sağlamıştır.

### Test 3: CPU'nun boşta kalması

Süreçler: P1 (geliş 2, burst 2) ve P2 (geliş 10, burst 1).

| IDLE | P1 | IDLE | P2 |
0      2    4      10   11



P1 gelmeden önce (0–2) ve P1 ile P2 arasında (4–10) CPU boşta kalmıştır. Kod bu aralıkları doğru biçimde `IDLE` olarak işaretlemektedir.

### Test 4 ve Test 5: Eşitlik durumu ve hata kontrolü

- **Eşit burst süresi:** Burst süresi aynı olan süreçlerde (P1 ve P2, burst = 4) geliş zamanı önce olan P2 seçilmiştir.
- **Hatalı giriş:** `burst = 0` veya `arrival = -1` verildiğinde program beklenen şekilde `ValueError` üretmiştir.

Tüm testler `python algorithms/sjf.py` komutuyla çalıştırılmış ve **başarıyla geçmiştir**.

## 5. Avantajlar ve Dezavantajlar

**Avantajlar**
- Verilen bir süreç kümesi için **minimum ortalama bekleme süresini** sağlar (optimaldir).
- Kısa süreçlerin uzun süreçler arkasında beklemesini (konvoy etkisini) önler.
- Kesintisiz (non-preemptive) yapıda bağlam değiştirme (context switch) sayısı azdır.

**Dezavantajlar**
- **Açlık (Starvation) riski:** Sisteme sürekli kısa süreçler gelmeye devam ederse, uzun `burst` süresine sahip süreçler süresiz olarak bekleyebilir.
- Gerçek işletim sistemlerinde bir sürecin CPU çalışma (`burst`) süresini önceden kesin olarak bilmek zordur; genellikle geçmiş ölçümlerden üstel ortalama ile tahmin edilir.
- Kesintisiz olduğu için etkileşimli sistemlerde yanıt süresi uzun olabilir.

## 6. Sonuç

SJF algoritması, özellikle ortalama bekleme süresini en aza indirme konusunda FIFO'ya kıyasla belirgin bir performans avantajı sunmaktadır. Geliştirilen modül tüm test senaryolarında bekleme ve tamamlanma sürelerini doğru hesaplamış, CPU boşta kalma durumlarını yönetmiş ve hatalı girişleri yakalayarak veri sözleşmesine tam uyum sağlamıştır.