🚦 Akıllı Trafik İstihbarat Paneli (Smart Traffic Intelligence Panel)

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)
![YOLO](https://img.shields.io/badge/YOLOv11-Ultralytics-orange.svg)
![NumPy](https://img.shields.io/badge/NumPy-Data_Processing-lightblue.svg)

Akıllı Trafik İstihbarat Paneli, video akışları üzerinden gerçek zamanlı olarak araç markalarını (logolar üzerinden) tespit eden, takip eden ve sayan gelişmiş bir bilgisayarlı görü (Computer Vision) sistemidir. Geleneksel "çizgi geçişi" mantığı yerine, otonom **"Ekrandan Çıkış (Exit-Logic)"** algoritması kullanarak araçları yalnızca bir kez sayar ve anlık trafik/envanter verisi üretir.

## 🚀 Projenin Amacı ve Çözdüğü Problem
Sadece nesneleri algılamakla kalmayıp, bu algılamaları **anlamlı istatistiksel verilere** dönüştürmek amacıyla geliştirilmiştir. Otopark envanter yönetimi, otoyol marka yoğunluğu analizi veya akıllı şehir sistemleri için veri toplama aracı olarak kullanılabilir.

## ✨ Temel Özellikler

* **Yüksek Çözünürlüklü Logo Tespiti:** YOLOv11m (Medium) modeli ile küçük nesne (araç logosu) tespiti için optimize edilmiştir (`imgsz=800/1024`).
* **Benzersiz Araç Takibi (Object Tracking):** Tespit edilen her araca benzersiz bir kimlik (ID) atanır ve ekrandaki rotası (track_history) poligon çizgilerle görselleştirilir.
* **Kusursuz Sayma Algoritması:** Python "Set (Küme)" mantığı kullanılarak geçmiş ve güncel ID'ler karşılaştırılır. Sistem, ekranı terk eden araçları tespit eder (Hayalet Araç Problemi çözülmüştür) ve sayacı günceller.
* **Canlı Gösterge Paneli (HUD):** Ekranın sol üst köşesinde, geçen araç markalarının sayısını anlık olarak gösteren şeffaf bir istihbarat paneli bulunur.
* **Dinamik Bellek Yönetimi:** RAM şişmelerini önlemek amacıyla, ekrandan çıkan araçlar hafızadan (Dictionary) güvenli bir şekilde silinir.

## 🛠️ Kullanılan Teknolojiler

* **Yapay Zeka & Derin Öğrenme:** `ultralytics` (YOLOv11)
* **Görüntü İşleme:** `OpenCV` (cv2)
* **Veri Manipülasyonu:** `NumPy`, `Collections` (defaultdict)
* **Algoritma Mimarisi:** Python Native (Sets, Dictionaries, State Management)

## ⚙️ Kurulum ve Çalıştırma

**1. Depoyu Klonlayın**
```bash
git clone [https://github.com/windlok/Akilli_Trafik_Istihbarat_Paneli.git](https://github.com/windlok/Akilli_Trafik_Istihbarat_Paneli.git)
cd Akilli_Trafik_Istihbarat_Paneli

```

**2. Gerekli Kütüphaneleri Yükleyin**

```bash
pip install ultralytics opencv-python numpy

```

**3. Modeli ve Videoyu Ekleyin**

* Eğitilmiş modelinizi (`best.pt`) ve analiz edilecek videoyu (`test.mp4`) projenin ana dizinine yerleştirin.

**4. Sistemi Ateşleyin**

```bash
python main.py

```

*(Çıkış yapmak için videonun üzerindeyken `q` tuşuna basabilirsiniz.)*

## 🧠 Algoritma Nasıl Çalışır? (Exit-Logic)

1. **Algılama ve Fişleme:** YOLO, her karede logoları bulur. Sisteme o an giren araçların markası, benzersiz ID'leri ile bir sözlükte (Dictionary) eşleştirilir.
2. **Küme Farkı (Set Difference):** Sistem sürekli olarak `Geçmiş ID'ler - Şu Anki ID'ler` formülünü hesaplar.
3. **Sayım ve Temizlik:** Çıkan bir ID tespit edildiğinde, hafızadan markası sorgulanır, sayaç artırılır ve sistem hafızasından silinerek kaynaklar serbest bırakılır.




Projeni GitHub'a bu şekilde taşıdığında hem kod kaliteni hem de sistemi tasarlama mantığını mükemmel bir şekilde yansıtmış olacaksın. Ellerine sağlık komutan!

```
