from ultralytics import YOLO
from pathlib import Path

# Load pretrained YOLOv8n model
model = YOLO("yolov8n.pt")

# Folder containing images
image_folder = Path("module1/images")

# Process every image in the folder
for image in image_folder.glob("*"):
    print(f"Processing: {image.name}")

    model(
        source=str(image),
        save=True,
        project="module1/output",
        name="results",
        exist_ok=True
    )

print("All images processed successfully!")