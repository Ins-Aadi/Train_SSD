import os
import shutil

DATASET_PATH = "dataset"
IMAGES_DIR = "images"
ANNOTATIONS_DIR = "annotations"

# Create folders if not exist
os.makedirs(IMAGES_DIR, exist_ok=True)
os.makedirs(ANNOTATIONS_DIR, exist_ok=True)

for class_name in os.listdir(DATASET_PATH):
    class_folder = os.path.join(DATASET_PATH, class_name)

    if not os.path.isdir(class_folder):
        continue

    for file in os.listdir(class_folder):
        source_path = os.path.join(class_folder, file)

        if file.endswith(".jpg") or file.endswith(".png"):
            shutil.copy(source_path, os.path.join(IMAGES_DIR, file))

        elif file.endswith(".xml"):
            shutil.copy(source_path, os.path.join(ANNOTATIONS_DIR, file))

print("✅ Images and XML separated successfully!")
