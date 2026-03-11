import os
import shutil
import random
from collections import defaultdict

# Constants
INPUT_DIR = r"C:/Users/Usuario/OneDrive - Universidade de Santiago de Compostela/Bioimpresora/Revisión paper detector de nivel/Dataset recortado"
OUTPUT_DIR = r"C:/Users/Usuario/OneDrive - Universidade de Santiago de Compostela/Bioimpresora/Revisión paper detector de nivel/Dataset recortado_stratified"
SPLIT_RATIOS = {'train': 0.8, 'val': 0.1, 'test': 0.1}

# Collect all image files
image_files = []
for root, dirs, files in os.walk(INPUT_DIR):
    for name in files:
        if name.lower().endswith(('.jpg', '.jpeg')):
            full_path = os.path.join(root, name)
            rel_path = os.path.relpath(full_path, INPUT_DIR).replace('\\', '/')
            image_files.append(rel_path)

# Group images by video
videos = defaultdict(list)
for img in image_files:
    base = os.path.splitext(os.path.basename(img))[0]
    if '_' in base:
        video = '_'.join(base.split('_')[:-1])
    else:
        video = base
    videos[video].append(img)

# Split videos stratified
video_list = list(videos.keys())
random.seed(42)  # for reproducibility
random.shuffle(video_list)

n_train = int(len(video_list) * SPLIT_RATIOS['train'])
n_val = int(len(video_list) * SPLIT_RATIOS['val'])

train_videos = video_list[:n_train]
val_videos = video_list[n_train:n_train + n_val]
test_videos = video_list[n_train + n_val:]

# Function to copy files for a split
def copy_split(split, video_list):
    img_dir = 'data' if split == 'train' else f'{split}_data'
    mask_dir = 'labels' if split == 'train' else f'{split}_labels'
    
    for video in video_list:
        for img_rel in videos[video]:
            # Copy image
            src_img = os.path.join(INPUT_DIR, img_rel)
            dst_img_dir = os.path.join(OUTPUT_DIR, img_dir)
            os.makedirs(dst_img_dir, exist_ok=True)
            dst_img = os.path.join(dst_img_dir, os.path.basename(img_rel))
            shutil.copy2(src_img, dst_img)

            # Copy mask
            mask_name = os.path.splitext(os.path.basename(img_rel))[0] + '.png'
            mask_rel = os.path.join(os.path.dirname(img_rel).replace('data', 'labels'), mask_name)
            src_mask = os.path.join(INPUT_DIR, mask_rel)
            dst_mask_dir = os.path.join(OUTPUT_DIR, mask_dir)
            os.makedirs(dst_mask_dir, exist_ok=True)
            dst_mask = os.path.join(dst_mask_dir, mask_name)
            if os.path.exists(src_mask):
                shutil.copy2(src_mask, dst_mask)
            else:
                print(f"Mask not found for image {img_rel}. Stopping execution.")
                return

# Perform the splits
copy_split('train', train_videos)
copy_split('val', val_videos)
copy_split('test', test_videos)

print(f"Stratified split completed. Train: {len(train_videos)} videos, Val: {len(val_videos)} videos, Test: {len(test_videos)} videos.")
print(f"Output directory: {OUTPUT_DIR}")