from collections import defaultdict
from ultralytics import YOLO
import cv2
import numpy as np

model_path = 'best.pt'
video_path = 'test.mp4'
width = 1280
height = 720

toplam_araclar = {
    "Audi": 0,
    "BMW": 0,
    "Chevrolet": 0,
    "Hyundai": 0,
    "KIA": 0,
    "Mercedes": 0,
    "Nissan": 0,
    "Toyota": 0,
    "Volkswagen": 0
}

araclar ={
    0 : "Audi",
    1 : "BMW",
    2 : "Chevrolet",
    3 : "Hyundai",
    4 : "KIA",
    5 : "Mercedes",
    6 : "Nissan",
    7 : "Toyota",
    8 : "Volkswagen"
}


model = YOLO(model_path)

cap = cv2.VideoCapture(video_path)

track_history = defaultdict(lambda: [])

gecmis_track_ids = set()
id_marka_hafiza = {}

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break # Video bittiyse döngüden çık
        
    frame = cv2.resize(frame, (width, height))
    
    # Çakışmayı önlemek için show=False kullanıyoruz
    result = model.track(frame, persist=True, show=False)[0]

    # 🚨 KRİTİK DÜZELTME: Her kareye başlarken bu küme SIFIRLANMALI!
    suanki_idler = set()

    # Sadece ekranda geçerli bir kutu ve ID varsa içeri gir
    if result.boxes is not None and result.boxes.id is not None:
        boxes = result.boxes.xyxy.cpu()
        track_ids = result.boxes.id.cpu().tolist()
        class_ids = result.boxes.cls.cpu().tolist()
        
        # Ekrandaki araçları kümeye al
        suanki_idler = set(track_ids)

        # YOLO'nun kendi kutularını çizdir
        frame = result.plot()

        for box, track_id, class_id in zip(boxes, track_ids, class_ids):
            x, y, x2, y2 = map(int, box)
            
            # İz (Track) Çizgilerini oluştur
            track = track_history[track_id]
            track.append((float(x), float(y), float(x2), float(y2)))
            if len(track) > 10:
                track.pop(0)

            points = np.hstack(track).astype(np.int32).reshape(-1, 1, 2)
            cv2.polylines(frame, [points], False, (0, 255, 0), 2)
            
            # Aracın markasını hafızaya al (Fişle)
            id_marka_hafiza[track_id] = araclar[int(class_id)]

    # --- SAYMA ALGORİTMASI (IF BLOĞUNUN DIŞINDA!) ---
    cikan_idler = gecmis_track_ids - suanki_idler
    
    for cikan_id in cikan_idler:
        marka = id_marka_hafiza.get(cikan_id, "Unknown")
        if marka in toplam_araclar:
            toplam_araclar[marka] += 1
            print(f"🚨 HEDEF ÇIKTI: {marka} (ID: {cikan_id}) | Toplam {marka}: {toplam_araclar[marka]}")
        
        # Araba çıktı, RAM'de yer tutmasın diye hafızadan güvenle sil
        id_marka_hafiza.pop(cikan_id, None)

    # Zaman Makinesi: Gelecek kare için şu anı geçmiş yap
    gecmis_track_ids = suanki_idler

    # --- 📊 HUD (CANLI SKOR TABLOSU) ---
    # Ekranın sol üst köşesine geçen araçların sayısını yazdırıyoruz
    y_koordinat = 30
    cv2.putText(frame, "--- CANLI TRAFIK RAPORU ---", (10, y_koordinat), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    for marka, sayac in toplam_araclar.items():
        if sayac > 0: # Sadece 0'dan büyük olan (geçen) markaları ekrana bas
            y_koordinat += 30
            cv2.putText(frame, f"{marka}: {sayac}", (10, y_koordinat), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    # Videoyu Ekrana Ver
    cv2.imshow('Akilli Trafik Istihbarat Paneli', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()