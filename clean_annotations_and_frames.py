import pandas as pd
import os
import shutil

ANNOTATION_FILE = "annotations.csv"
FRAMES_DIR = "frames"

# Load the annotation CSV
df = pd.read_csv(ANNOTATION_FILE)

# Find frames labeled "normal"
normal_frames = df[df["label"] == "normal"]["filename"].tolist()

print(f"Found {len(normal_frames)} normal frames. Deleting them...")

# Delete each frame file that is labeled "normal"
for f in normal_frames:
    path = os.path.join(FRAMES_DIR, f)
    if os.path.exists(path):
        os.remove(path)

# Create a filtered dataframe with all non-normal entries
filtered_df = df[df["label"] != "normal"]

# Save the cleaned annotations
filtered_df.to_csv("annotations_filtered.csv", index=False)

print(f"Kept {len(filtered_df)} annotated frames.")
print("Deleted all frames labeled 'normal'.")
print("Saved cleaned annotations → annotations_filtered.csv")
