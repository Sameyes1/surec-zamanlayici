# Basit Süreç Zamanlayıcı – Proje Raporu

| | |
|---|---|
| **Ders** | İşletim Sistemleri |
| **Bölüm** | Bilgisayar Mühendisliği |
| **Proje** | Basit Süreç Zamanlayıcı (Process Scheduler) – Grup Ödevi |
| **Dil / Araçlar** | Python 3, Git ve GitHub, unittest, GitHub Actions |

**Proje ekibi**

| Ad Soyad | Okul No | Görev |
|----------|---------|-------|
| Ada Uzunpınar | 1240606063 | FIFO (FCFS) algoritması |
| İbrahim Mahmut Doğan | 1240606009 | Shortest Job First (SJF) algoritması |
| Mustafa Doğan Özdin | 1240606054 | Round Robin algoritması |
| Can Şahinkayası | 1240606038 | Arayüz, Gantt şeması ve entegrasyon |

---

## 1. Giriş

### 1.1 Projenin amacı

İşletim sistemlerinde CPU zamanlayıcı (scheduler), hazır durumdaki süreçlerden hangisinin, ne zaman ve ne kadar süreyle CPU'yu kullanacağına karar verir. Bu kararı veren algoritma; ortalama bekleme süresini, tamamlanma süresini ve sistemin adilliğini doğrudan etkiler.

Bu projenin amacı, üç temel zamanlama algoritmasını **uygulamalı olarak öğrenmek** ve karşılaştırmaktır:

- **FIFO (FCFS):** İlk gelen ilk çalışır.
- **SJF (Shortest Job First):** En kısa CPU süresine sahip süreç önce çalışır.
- **Round Robin:** Her süreç sırayla sabit bir zaman dilimi (quantum) kadar çalışır.

### 1.2 Kapsam

Geliştirilen program kullanıcıdan süreç bilgilerini alır, seçilen algoritmayla süreçleri zamanlar ve sonuçları **süreç tablosu** ve **Gantt şeması** olarak gösterir. Program ayrıca üç algoritmayı aynı veri üzerinde çalıştırıp ortalama bekleme ve tamamlanma sürelerini karşılaştırır.

### 1.3 Kullanılan temel kavramlar

| Kavram | Açıklama |
|--------|----------|
| Geliş zamanı (arrival) | Sürecin hazır kuyruğuna girdiği an |
| Burst süresi | Sürecin CPU'da çalışması gereken toplam süre |
| Bitiş zamanı (completion) | Sürecin tamamlandığı an |
| Tamamlanma süresi (turnaround) | Bitiş zamanı − Geliş zamanı |
| Bekleme süresi (waiting) | Tamamlanma süresi − Burst süresi |
| Quantum | Round Robin'de bir sürece tanınan zaman dilimi |
| IDLE | CPU'nun çalıştıracak süreç bulamadığı boşta kalma durumu |

---

## 2. İş Bölümü

Proje 4 kişilik bir grup tarafından yürütülmüştür. İlk üç kişi birer algoritmayı, dördüncü kişi ise kullanıcı arayüzünü ve entegrasyonu üstlenmiştir.

| Kişi | Üstlenilen iş | Teslim edilenler |
|------|---------------|------------------|
| Ada Uzunpınar | FIFO algoritmasının araştırılması, kodlanması ve testi | `algorithms/fifo.py`, `fifo_demo.py`, `report/fifo.md` |
| İbrahim Mahmut Doğan | SJF algoritmasının araştırılması, kodlanması ve testi | `algorithms/sjf.py`, `report/sjf.md` |
| Mustafa Doğan Özdin | Round Robin algoritmasının araştırılması, kodlanması ve testi | `algorithms/round_robin.py`, `report/round_robin.md` |
| Can Şahinkayası | Kullanıcı girişi, algoritma seçimi, tablo ve Gantt çıktısı, entegrasyon, genel test | `main.py`, `test_main.py`, otomatik test ayarı |

**Ortak yürütülen işler:** ortak veri formatının belirlenmesi, GitHub deposunun kurulması, proje README dosyasının hazırlanması ve bu genel raporun oluşturulması.

Her algoritma ayrı bir dosyada, ayrı kişi tarafından yazıldığı için ekip üyeleri birbirinin dosyasını değiştirmeden paralel çalışabilmiştir.

---

## 3. Kullanılan Yöntem ve Araçlar

### 3.1 Araçlar

| Araç | Kullanım amacı |
|------|----------------|
| **Python 3** | Tüm algoritmaların ve ana programın yazıldığı dil. Ek kütüphane gerekmez (yalnızca standart kütüphane, Round Robin'de `collections.deque`). |
| **Git ve GitHub** | Sürüm kontrolü, ekip içi dosya paylaşımı ve birleştirme. Herkes kendi dalında çalışıp Pull Request ile `main` dalına birleştirmiştir. |
| **unittest** | Python'un yerleşik test kütüphanesi. Üç algoritmanın ana programla uyumunu denetleyen entegrasyon testleri `test_main.py` dosyasındadır. |
| **GitHub Actions** | Depoya her gönderimde (`push`) ve Pull Request'te testleri Python 3.11 ile otomatik çalıştırır. |
| **Markdown** | Algoritma raporları ve README dosyasının yazımı. |

### 3.2 Ortak veri sözleşmesi

Üç algoritma farklı kişiler tarafından yazılacağı için, çalışmaya başlamadan önce **ortak bir giriş ve çıkış biçimi** belirlenmiştir. Böylece ana program hangi algoritmanın seçildiğine bakmadan aynı şekilde çalışabilmiştir.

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
gantt = [("P1", 0, 5), ("P2", 5, 8)]   # (süreç, başlangıç, bitiş); CPU boşsa "IDLE"
```

**Fonksiyon imzaları:**

```python
fifo(processes)                  -> (results, gantt)
sjf(processes)                   -> (results, gantt)
round_robin(processes, quantum)  -> (results, gantt)
```

Bu sözleşmede ayrıca şu kurallar ortaktır:

- Geçersiz girişte (`burst <= 0`, negatif `arrival`, `quantum <= 0`) `ValueError` fırlatılır.
- CPU boşta kaldığında Gantt şemasına `IDLE` kaydı eklenir.
- Her algoritma dosyasında, `if __name__ == "__main__":` bölümünde kendi testleri bulunur.

### 3.3 Çalışma yöntemi

1. **Araştırma:** Her kişi kendi algoritmasının çalışma mantığını ve formüllerini inceledi.
2. **Ortak sözleşme:** Veri formatı ve fonksiyon imzaları ekip olarak belirlendi.
3. **Bağımsız geliştirme:** Her algoritma kendi dosyasında ve kendi dalında yazıldı, kendi testleriyle doğrulandı.
4. **Entegrasyon:** Dördüncü kişi üç modülü ana programa bağladı, tablo ve Gantt çıktısını hazırladı.
5. **Genel test:** Ana program ve entegrasyon testleri çalıştırıldı, hata kontrolleri yapıldı.
6. **Raporlama:** Her kişi kendi algoritma raporunu yazdı; bu rapor hepsini birleştirir.

---

## 4. Uygulama Süreci

### 4.1 Proje yapısı

```
surec-zamanlayici/
├── main.py                  # Ana program: menü, tablo ve Gantt şeması
├── fifo_demo.py             # FIFO için canlı demo
├── test_main.py             # Entegrasyon testleri
├── README.md
├── algorithms/
│   ├── fifo.py              # FIFO (FCFS)
│   ├── sjf.py               # Shortest Job First
│   └── round_robin.py       # Round Robin
└── report/                  # Algoritma raporları ve görseller
```

### 4.2 Aşamalar

**Aşama 1 – Depo ve iskelet.** GitHub'da depo oluşturuldu, ekip üyeleri collaborator olarak eklendi. Klasör yapısı, ortak veri sözleşmesi ve iş bölümü README dosyasında tanımlandı.

**Aşama 2 – FIFO.** Süreçler geliş zamanına göre sıralanıp sırayla çalıştırıldı. Süreç gelmeden CPU boşta kaldığında zaman, sürecin geliş anına ilerletildi ve Gantt şemasına `IDLE` kaydı eklendi. Başlama, bitiş, tamamlanma ve bekleme süreleri formüllerle hesaplandı. Algoritma ayrıca kullanıcıdan süreç alan `fifo_demo.py` ile canlı olarak gösterilebilir hale getirildi.

**Aşama 3 – SJF.** Her adımda geliş zamanı gelmiş ve henüz bitmemiş süreçlerden en küçük burst süresine sahip olan seçildi (kesintisiz sürüm). Hazır kuyruk boşsa zaman, kalan süreçlerin en erken geliş anına atlatıldı.

**Aşama 4 – Round Robin.** Hazır kuyruk `collections.deque` ile tutuldu. Her süreç `min(quantum, kalan süre)` kadar çalıştırıldı; bitmeyen süreç kuyruğun sonuna eklendi. Bir sürecin çalıştığı sırada gelen yeni süreçler, kuyruğa dönen sürecin önüne alındı.

**Aşama 5 – Entegrasyon ve arayüz.** `main.py` bir menü sundu: algoritma seçimi, süreçlerin girilmesi, sonuç tablosu, Gantt şeması ve üç algoritmanın karşılaştırması. Girişler doğrulandı, hatalı girişte kullanıcıya yeniden soruldu.

**Aşama 6 – Test ve otomasyon.** `test_main.py` ile üç algoritmanın ortak sözleşmeye uyduğu ve toplam çalışma süresinin burst toplamına eşit olduğu denetlendi. Bu testler GitHub Actions ile her gönderimde otomatik çalışır hale getirildi.

**Aşama 7 – Raporlama ve düzenleme.** Algoritma raporları yazıldı, ekran görüntüleriyle desteklendi. README hocanın ve yeni kullanıcıların kolayca kurulum yapabileceği şekilde sadeleştirildi.

### 4.3 Ana program akışı

1. Program başlar ve menüyü gösterir: `1` FIFO, `2` SJF, `3` Round Robin, `4` karşılaştırma, `0` çıkış.
2. Kullanıcı süreç sayısını, her sürecin geliş zamanını ve burst süresini girer.
3. Round Robin veya karşılaştırma seçildiyse quantum değeri istenir.
4. Seçilen algoritma çalışır, program sonuç tablosunu ve Gantt şemasını yazdırır.
5. Karşılaştırma modunda üç algoritmanın ortalama bekleme ve tamamlanma süreleri tek tabloda gösterilir.

---

## 5. Algoritmaların Özeti

Her algoritmanın ayrıntılı açıklaması, formülleri ve test çıktıları kendi rapor dosyasındadır: `report/fifo.md`, `report/sjf.md`, `report/round_robin.md`.

| | FIFO (FCFS) | SJF | Round Robin |
|---|---|---|---|
| **Seçim ölçütü** | Geliş sırası | En kısa burst süresi | Sıra, quantum kadar |
| **Kesintili mi?** | Hayır | Hayır (bu projede) | Evet |
| **Avantajı** | Basit ve adil | En düşük ortalama bekleme | Adil, açlık yok, etkileşimli sistemlere uygun |
| **Dezavantajı** | Konvoy etkisi | Uzun süreçler açlık yaşayabilir | Quantum seçimine duyarlı, bağlam değiştirme yükü |

---

## 6. Test Süreci ve Sonuçlar

### 6.1 Otomatik testler

`python -m unittest discover -s . -p "test_main.py" -v` komutuyla çalışan entegrasyon testleri şunları denetler:

- Her algoritma her süreç için `pid`, `arrival`, `burst`, `start`, `completion`, `waiting`, `turnaround` alanlarını döndürür.
- Bekleme süreleri negatif değildir.
- Gantt şemasındaki (IDLE hariç) toplam çalışma süresi, süreçlerin toplam burst süresine eşittir.
- Geçersiz quantum (`0`) için `ValueError` fırlatılır.

Ek olarak her algoritma dosyası kendi testlerini (`python algorithms/<dosya>.py`) içerir: normal çalışma, farklı geliş zamanları, CPU'nun boşta kalması, eşitlik durumları ve hatalı girişler.

**FIFO test çıktısı:**

![FIFO test çıktısı](images/fifo_test.png)

### 6.2 Algoritmaların karşılaştırılması

Aynı veri kümeleri üç algoritmayla çalıştırılmıştır. Değerler, programın gerçek çıktısıdır.

**Veri kümesi A:** Üç süreç, hepsi t = 0'da geliyor. P1 (burst 24), P2 (burst 3), P3 (burst 3). Uzun sürecin başta olduğu duruma örnektir.

| Algoritma | Ort. bekleme süresi | Ort. tamamlanma süresi |
|-----------|---------------------|------------------------|
| FIFO | 17.00 | 27.00 |
| SJF | **3.00** | **13.00** |
| Round Robin (quantum = 2) | 6.33 | 16.33 |
| Round Robin (quantum = 4) | 5.67 | 15.67 |

**Veri kümesi B:** Farklı geliş zamanları. P1 (geliş 0, burst 5), P2 (1, 3), P3 (2, 8), P4 (3, 6).

| Algoritma | Ort. bekleme süresi | Ort. tamamlanma süresi |
|-----------|---------------------|------------------------|
| FIFO | 5.75 | 11.25 |
| SJF | **5.25** | **10.75** |
| Round Robin (quantum = 2) | 9.75 | 15.25 |
| Round Robin (quantum = 4) | 9.25 | 14.75 |

### 6.3 Sonuçların yorumu

- **SJF**, her iki veri kümesinde de en düşük ortalama bekleme süresini vermiştir. Kısa süreçleri öne alarak uzun sürecin yarattığı gecikmeyi azaltır. Veri kümesi A'da FIFO'ya göre ortalama bekleme süresini 17.00'den 3.00'a düşürmüştür.
- **FIFO**, uzun süreç başta olduğunda **konvoy etkisi** nedeniyle en kötü sonucu vermiştir. Süreçler geliş sırasına göre çalıştığı için kısa süreçler uzun süre beklemiştir.
- **Round Robin**, ortalama bekleme süresi bakımından SJF'den geride kalmıştır. Bunun nedeni süreçlerin sürekli kesilip kuyruğun sonuna gitmesidir. Karşılığında hiçbir süreç uzun süre CPU'suz kalmaz, yani **açlık oluşmaz** ve her sürece düzenli olarak sıra gelir. Bu nedenle etkileşimli sistemlerde tercih edilir.
- Round Robin'de **quantum değeri sonucu etkiler**: veri kümesi A'da quantum 2'den 4'e çıkarıldığında ortalama bekleme süresi 6.33'ten 5.67'ye düşmüştür. Quantum çok büyük seçilirse algoritma FIFO'ya yaklaşır; çok küçük seçilirse bağlam değiştirme sayısı ve ek yük artar.

Sonuç olarak, **tek bir "en iyi" algoritma yoktur**. Ortalama bekleme süresi hedefleniyorsa ve burst süreleri önceden biliniyorsa SJF; adillik ve yanıt süresi önemliyse Round Robin; basitlik önemliyse FIFO uygundur.

---

## 7. Karşılaşılan Sorunlar ve Çözümler

| # | Sorun | Çözüm |
|---|-------|-------|
| 1 | **Farklı kişilerin yazdığı algoritmaların ana programla uyumsuz olma riski.** | Çalışmaya başlamadan önce ortak giriş/çıkış formatı ve fonksiyon imzaları belirlendi (bölüm 3.2). Sonradan entegrasyon testleriyle uyum doğrulandı. |
| 2 | **CPU'nun boşta kalması (süreç henüz gelmemişken).** Zaman doğrudan ilerletilirse bekleme ve bitiş süreleri yanlış çıkar. | FIFO, SJF ve Round Robin'de hazır kuyruk boşsa zaman, sıradaki sürecin geliş anına ilerletildi ve Gantt şemasına `IDLE` kaydı eklendi. |
| 3 | **SJF'de aynı burst süresine sahip süreçler.** Hangisinin seçileceği belirsizdi. | Eşitlikte sırasıyla geliş zamanı küçük olan, ardından giriş sırası önce olan süreç seçilecek şekilde kural tanımlandı. |
| 4 | **Round Robin'de yeni gelen süreç ile kuyruğa dönen sürecin sırası.** Yanlış sıralama Gantt şemasını ve bekleme sürelerini bozar. | Bir dilim çalışırken gelen yeni süreçler, kuyruğa dönen sürecin önüne alındı. |
| 5 | **Girişlerin bozulması:** Harf, negatif sayı veya sıfır burst girilebilir. | Algoritmalar `ValueError` fırlatır; ana program girişleri doğrular ve hatalı girişte yeniden sorar. |
| 6 | **FIFO'nun Gantt çıktısının hizasının kayması.** Zaman değerleri iki haneli olunca (ör. 16, 22) sayılar çubuklarla hizalanmıyordu, çünkü hücre genişliği yalnızca süreç adına göre hesaplanıyordu. | Her hücrenin genişliği hem süreç adına hem de zaman değerinin hane sayısına göre belirlenecek şekilde değiştirildi. Uzun süreç adları ve `IDLE` kayıtlarıyla yeniden denendi. |
| 7 | **Python'un bazı bilgisayarlarda kurulu olmaması veya komutun tanınmaması** (Windows'ta `python` komutu Microsoft Store'a yönlendiriyordu). | Python'un python.org üzerinden "PATH'e ekle" seçeneğiyle kurulması gerektiği ve alternatif olarak `py` komutunun kullanılabileceği README'ye yazıldı. |
| 8 | **GitHub'dan zip olarak indirilen klasörün Git deposu olmaması.** Bu klasörde `git commit` ve `git push` çalışmıyordu. | Çalışma için depo `git clone` ile klonlandı; değişikliklerden önce `git pull` ile depo güncellendi. |
| 9 | **Windows ve Linux satır sonu farkları.** Dosyalar yalnızca satır sonu farkı nedeniyle tamamen değişmiş görünüyor, gereksiz büyük farklar oluşuyordu. | Satır sonları tek biçime getirildi ve yalnızca gerçekten değiştirilen dosyalar commit'e eklendi. |
| 10 | **Testlerin her seferinde elle çalıştırılması ve atlanma riski.** | GitHub Actions ile testler her gönderimde ve Pull Request'te otomatik çalışır hale getirildi. |

---

## 8. Sonuç

Bu projede FIFO, SJF ve Round Robin algoritmaları Python ile ayrı modüller olarak geliştirilmiş, ortak bir veri sözleşmesi sayesinde tek bir ana programda birleştirilmiştir. Program, kullanıcıdan alınan süreçleri seçilen algoritmayla zamanlamakta; sonuçları tablo ve Gantt şeması olarak göstermekte ve algoritmaları aynı veri üzerinde karşılaştırabilmektedir.

Yapılan testlerde:

- Bekleme ve tamamlanma süreleri formüllerle tutarlı ve doğru hesaplanmıştır.
- CPU'nun boşta kalma durumları, eşit burst süreleri ve hatalı girişler doğru yönetilmiştir.
- Üç algoritma ortak sözleşmeye uymuş, otomatik testlerin tamamı başarıyla geçmiştir.

Karşılaştırma sonuçları, dersteki teorik beklentiyle uyumludur: SJF ortalama bekleme süresini en aza indirir, FIFO uzun süreçler karşısında konvoy etkisinden zarar görür, Round Robin ise ortalama süre bakımından geride kalsa da adil bir CPU paylaşımı sağlar.

Proje, süreç zamanlama algoritmalarının yalnızca teorik olarak değil, uygulamada nasıl çalıştığını ve hangi durumda hangisinin tercih edilmesi gerektiğini görmemizi sağlamıştır. Ayrıca ortak veri formatı belirleme, Git ve GitHub ile ekip çalışması, otomatik test yazma ve rapor hazırlama konularında da pratik deneyim kazandırmıştır.

### Olası geliştirmeler

- Kesintili (preemptive) SJF, yani SRTF sürümünün eklenmesi.
- Öncelik tabanlı (priority) zamanlama algoritmasının eklenmesi.
- Gantt şemasının grafik arayüzle (ör. `tkinter` veya `matplotlib`) gösterilmesi.
- Bağlam değiştirme süresinin simülasyona dahil edilmesi.

---

## 9. Kurulum ve Çalıştırma

Ayrıntılı kurulum adımları için `README.md` dosyasına bakınız. Kısaca:

```bash
python main.py                                         # Ana program
python -m unittest discover -s . -p "test_main.py" -v  # Entegrasyon testleri
python algorithms/fifo.py                              # FIFO testleri
python algorithms/sjf.py                               # SJF testleri
python algorithms/round_robin.py                       # Round Robin testleri
```
