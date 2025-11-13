from ultralytics import YOLO
from tqdm import tqdm
import time

def main():
    # Konfigurasi training
    config = {
        "data": "D:/CompVis/fire-detection/notebook/Dataset/fire_dataset2/data.yaml",
        "epochs": 50,
        "imgsz": 320,
        "batch": 2,
        "name": "fire_detection_model",
        "device": 0  # 0 = GPU, 'cpu' kalau tanpa GPU
    }

    print("🚀 Memulai training model YOLOv8...")
    model = YOLO("yolov8n.pt")

    start_time = time.time()

    # Training hanya 1x, biarkan YOLO handle semua epoch
    results = model.train(
        data=config["data"],
        epochs=config["epochs"],
        imgsz=config["imgsz"],
        batch=config["batch"],
        name=config["name"],
        device=config["device"],
        verbose=True,  # tampilkan ringkasan training
        exist_ok=True
    )

    elapsed = time.time() - start_time
    print(f"\n✅ Training selesai dalam {elapsed/60:.1f} menit!")

if __name__ == "__main__":
    main()