"""
STEP 1 — Dataset Collection
═══════════════════════════════════════════════════════════
This script sets up the dataset folder structure and gives
you instructions to populate it with yoga pose images.

You have 3 options:
  A) Use the Yoga-82 Kaggle dataset (recommended)
  B) Download from Google Images manually
  C) Use your own photos

Run: python ml/step1_collect_dataset.py
"""

import os
import shutil
import json

# ── All 28 pose IDs in the project ──────────────────────
POSE_CLASSES = [
    # Back Pain (7)
    "cat_cow",
    "child_pose",
    "cobra",
    "bridge",
    "downward_dog",
    "sphinx",
    "supine_twist",
    # Hair (7)
    "headstand_prep",
    "uttanasana",
    "rabbit_pose",
    "camel_pose",
    "sarvangasana",
    "balayam",
    # Skin (7)
    "triangle_pose",
    "fish_pose",
    "plow_pose",
    "bow_pose",
    "warrior2",
    "seated_forward",
    "lion_pose",
    # Stress (7)
    "easy_pose",
    "legs_up_wall",
    "corpse_pose",
    "seated_twist",
    "wide_angle",
]

# ── Sanskrit name mapping (for searching online) ────────
POSE_SEARCH_TERMS = {
    "cat_cow":        "cat cow pose marjaryasana yoga",
    "child_pose":     "child pose balasana yoga",
    "cobra":          "cobra pose bhujangasana yoga",
    "bridge":         "bridge pose setu bandhasana yoga",
    "downward_dog":   "downward dog adho mukha svanasana yoga",
    "sphinx":         "sphinx pose salamba bhujangasana yoga",
    "supine_twist":   "supine spinal twist supta matsyendrasana yoga",
    "headstand_prep": "supported headstand preparation yoga",
    "uttanasana":     "standing forward bend uttanasana yoga",
    "rabbit_pose":    "rabbit pose sasangasana yoga",
    "camel_pose":     "camel pose ustrasana yoga",
    "sarvangasana":   "shoulder stand sarvangasana yoga",
    "balayam":        "balayam yoga nail rubbing exercise",
    "triangle_pose":  "triangle pose trikonasana yoga",
    "fish_pose":      "fish pose matsyasana yoga",
    "plow_pose":      "plow pose halasana yoga",
    "bow_pose":       "bow pose dhanurasana yoga",
    "warrior2":       "warrior 2 virabhadrasana yoga",
    "seated_forward": "seated forward bend paschimottanasana yoga",
    "lion_pose":      "lion pose simhasana yoga",
    "easy_pose":      "easy pose sukhasana meditation yoga",
    "legs_up_wall":   "legs up wall viparita karani yoga",
    "corpse_pose":    "corpse pose savasana yoga",
    "seated_twist":   "seated spinal twist ardha matsyendrasana yoga",
    "wide_angle":     "wide angle seated forward bend upavistha konasana",
}

BASE = os.path.dirname(os.path.abspath(__file__))
DATASET_RAW = os.path.join(BASE, "dataset", "raw")


def setup_folders():
    """Create one folder per pose class."""
    print("Creating dataset folder structure...")
    for pose in POSE_CLASSES:
        folder = os.path.join(DATASET_RAW, pose)
        os.makedirs(folder, exist_ok=True)
    print(f"✅ Created {len(POSE_CLASSES)} folders in: {DATASET_RAW}\n")


def print_instructions():
    print("=" * 65)
    print("  HOW TO POPULATE YOUR DATASET")
    print("=" * 65)
    print()
    print("OPTION A — Kaggle Yoga-82 Dataset (RECOMMENDED, Free)")
    print("-" * 65)
    print("1. Go to: https://www.kaggle.com/datasets/shrutisaxena/yoga-pose-image-dataset")
    print("2. Download the dataset (~500MB)")
    print("3. Extract and copy images into the matching folders in:")
    print(f"   {DATASET_RAW}")
    print("4. You need at least 50 images per pose (200+ is ideal)")
    print()
    print("OPTION B — Google Images (Manual, 30 min)")
    print("-" * 65)
    print("For each pose below, search Google Images and download")
    print("20-50 images into the corresponding folder:")
    print()
    for i, (pose, term) in enumerate(POSE_SEARCH_TERMS.items(), 1):
        print(f"  {i:2}. {pose:20} → Search: '{term}'")
    print()
    print("OPTION C — Use the script's auto-download (needs internet)")
    print("-" * 65)
    print("Run: python ml/step1_collect_dataset.py --auto")
    print("(Uses open-source yoga image URLs)")
    print()
    print("MINIMUM REQUIREMENT: 30 images per pose = 750 total")
    print("IDEAL:              100 images per pose = 2500 total")
    print()


def check_dataset_status():
    print("=" * 65)
    print("  CURRENT DATASET STATUS")
    print("=" * 65)
    total = 0
    ready = []
    needs_more = []
    empty = []

    for pose in POSE_CLASSES:
        folder = os.path.join(DATASET_RAW, pose)
        images = [f for f in os.listdir(folder)
                  if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))]
        count = len(images)
        total += count
        status = "✅" if count >= 30 else ("⚠️ " if count > 0 else "❌")
        print(f"  {status} {pose:25} {count:4} images")
        if count >= 30:
            ready.append(pose)
        elif count > 0:
            needs_more.append(pose)
        else:
            empty.append(pose)

    print(f"\n  Total images: {total}")
    print(f"  Ready (≥30):  {len(ready)}/{len(POSE_CLASSES)} poses")
    if empty:
        print(f"  Empty:        {len(empty)} poses — need images!")
    if needs_more:
        print(f"  Needs more:   {len(needs_more)} poses")

    if total >= 750:
        print("\n🚀 Dataset ready! Run: python ml/step2_extract_keypoints.py")
    else:
        print("\n⚠️  Add more images, then run this script again to check.")

    # Save class map for later steps
    class_map = {pose: i for i, pose in enumerate(POSE_CLASSES)}
    with open(os.path.join(BASE, "dataset", "class_map.json"), "w") as f:
        json.dump(class_map, f, indent=2)
    print(f"\n✅ Saved class_map.json ({len(POSE_CLASSES)} classes)")


if __name__ == "__main__":
    import sys
    setup_folders()
    print_instructions()
    check_dataset_status()
