"""
STEP 2 — Keypoint Extraction
═══════════════════════════════════════════════════════════
Runs MediaPipe Pose on every image in dataset/raw/ and
extracts 33 landmarks × 3 values (x, y, z) = 99 numbers.

Saves a CSV:  dataset/keypoints.csv
  columns:  lm_0_x, lm_0_y, lm_0_z, ..., lm_32_z, label

Install first:
  pip install mediapipe opencv-python numpy pandas

Run:
  python ml/step2_extract_keypoints.py
"""

import os
import csv
import json
import numpy as np

try:
    import cv2
    import mediapipe as mp
    import pandas as pd
except ImportError:
    print("❌ Missing dependencies. Run:")
    print("   pip install mediapipe opencv-python numpy pandas")
    exit(1)

BASE        = os.path.dirname(os.path.abspath(__file__))
DATASET_RAW = os.path.join(BASE, "dataset", "raw")
OUT_CSV     = os.path.join(BASE, "dataset", "keypoints.csv")
CLASS_MAP   = os.path.join(BASE, "dataset", "class_map.json")

mp_pose     = mp.solutions.pose


def extract_landmarks(image_path):
    """
    Returns a flat list of 99 floats [x0,y0,z0, x1,y1,z1, ..., x32,y32,z32]
    or None if no pose detected.
    """
    img = cv2.imread(image_path)
    if img is None:
        return None

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    with mp_pose.Pose(
        static_image_mode=True,
        model_complexity=2,
        min_detection_confidence=0.3
    ) as pose:
        result = pose.process(img_rgb)

    if not result.pose_landmarks:
        return None

    lms = result.pose_landmarks.landmark
    row = []
    for lm in lms:
        row.extend([lm.x, lm.y, lm.z])

    # Normalize: center on hip midpoint, scale by torso height
    hip_x    = (lms[23].x + lms[24].x) / 2
    hip_y    = (lms[23].y + lms[24].y) / 2
    nose_y   = lms[0].y
    torso_h  = abs(hip_y - nose_y) if abs(hip_y - nose_y) > 0.01 else 1.0

    normalized = []
    for i in range(33):
        x = (row[i*3]   - hip_x) / torso_h
        y = (row[i*3+1] - hip_y) / torso_h
        z = row[i*3+2]           / torso_h
        normalized.extend([x, y, z])

    return normalized


def build_dataset():
    with open(CLASS_MAP) as f:
        class_map = json.load(f)

    # CSV header
    header = []
    for i in range(33):
        header.extend([f"lm_{i}_x", f"lm_{i}_y", f"lm_{i}_z"])
    header.append("label")
    header.append("label_name")

    rows       = []
    total      = 0
    extracted  = 0
    failed     = 0
    skipped    = 0

    pose_classes = sorted(os.listdir(DATASET_RAW))

    print("Extracting keypoints from images...")
    print("=" * 55)

    for pose_name in pose_classes:
        pose_folder = os.path.join(DATASET_RAW, pose_name)
        if not os.path.isdir(pose_folder):
            continue
        if pose_name not in class_map:
            print(f"  ⚠️  Skipping unknown class: {pose_name}")
            skipped += 1
            continue

        label = class_map[pose_name]
        images = [f for f in os.listdir(pose_folder)
                  if f.lower().endswith(('.jpg','.jpeg','.png','.webp'))]

        pose_ok   = 0
        pose_fail = 0

        for img_name in images:
            total += 1
            img_path = os.path.join(pose_folder, img_name)
            lms = extract_landmarks(img_path)

            if lms is not None:
                rows.append(lms + [label, pose_name])
                extracted += 1
                pose_ok   += 1
            else:
                failed   += 1
                pose_fail += 1

        status = "✅" if pose_ok >= 30 else ("⚠️ " if pose_ok > 0 else "❌")
        print(f"  {status} {pose_name:25} {pose_ok:4} extracted  {pose_fail:3} failed")

    print("=" * 55)
    print(f"  Total processed : {total}")
    print(f"  Successfully extracted: {extracted}")
    print(f"  Failed (no pose found): {failed}")
    print(f"  Extraction rate: {extracted/(total or 1)*100:.1f}%")

    if extracted == 0:
        print("\n❌ No keypoints extracted! Check that:")
        print("   1. Images are in dataset/raw/<pose_name>/")
        print("   2. Images clearly show a person doing yoga")
        return

    # Save CSV
    df = pd.DataFrame(rows, columns=header)
    df.to_csv(OUT_CSV, index=False)
    print(f"\n✅ Saved: {OUT_CSV}")
    print(f"   Shape: {df.shape}  ({extracted} samples × {len(header)} columns)")
    print(f"\n   Class distribution:")
    print(df['label_name'].value_counts().to_string())
    print(f"\n🚀 Next step: python ml/step3_train_model.py")


if __name__ == "__main__":
    build_dataset()
