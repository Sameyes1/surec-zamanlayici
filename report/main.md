# Arayüz, Gantt Şeması ve Entegrasyon – Rapor Bölümü

| | |
|---|---|
| **Ders** | İşletim Sistemleri |
| **Bölüm** | Bilgisayar Mühendisliği |
| **Hazırlayan** | Can Şahinkayası |
| **Okul No** | 1240606038 |
| **Proje** | Basit Süreç Zamanlayıcı (Grup Ödevi) |
| **Görev** | 4. Kişi – Arayüz, Gantt Şeması ve Entegrasyon |
| **Ana Dosya** | `main.py` |

## 1. Giriş

Bu rapor bölümünde, Basit Süreç Zamanlayıcı grup projesinde üstlenilen arayüz, Gantt şeması ve entegrasyon çalışmaları açıklanmaktadır.

Çalışmanın temel amacı, grup üyeleri tarafından geliştirilen FIFO (FCFS), SJF ve Round Robin algoritmalarını **tek bir ana program** üzerinden kullanılabilir hâle getirmektir. Bu doğrultuda kullanıcıdan süreç bilgileri alınmış, seçilen algoritma çalıştırılmış, sonuçlar tablo biçiminde gösterilmiş ve süreçlerin çalışma sırasını açıklayan Gantt şeması oluşturulmuştur.

Algoritmaların kendi çalışma mantıkları değiştirilmemiş; mevcut fonksiyonlar `main.py` dosyasında bir araya getirilmiştir.

### Çalışmanın temel hedefleri

| No | Hedef | Açıklama |
|----|-------|----------|
| 1 | Kullanıcı arayüzü | Algoritma seçimini sağlayan ana menüyü oluşturmak |
| 2 | Veri girişi | Süreç sayısı, geliş zamanı ve CPU çalışma süresini almak |
| 3 | Entegrasyon | Üç algoritmayı ortak ana programdan çalıştırmak |
| 4 | Sonuç gösterimi | Süreç sonuçlarını düzenli bir tabloda sunmak |
| 5 | Gantt şeması | Süreçlerin çalışma aralıklarını zaman çizelgesinde göstermek |
| 6 | Karşılaştırma | Algoritmaların ortalama sürelerini karşılaştırmak |
| 7 | Test | Girdi kontrollerini ve algoritmaların birlikte çalışmasını doğrulamak |

## 2. Görev Kapsamı ve Dosya Yapısı

Bu bölümde yalnızca ana program, kullanıcı arayüzü, Gantt gösterimi ve algoritmaların entegrasyonu ele alınmıştır.

### Kullanılan dosyalar

| Dosya / Modül | Görevi |
|---------------|--------|
| `main.py` | Ana menü, veri girişi, sonuçların gösterimi ve entegrasyon |
| `algorithms/fifo.py` | FIFO (FCFS) algoritması |
| `algorithms/sjf.py` | SJF algoritması |
| `algorithms/round_robin.py` | Round Robin algoritması |
| `test_main.py` | Ana programın entegrasyon testleri |
| `.github/workflows/tests.yml` | GitHub Actions üzerinden otomatik test çalıştırma |

### Ana programın genel çalışma akışı

```mermaid
flowchart TD
    A([Program başlatılır]) --> B[Ana menü gösterilir]
    B --> C{Kullanıcı seçimi}
    C -->|1| D[FIFO]
    C -->|2| E[SJF]
    C -->|3| F[Round Robin]
    C -->|4| G[Üç algoritmayı karşılaştır]
    C -->|0| H([Programdan çıkış])
    D --> I[Süreç bilgileri alınır]
    E --> I
    F --> I
    G --> I
    I --> J[Seçilen algoritma veya algoritmalar çalıştırılır]
    J --> K[Sonuç tablosu oluşturulur]
    K --> L[Gantt şeması gösterilir]
    L --> B
```

## 3. Kullanıcı Arayüzü

Kullanıcı etkileşimi `main.py` içerisinde oluşturulan **metin tabanlı menü** üzerinden sağlanmaktadır. Program açıldığında kullanıcıya algoritma seçimi için aşağıdaki seçenekler sunulur.

### Ana menü seçenekleri

| Seçim | Menü işlemi | İşlevi |
|-------|-------------|--------|
| `1` | FIFO (FCFS) | FIFO algoritmasını çalıştırır. |
| `2` | SJF | SJF algoritmasını çalıştırır. |
| `3` | Round Robin | Quantum değeriyle Round Robin algoritmasını çalıştırır. |
| `4` | Tüm algoritmaları karşılaştır | Üç algoritmayı aynı süreç listesiyle çalıştırır. |
| `0` | Çıkış | Programı sonlandırır. |

### Arayüzün çalışma sırası

1. Program başlatılır ve ana menü ekrana yazdırılır.
2. Kullanıcı çalıştırmak istediği algoritmayı seçer.
3. Süreç sayısı ve süreç bilgileri alınır.
4. Seçilen algoritma çalıştırılır.
5. Sonuç tablosu ve Gantt şeması gösterilir.
6. Program tekrar ana menüye döner.

> **Arayüz türü:** Projede masaüstü penceresi yerine terminal üzerinden çalışan, seçenekleri açıkça belirtilmiş metin tabanlı bir kullanıcı arayüzü kullanılmıştır.

## 4. Süreç Bilgilerinin Alınması

Süreç bilgileri `surecleri_al()` fonksiyonu ile kullanıcıdan alınır. Girilen bilgiler, algoritmaların ortak giriş biçimine uygun olarak sözlüklerden oluşan bir liste hâline getirilir.

### Kullanıcıdan alınan bilgiler

| Parametre | Açıklama | Giriş koşulu |
|-----------|----------|--------------|
| Süreç sayısı | Programa eklenecek süreç adedi | Pozitif tam sayı |
| PID | Sürecin kimliği (P1, P2 vb.) | Program tarafından oluşturulur |
| Arrival | Sürecin sisteme geliş zamanı | Negatif olamaz |
| Burst | Sürecin CPU çalışma süresi | Sıfırdan büyük olmalıdır |
| Quantum | Round Robin zaman dilimi | Pozitif tam sayı |

### Süreç veri yapısı

Her süreç aşağıdaki biçimde temsil edilir:

```python
{
    "pid": "P1",
    "arrival": 0,
    "burst": 5
}
```

| Alan | Anlamı |
|------|--------|
| `pid` | Sürecin kimliği |
| `arrival` | Sürecin geliş zamanı |
| `burst` | CPU üzerinde ihtiyaç duyduğu çalışma süresi |

Bu ortak veri yapısı sayesinde aynı süreç listesi FIFO, SJF ve Round Robin algoritmalarına gönderilebilir.

## 5. Algoritmaların Entegrasyonu

Algoritmalar kendi modüllerinde tutulmakta, ana programda ise ilgili fonksiyonlar içe aktarılmaktadır.

```python
from algorithms.fifo import fifo
from algorithms.sjf import sjf
from algorithms.round_robin import round_robin
```

`algoritma_calistir()` fonksiyonu, kullanıcının menüde yaptığı seçime göre ilgili algoritmayı çağırır. Round Robin algoritması için ayrıca quantum değeri alınır.

### Entegrasyonda kullanılan fonksiyonlar

| Fonksiyon | Görevi |
|-----------|--------|
| `surecleri_al()` | Kullanıcıdan süreç bilgilerini alır. |
| `algoritma_calistir()` | Seçilen algoritmayı çalıştırır. |
| `sonuclari_goster()` | Algoritma sonuçlarını ortak gösterim akışına aktarır. |
| `tablo_goster()` | Süreç sonuçlarını tablo hâlinde yazdırır. |
| `gantt_goster()` | Gantt zaman çizelgesini oluşturur. |
| `quantum_al()` | Round Robin için quantum değerini alır. |
| `karsilastir()` | Üç algoritmanın sonuçlarını karşılaştırır. |

### Ortak sonuç yapısı

Algoritmaların sonuçları ana programda iki temel bölüm üzerinden işlenir:

| Sonuç | İçerik |
|-------|--------|
| `results` | Süreçlerin başlama, tamamlanma, bekleme ve turnaround bilgileri |
| `gantt` | Süreç kimliği ile başlangıç ve bitiş zamanlarından oluşan zaman aralıkları |

Bu ortak sonuç yapısı sayesinde farklı algoritmaların çıktıları aynı tablo ve Gantt gösterim fonksiyonlarıyla sunulmaktadır.

## 6. Sonuç Tablosu ve Hesaplamalar

`tablo_goster()` fonksiyonu, algoritmalardan dönen süreç bilgilerini düzenli sütunlar hâlinde ekrana yazdırır.

### Sonuç tablosu alanları

| Sütun | Açıklama |
|-------|----------|
| PID | Sürecin kimliği |
| Geliş | Sürecin sisteme geliş zamanı |
| Burst | CPU çalışma süresi |
| Başlama | Sürecin ilk çalışmaya başladığı zaman |
| Bitiş | Sürecin CPU çalışmasının tamamlandığı zaman |
| Bekleme | Sürecin hazır durumda beklediği toplam süre |
| Tamamlanma (Turnaround) | Geliş zamanından tamamlanma zamanına kadar geçen süre |

### Kullanılan hesaplama formülleri

| Ölçüt | Formül |
|-------|--------|
| Tamamlanma zamanı | Sürecin CPU çalışmasının bittiği zaman |
| Turnaround süresi | Tamamlanma zamanı − Geliş zamanı |
| Bekleme süresi | Turnaround süresi − Burst süresi |
| Ortalama bekleme süresi | Bekleme süreleri toplamı / Süreç sayısı |
| Ortalama turnaround süresi | Turnaround süreleri toplamı / Süreç sayısı |

Bu hesaplamalar her algoritmanın sonuçları için ayrı ayrı yapılır. Böylece kullanıcı süreç bazındaki değerleri ve genel ortalamaları birlikte inceleyebilir.

## 7. Gantt Şemasının Oluşturulması

Gantt şeması, işlemcinin hangi zaman aralığında hangi süreci çalıştırdığını gösteren zaman çizelgesidir. Projede bu gösterim `gantt_goster()` fonksiyonu ile metin tabanlı olarak oluşturulmuştur.

### Gantt verisinin yapısı

Her Gantt kaydı `(pid, start, end)` biçimindedir.

| Alan | Açıklama |
|------|----------|
| `pid` | Çalışan sürecin kimliği |
| `start` | Çalışmanın başladığı zaman |
| `end` | Çalışmanın bittiği zaman |
| `IDLE` | İşlemcinin boşta kaldığı aralık |

### Şemanın oluşturulma aşamaları

1. Algoritmadan dönen Gantt listesi alınır.
2. Her süreç için başlangıç ve bitiş zamanları okunur.
3. Süreç kimliği ilgili kutunun ortasında gösterilir.
4. İşlemcinin boşta kaldığı aralıklar `IDLE` olarak belirtilir.
5. Zaman değerleri kutuların altına yazdırılır.
6. Süreçlerin zaman aralıkları ayrıca listelenir.

### Örnek Gantt çıktısı

Aşağıdaki çıktı, programın gerçek çalışmasından alınmıştır. Süreçler: P1 (geliş 0, burst 3), P2 (geliş 4, burst 2), P3 (geliş 7, burst 4); FIFO algoritması.

```
+-------+-------+-------+-------+-------+
|  P1   | IDLE  |  P2   | IDLE  |  P3   |
+-------+-------+-------+-------+-------+
0       3       4       6       7      11

Zaman araliklari:
0 - 3: P1
3 - 4: IDLE
4 - 6: P2
6 - 7: IDLE
7 - 11: P3
```

| Zaman aralığı | İşlemci durumu |
|---------------|----------------|
| 0 – 3 | P1 çalışır |
| 3 – 4 | CPU boşta (`IDLE`) |
| 4 – 6 | P2 çalışır |
| 6 – 7 | CPU boşta (`IDLE`) |
| 7 – 11 | P3 çalışır |

Bu gösterim sayesinde süreçlerin hangi zaman aralıklarında çalıştığı ve işlemcinin hangi aralıklarda boşta kaldığı takip edilebilir.

## 8. Algoritmaların Karşılaştırılması

`karsilastir()` fonksiyonu, aynı süreç listesini FIFO, SJF ve Round Robin algoritmalarına göndererek sonuçların karşılaştırılmasını sağlar.

### Karşılaştırma adımları

1. Kullanıcıdan süreç bilgileri alınır.
2. Round Robin için quantum değeri istenir.
3. Aynı süreç listesi FIFO algoritmasına gönderilir.
4. Aynı süreç listesi SJF algoritmasına gönderilir.
5. Aynı süreç listesi Round Robin algoritmasına gönderilir.
6. Her algoritmanın ortalama bekleme ve turnaround süreleri hesaplanır.
7. Karşılaştırma tablosu ve algoritmaların ayrıntılı sonuçları gösterilir.

### Karşılaştırma ölçütleri

| Ölçüt | Değerlendirme amacı |
|-------|---------------------|
| Ortalama bekleme süresi | Süreçlerin hazır kuyruğunda ortalama ne kadar beklediğini gösterir. |
| Ortalama turnaround süresi | Süreçlerin gelişinden tamamlanmasına kadar geçen ortalama süreyi gösterir. |

Aynı süreç listesi kullanıldığı için algoritmaların sonuçları ortak bir iş yükü üzerinden incelenebilir.

### Örnek karşılaştırma çıktısı

Süreçler: P1 (geliş 0, burst 5), P2 (geliş 1, burst 3), P3 (geliş 2, burst 1); Round Robin quantum = 2.

| Algoritma | Ort. bekleme süresi | Ort. tamamlanma süresi |
|-----------|---------------------|------------------------|
| FIFO (FCFS) | 3.33 | 6.33 |
| SJF | **2.67** | **5.67** |
| Round Robin | 3.33 | 6.33 |

Bu örnekte SJF, kısa süreci (P3) öne alarak en düşük ortalama değerleri vermiştir.

## 9. Hata Yönetimi

Kullanıcıdan alınan bilgilerin kontrol edilmesi ve hatalı girişlerin yönetilmesi amacıyla `try-except` yapıları kullanılmıştır.

### Girdi kontrolleri

| Hatalı giriş | Programın davranışı |
|--------------|---------------------|
| Süreç sayısına harf girilmesi | Geçerli bir tam sayı istenir. |
| Süreç sayısının sıfır veya negatif olması | Süreç sayısının en az 1 olması gerektiği belirtilir. |
| Negatif geliş zamanı | Geliş zamanının negatif olamayacağı belirtilir. |
| Sıfır veya negatif burst | Çalışma süresinin sıfırdan büyük olması gerektiği belirtilir. |
| Geçersiz quantum | Pozitif bir tam sayı istenir. |
| Geçersiz menü seçimi | Kullanıcı uyarılır ve menü yeniden gösterilir. |

Ana programda `ValueError` ve beklenmeyen hatalar yakalanarak kullanıcıya mesaj verilir. Böylece hatalı girişlerin program akışını kesintiye uğratması önlenmeye çalışılır.

## 10. Test Sonuçları

Arayüz ve entegrasyon bölümünün doğru çalışmasını kontrol etmek amacıyla entegrasyon testleri ve algoritma modüllerinin kendi testleri yürütülmüştür.

### Entegrasyon testleri

`test_main.py` dosyasında dört test bulunmaktadır.

| Test No | Kontrol edilen durum | Sonuç |
|---------|----------------------|-------|
| 1 | FIFO algoritmasının beklenen sonuç yapısını döndürmesi | **Başarılı** |
| 2 | SJF algoritmasının beklenen sonuç yapısını döndürmesi | **Başarılı** |
| 3 | Round Robin algoritmasının beklenen sonuç yapısını döndürmesi | **Başarılı** |
| 4 | Geçersiz quantum değerinin hata oluşturması | **Başarılı** |

Testler şu komutla çalıştırılır:

```bash
python -m unittest discover -s . -p "test_main.py" -v
```

Her test ayrıca şunları denetler: sonuç listesindeki her süreç için gerekli alanların bulunması, bekleme sürelerinin negatif olmaması ve Gantt şemasındaki toplam çalışma süresinin (IDLE hariç) süreçlerin toplam burst süresine eşit olması.

### Algoritma modüllerinin testleri

| Modül | Test sonucu |
|-------|-------------|
| `algorithms/fifo.py` | Başarılı |
| `algorithms/sjf.py` | Başarılı |
| `algorithms/round_robin.py` | Başarılı |
| `test_main.py` | 4 test başarılı |

### Manuel çalışma kontrolleri

| Kontrol | İncelenen özellik |
|---------|-------------------|
| Menü seçenekleri | FIFO, SJF, Round Robin ve karşılaştırma seçenekleri |
| Hatalı giriş | Geçersiz giriş sonrasında uyarı verilmesi |
| CPU boşta kalması | Gantt verisinde `IDLE` aralıklarının gösterilmesi |
| Sonuç gösterimi | Süreç tablosu ve ortalama değerlerin yazdırılması |
| Menüye dönüş | İşlem sonrasında ana menü akışının devam etmesi |

### Örnek sonuç tablosu

Süreçler: P1 (geliş 0, burst 3), P2 (geliş 4, burst 2), P3 (geliş 7, burst 4); FIFO.

| Süreç | Geliş | Burst | Başlama | Bitiş | Bekleme | Tamamlanma |
|-------|-------|-------|---------|-------|---------|------------|
| P1 | 0 | 3 | 0 | 3 | 0 | 3 |
| P2 | 4 | 2 | 4 | 6 | 0 | 2 |
| P3 | 7 | 4 | 7 | 11 | 0 | 4 |

- Ortalama bekleme süresi: **0.00**
- Ortalama tamamlanma süresi: **3.00**

Süreçler birbirinden önce bittiği için hiçbiri beklememiştir; aradaki boşluklar Gantt şemasında `IDLE` olarak gösterilmiştir.

> **Test kapsamı notu:** Entegrasyon test dosyasındaki dört test ve algoritma modüllerinin kendi testleri başarılı olarak çalıştırılmıştır. Gantt şemasında zaman değerleri iki haneli olduğunda (ör. 11) son değerin hizası bir karakter kayabilmektedir. Farklı terminal genişliklerinde görsel kontrol ayrıca yapılabilir.

## 11. Avantajlar ve Sınırlamalar

**Avantajlar**
- Üç algoritma tek bir menüden, aynı süreç listesiyle çalıştırılabilir; algoritmalar karşılaştırılabilir.
- Ortak veri yapısı sayesinde yeni bir algoritma eklemek için ana programda yalnızca küçük bir değişiklik gerekir.
- Girdi kontrolleri sayesinde hatalı girişler programı durdurmaz.
- Ek kütüphane gerektirmez; her bilgisayarda Python ile çalışır.

**Sınırlamalar**
- Arayüz metin tabanlıdır; grafik pencere veya renkli Gantt çizelgesi yoktur.
- Süreç bilgileri her çalıştırmada elle girilir; dosyadan okuma desteği yoktur.
- Gantt şemasında iki haneli zaman değerlerinde küçük hizalama kaymaları olabilir.

## 12. Sonuç

Bu görev kapsamında FIFO, SJF ve Round Robin algoritmaları `main.py` üzerinden ortak bir kullanıcı arayüzüne entegre edilmiştir. Süreç bilgilerinin alınması, giriş kontrollerinin yapılması, sonuçların tablo hâlinde gösterilmesi, Gantt şemasının oluşturulması ve algoritmaların ortalama performans değerlerinin karşılaştırılması sağlanmıştır.

### Tamamlanan çalışmalar

| Çalışma | Durum |
|---------|-------|
| Ana menü ve kullanıcı arayüzü | Tamamlandı |
| Süreç bilgilerinin alınması | Tamamlandı |
| FIFO, SJF ve Round Robin entegrasyonu | Tamamlandı |
| Süreç sonuç tablosu | Tamamlandı |
| Gantt şeması gösterimi | Tamamlandı |
| Algoritma karşılaştırma bölümü | Tamamlandı |
| Girdi kontrolleri ve hata yönetimi | Tamamlandı |
| Entegrasyon testleri | Başarılı |

### Genel değerlendirme

Yapılan çalışmalar sonucunda kullanıcı, üç farklı zamanlama algoritmasını aynı program üzerinden çalıştırabilir ve sonuçlarını ortak bir formatta inceleyebilir. Böylece algoritma modülleri ile kullanıcı etkileşimini sağlayan ana program bir araya getirilmiştir.
