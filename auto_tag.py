from ultralytics import YOLO
import os, pandas as pd

frames_dir = "frames"
model = YOLO("yolov8n.pt")  # small pre-trained model
labels = []

for f in sorted(os.listdir(frames_dir)):
    path = os.path.join(frames_dir, f)
    results = model(path)
    cls_names = [model.names[int(c)] for c in results[0].boxes.cls]
    if any(n == "person" for n in cls_names):
        label = "bad_guy"
    elif any(n in ["car", "truck", "bus", "motorbike"] for n in cls_names):
        label = "vehicle"
    else:
        label = "normal"
    labels.append({"filename": f, "label": label})

pd.DataFrame(labels).to_csv("annotations.csv", index=False)
print("Auto-tagging complete → annotations.csv created")
