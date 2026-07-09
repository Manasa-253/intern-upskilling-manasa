# Module 1 – Foundations & Tooling

## Objective
This module demonstrates how to run pretrained AI models for Computer Vision and Natural Language Processing.

## Files

### detect.py
Runs YOLOv8n object detection on all images inside the `images` folder and saves annotated outputs.

### llm_infer.py
Loads the Hugging Face DistilGPT-2 model and generates text from a prompt.

## Requirements

```bash
pip install -r requirements.txt
```

## Run Object Detection

```bash
python module1/detect.py
```

## Run LLM Inference

```bash
python module1/llm_infer.py
```