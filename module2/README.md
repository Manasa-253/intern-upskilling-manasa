# Module 2 – Safety Helmet Detection using YOLOv8

## Objective
Train a custom YOLOv8 model to detect workers wearing safety helmets.

## Dataset
- Source: Roboflow
- Classes: Helmet-and-Mask
- Train, Validation and Test images included.

## Technologies Used
- Python
- YOLOv8 (Ultralytics)
- OpenCV
- Roboflow Dataset

## Project Structure

module2/
├── train/
├── valid/
├── test/
├── data.yaml
├── train.py
└── README.md

## Training Parameters

- Model: YOLOv8n
- Epochs: 1
- Image Size: 320
- Batch Size: 2

## Output

Training generates:

- Trained weights
- Detection metrics
- Precision & Recall
- mAP score
- Confusion Matrix
- Labels visualization

Results are saved inside:

module2/runs/detect/

## Learning Outcome

Successfully trained a custom object detection model using YOLOv8 on a safety helmet dataset.

