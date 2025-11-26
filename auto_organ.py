import os
import shutil

images_dir = "frames"
dataset_root = "dataset"

train_files = [
    "segment_0000_0001",
    "segment_0001_0001",
    "segment_0002_0001",
    "segment_0003_0001",
    "segment_0004_0001",
    "segment_0005_0001",
    "segment_0006_0001",
]

val_files = [
    "segment_0007_0001",
    "segment_0008_0001",
]

test_files = [
    "segment_0009_0001",
]

folders = [
    f"{dataset_root}/images/train",
    f"{dataset_root}/images/val",
    f"{dataset_root}/images/test",
    f"{dataset_root}/labels/train",
    f"{dataset_root}/labels/val",
    f"{dataset_root}/labels/test"
]

for f in folders:
    os.makedirs(f, exist_ok=True)

def move_images(file_list, subset):
    for name in file_list:
        img = f"{name}.jpg"
        src_img = os.path.join(images_dir, img)
        dst_img = os.path.join(dataset_root, "images", subset, img)
        if os.path.exists(src_img):
            shutil.copy(src_img, dst_img)

move_images(train_files, "train")
move_images(val_files, "val")
move_images(test_files, "test")

yaml_content = """train: dataset/images/train
val: dataset/images/val
test: dataset/images/test

nc: 2
names: [ "bad_guy", "vehicle" ]
"""

with open("data.yaml", "w") as f:
    f.write(yaml_content)
