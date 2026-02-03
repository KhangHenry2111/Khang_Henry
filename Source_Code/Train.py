from ultralytics import YOLO

def main():
    model = YOLO("yolov8n.pt") 

    model.train(
        data="D:/DoAnHocSau/dataset/data.yaml",
        epochs=100,
        imgsz=640,
        batch=16,
        lr0=0.01,
        optimizer="SGD",
        device=0  
    )

if __name__ == "__main__":
    main()
