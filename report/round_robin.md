ROUND ROBIN ALGORİTMASI – RAPOR BÖLÜMÜ

Ders         : İşletim Sistemleri
Bölüm        : Bilgisayar Mühendisliği
Hazırlayan   : Mustafa Doğan Özdin  
Okul No      : 1240606054
Proje        : Basit Süreç Zamanlayıcı (Grup Ödevi)
Görev        : 3. Kişi – Round Robin (RR) Algoritması

1. GİRİŞ

Round Robin (RR), zaman paylaşımlı ve etkileşimli işletim sistemlerinde yaygın olarak kullanılan kesintili (preemptive) bir CPU zamanlama algoritmasıdır. Her sürece zaman kuantumu (quantum) adı verilen sabit bir zaman dilimi tanınır. Süreç kendi kuantum süresi içinde tamamlanamazsa CPU'dan alınır, kalan iş süresi güncellenir ve sıranın sonuna (ready queue) gönderilir. Böylece kısa ve uzun süreçler arasında adil bir CPU paylaşımı sağlanır.

2. ALGORİTMASININ ÇALIŞMA MANTIĞI

1. Süreçler geliş zamanlarına göre değerlendirilir ve zamanı gelen (arrival <= mevcut_zaman) süreçler hazır kuyruğa (FIFO mantığında deque) alınır.
2. Hazır kuyruk boşsa ve henüz tamamlanmamış süreç varsa, zaman en erken gelecek sürecin geliş anına ilerletilir ve Gantt şemasına IDLE kaydı eklenir.
3. Hazır kuyruğun başındaki süreç alınır; ilk kez çalışıyorsa başlama zamanı (start) kaydedilir.
4. Süreç, min(quantum, kalan_sure) kadar çalıştırılır; mevcut zaman ve kalan burst süresi güncellenir, ilgili zaman aralığı Gantt şemasına eklenir.
5. Bu zaman dilimi içinde yeni gelen süreçler varsa mevcut süreç kuyruğun sonuna dönmeden önce hazır kuyruğa eklenir.
6. Sürecin kalan süresi 0 olduysa bitiş, tamamlanma ve bekleme süreleri kaydedilir; bitmediyse kalan süresiyle hazır kuyruğun sonuna eklenir. Tüm süreçler bitene kadar adımlar tekrarlanır.

Kullanılan Formüller:
- Çalışma süresi (Dilim)     : min(Zaman kuantumu, Kalan burst süresi)
- Bitiş zamanı (Completion)   : Sürecin tamamen sonlandığı zaman
- Tamamlanma süresi (Turnaround): Bitiş zamanı - Geliş zamanı
- Bekleme süresi (Waiting)    : Tamamlanma süresi - Toplam burst süresi
- Ortalama bekleme süresi     : Tüm bekleme sürelerinin toplamı / Süreç sayısı
- Ortalama tamamlanma süresi  : Tüm tamamlanma sürelerinin toplamı / Süreç sayısı

3. GERÇEKLEŞTİRİM (PYTHON)

Algoritma algorithms/round_robin.py dosyasında round_robin(processes, quantum=2) fonksiyonu olarak yazılmıştır.

- Giriş: {"pid", "arrival", "burst"} alanlarını içeren sözlük listesi ve pozitif tam sayı quantum parametresi.
- Çıkış: (results, gantt). results her sürecin pid, arrival, burst, start, completion, turnaround ve waiting değerlerini; gantt ise (pid, başlangıç, bitiş) demetlerini ve boşta kalmalarda IDLE kayıtlarını içerir.
- Hazır kuyruk yönetimi için collections.deque kullanılmış ve kuantum dilimi bittiğinde yeni gelen süreçler mevcut süreç kuyruğa dönmeden önce kuyruğa eklenmiştir.
- Geçersiz girişlerde (quantum <= 0, burst <= 0 veya arrival < 0) ValueError fırlatılır.

4. TEST SONUÇLARI

Test 1: Tüm süreçler t = 0'da geliyor (quantum = 4)
Süreçler: P1 (geliş 0, burst 24), P2 (geliş 0, burst 3), P3 (geliş 0, burst 3).

Süreç   Geliş   Burst   Başlama   Bitiş   Tamamlanma   Bekleme
P1      0       24      0         30      30           6
P2      0       3       4         7       7            4
P3      0       3       7         10      10           7

- Ortalama bekleme süresi    : (6 + 4 + 7) / 3 = 5.67
- Ortalama tamamlanma süresi : (30 + 7 + 10) / 3 = 15.67

Gantt şeması:
| P1 | P2 | P3 | P1 | P1 | P1 | P1 | P1 |
0    4    7    10   14   18   22   26   30

Yorum: Kısa süreçler olan P2 ve P3, P1'in tamamını beklemeden erken aşamalarda CPU alıp tamamlanmıştır. Aynı senaryoda FIFO'da ortalama bekleme süresi 17.00 iken Round Robin (quantum=4) ile 5.67'ye düşmüştür.

Test 2: Farklı geliş zamanları (quantum = 2)

Süreç   Geliş   Burst   Başlama   Bitiş   Tamamlanma   Bekleme
P1      0       5       0         14      14           9
P2      1       3       2         11      10           7
P3      2       8       4         22      20           12
P4      3       6       8         20      17           11

- Ortalama bekleme süresi    : (9 + 7 + 12 + 11) / 4 = 9.75
- Ortalama tamamlanma süresi : (14 + 10 + 20 + 17) / 4 = 15.25

Gantt şeması:
| P1 | P2 | P3 | P1 | P4 | P2 | P3 | P1 | P4 | P3 | P4 | P3 |
0    2    4    6    8    10   11   13   14   16   18   20   22

Test 3: CPU'nun boşta kalması (quantum = 2)
Süreçler: P1 (geliş 2, burst 3) ve P2 (geliş 8, burst 2).

| IDLE | P1 | P1 | IDLE | P2 |
0      2    4    5    8    10

P1 gelmeden önceki 0-2 aralığında ve P1 bittikten sonra P2 gelene kadarki 5-8 aralığında CPU boşta kalmış, her iki aralık da Gantt şemasında IDLE olarak gösterilmiştir.

Test 4: Hatalı giriş kontrolleri
- quantum <= 0 (0 ve -1) verildiğinde ValueError fırlatılmıştır.
- burst <= 0 (0) veya arrival < 0 (-2) verildiğinde ValueError fırlatılmıştır.

Tüm testler py -m algorithms.round_robin komutuyla çalıştırılmış ve başarıyla geçmiştir.

5. AVANTAJLAR VE DEZAVANTAJLAR

Avantajlar:
- Her sürece düzenli olarak CPU sırası geldiği için adildir ve açlık (starvation) oluşmaz.
- Kısa süreçler ve etkileşimli görevler uzun işlerin arkasında uzun süre beklemeden yanıt alır.
- Zaman paylaşımlı sistemler için dengeli ve öngörülebilir bir çalışma sunar.

Dezavantajlar:
- Zaman kuantumu çok küçük seçilirse bağlam değiştirme (context switch) sayısı artar ve ek yük yükselir.
- Zaman kuantumu çok büyük seçilirse algoritma FIFO davranışına yaklaşır ve yanıt süresi kötüleşir.
- Ortalama bekleme süresi, tüm işlerin önceden bilindiği SJF senaryolarına kıyasla daha yüksek çıkabilir.

6. SONUÇ

Round Robin algoritması, özellikle süreçlerin farklı zamanlarda geldiği ve kısa/uzun işlerin bir arada bulunduğu senaryolarda adil ve kesintili bir zamanlama sağlamıştır. Yapılan testlerde zaman kuantumu doğru uygulanmış, kalan süre ve kuyruk güncellemeleri hatasız çalışmış, IDLE aralıkları ile geçersiz giriş kontrolleri beklenen şekilde gerçekleşmiştir.