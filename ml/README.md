# 🧠 Deep Learning — Yoga Pose Classifier

## Architecture

```
Input Layer   →  99 features  (33 landmarks × x, y, z)
Dense(256)    →  BatchNorm  →  ReLU  →  Dropout(0.35)
Dense(128)    →  BatchNorm  →  ReLU  →  Dropout(0.35)
Dense(64)     →  BatchNorm  →  ReLU  →  Dropout(0.25)
Dense(32)     →  BatchNorm  →  ReLU  →  Dropout(0.20)
Output(25)    →  Softmax  (25 pose classes)
```

**Total parameters:** ~105,000  
**Input:** Normalized hip-centered landmark coordinates  
**Output:** Softmax confidence per pose class  

---

## Complete Training Pipeline

### Step 0 — Install Dependencies
```bash
pip install mediapipe opencv-python tensorflow tensorflowjs scikit-learn numpy pandas matplotlib seaborn
```

### Step 1 — Collect Dataset
```bash
python ml/step1_collect_dataset.py
```
- Creates `ml/dataset/raw/<pose_name>/` folders for all 25 poses
- Tells you exactly where to put images
- **Minimum:** 30 images per pose (750 total)
- **Recommended:** 100+ images per pose (2500 total)

**Best free dataset:**  
https://www.kaggle.com/datasets/shrutisaxena/yoga-pose-image-dataset

### Step 2 — Extract Keypoints
```bash
python ml/step2_extract_keypoints.py
```
- Runs MediaPipe on every image in the raw dataset
- Extracts 33 landmarks × (x, y, z) = **99 features per image**
- Normalizes by hip midpoint and torso height
- Saves → `ml/dataset/keypoints.csv`

### Step 3 — Train the Model
```bash
python ml/step3_train_model.py
```
- Trains the MLP neural network
- Saves best model (EarlyStopping + ModelCheckpoint)
- Generates training plots and confusion matrix
- Output: `ml/model/yoga_pose_model.h5`

### Step 4 — Evaluate
```bash
python ml/step4_evaluate.py           # Metrics only
python ml/step4_evaluate.py --live    # + live webcam test
```

### Step 5 — Convert to TF.js
```bash
pip install tensorflowjs
python ml/step5_convert_tfjs.py
```
- Converts to browser format → `static/ml_model/`
- Model auto-loads in the detection page!

---

## How Accuracy is Calculated

### Before Training (Angle-Based):
```
score = max(0, 100 - |actual_angle - ideal_angle| × 2)
```

### After Training (AI Blended):
```
final_score = DL_confidence × 0.55 + angle_score × 0.45
```

The DL model classifies **which pose** you are doing.  
If it matches the target pose → high score.  
If it detects a different pose → suggests correction.

---

## What the Model Learns

MediaPipe gives us **33 body keypoints**. The model learns:

```
[nose_x, nose_y, nose_z,
 left_shoulder_x, left_shoulder_y, left_shoulder_z,
 ...
 right_ankle_x, right_ankle_y, right_ankle_z]
→ "This is Cobra Pose" (92% confident)
```

By training on thousands of images, the network learns the
subtle body position differences between all 25 yoga poses.

---

## Expected Results

With 100+ images per class:
- **Training Accuracy:** ~95%
- **Test Accuracy:** ~85-90%
- **Top-3 Accuracy:** ~97%

With 30 images per class (minimum):
- **Training Accuracy:** ~85%
- **Test Accuracy:** ~70-80%

---

## For Your Project Report

**Deep Learning Section:**

> We trained a Multi-Layer Perceptron (MLP) classifier on
> yoga pose landmark data extracted by MediaPipe BlazePose.
> The model takes 99 normalized body keypoint coordinates
> as input and outputs a probability distribution over 25
> yoga pose classes. Training used categorical cross-entropy
> loss, Adam optimizer, batch normalization, and dropout
> regularization. The trained model was exported to
> TensorFlow.js format and deployed in-browser for real-time
> inference alongside the MediaPipe pose detector. Final
> accuracy scoring uses a weighted blend of DL classification
> confidence (55%) and geometric joint-angle comparison (45%).

---

## File Structure

```
ml/
├── step1_collect_dataset.py    ← Setup + dataset guide
├── step2_extract_keypoints.py  ← MediaPipe → CSV
├── step3_train_model.py        ← Train neural network
├── step4_evaluate.py           ← Evaluate + live test
├── step5_convert_tfjs.py       ← Export for browser
├── dataset/
│   ├── raw/                    ← Your yoga images here
│   │   ├── cat_cow/
│   │   ├── cobra/
│   │   └── ...
│   ├── keypoints.csv           ← Extracted features
│   └── class_map.json          ← pose → class index
└── model/
    ├── yoga_pose_model.h5      ← Keras model
    ├── yoga_pose_model.tflite  ← TFLite (mobile)
    ├── label_encoder.json      ← index → pose name
    ├── scaler_params.json      ← normalization params
    ├── training_history.png    ← accuracy/loss curves
    ├── confusion_matrix.png    ← per-class results
    └── model_report.txt        ← full evaluation

static/ml_model/                ← Browser model (auto-generated)
    ├── model.json
    ├── group1-shard1of1.bin
    ├── label_encoder.json
    └── scaler_params.json
```
