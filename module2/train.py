from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model.train(
    data="data.yaml",
    epochs=1,
    imgsz=320,
    batch=2,
    project="module2",
    name="helmet_training"
)

print("Training completed!")