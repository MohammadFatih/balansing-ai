import os
import shutil

SOURCE_DIR = "data/fatkun_raw"  # Folder utama
TARGET_DIR = "data/processed/train_multi"  # Tujuan rename
os.makedirs(TARGET_DIR, exist_ok=True)

counter = 1

for folder in os.listdir(SOURCE_DIR):
    folder_path = os.path.join(SOURCE_DIR, folder)
    if not os.path.isdir(folder_path):
        continue

    for fname in os.listdir(folder_path):
        if not fname.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        ext = os.path.splitext(fname)[1].lower()
        new_name = f"{folder}_{counter}{ext}"
        src = os.path.join(folder_path, fname)
        dst = os.path.join(TARGET_DIR, new_name)

        shutil.copy(src, dst)
        print(f"[{counter}] {fname} → {new_name}")
        counter += 1

#print(f"\n Selesai rename semua gambar berdasarkan folder → total: {counter-1} gambar.")
