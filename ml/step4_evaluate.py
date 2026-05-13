"""
STEP 4 — Model Evaluation & Live Test
═══════════════════════════════════════════════════════════
1. Loads the trained model
2. Shows detailed accuracy per pose
3. Runs a quick live webcam test using your webcam

Run:
  python ml/step4_evaluate.py           # metrics only
  python ml/step4_evaluate.py --live    # + webcam test
"""

import os
import sys
import json
import numpy as np

BASE       = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR  = os.path.join(BASE, "model")
CSV_PATH   = os.path.join(BASE, "dataset", "keypoints.csv")

try:
    import tensorflow as tf
    from tensorflow import keras
    import pandas as pd
    from sklearn.preprocessing import LabelEncoder, StandardScaler
    from sklearn.model_selection import train_test_split
except ImportError:
    print("❌ Run: pip install tensorflow pandas scikit-learn")
    exit(1)


def load_artifacts():
    model = keras.models.load_model(os.path.join(MODEL_DIR, "yoga_pose_model.h5"))
    with open(os.path.join(MODEL_DIR, "label_encoder.json")) as f:
        label_map = json.load(f)
    with open(os.path.join(MODEL_DIR, "scaler_params.json")) as f:
        sp = json.load(f)
    scaler = StandardScaler()
    scaler.mean_  = np.array(sp["mean_"])
    scaler.scale_ = np.array(sp["scale_"])
    return model, label_map, scaler


def evaluate_on_csv():
    print("=" * 55)
    print("  MODEL EVALUATION")
    print("=" * 55)

    df     = pd.read_csv(CSV_PATH)
    feat   = [c for c in df.columns if c.startswith('lm_')]
    X      = df[feat].values.astype(np.float32)
    y_raw  = df['label_name'].values

    model, label_map, scaler = load_artifacts()
    X_scaled = scaler.transform(X)

    le = LabelEncoder()
    le.classes_ = np.array([label_map[str(i)] for i in range(len(label_map))])
    y  = le.transform(y_raw)
    y_oh = tf.keras.utils.to_categorical(y, len(label_map))

    _, _, _ , X_test, _, y_test = [None]*6
    from sklearn.model_selection import train_test_split
    X_tv, X_test, y_tv, y_test = train_test_split(
        X_scaled, y_oh, test_size=0.20, random_state=42, stratify=y)

    y_pred_prob = model.predict(X_test, verbose=0)
    y_pred = np.argmax(y_pred_prob, axis=1)
    y_true = np.argmax(y_test, axis=1)

    print(f"\n  Overall Accuracy: {np.mean(y_pred == y_true)*100:.2f}%")
    print(f"\n  Per-Pose Accuracy:")
    print(f"  {'Pose':30} {'Correct':>8} {'Total':>7} {'Acc':>7}")
    print("  " + "-" * 54)

    for class_idx, class_name in label_map.items():
        mask    = y_true == int(class_idx)
        total   = mask.sum()
        if total == 0:
            continue
        correct = ((y_pred == int(class_idx)) & mask).sum()
        acc     = correct / total * 100
        bar     = "█" * int(acc / 5) + "░" * (20 - int(acc / 5))
        status  = "✅" if acc >= 75 else ("⚠️ " if acc >= 50 else "❌")
        print(f"  {status} {class_name:28} {correct:6}/{total:<6} {acc:6.1f}%  {bar}")

    # Confidence distribution
    max_conf = np.max(y_pred_prob, axis=1)
    print(f"\n  Confidence Distribution:")
    print(f"    High (>90%):   {(max_conf > 0.9).sum():4} samples")
    print(f"    Good (70-90%): {((max_conf >= 0.7) & (max_conf <= 0.9)).sum():4} samples")
    print(f"    Low  (<70%):   {(max_conf < 0.7).sum():4} samples")

    print(f"\n  Read full report: ml/model/model_report.txt")


def live_test():
    """Real-time webcam test showing pose prediction."""
    try:
        import cv2
        import mediapipe as mp
    except ImportError:
        print("❌ Run: pip install opencv-python mediapipe")
        return

    model, label_map, scaler = load_artifacts()
    mp_pose  = mp.solutions.pose
    mp_draw  = mp.solutions.drawing_utils

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Could not open webcam!")
        return

    print("\n  🎥 Live webcam test started!")
    print("  Press Q to quit.\n")

    pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

    # Reconstruct hip midpoint normalization
    def normalize_lms(lms):
        row = []
        for lm in lms:
            row.extend([lm.x, lm.y, lm.z])
        hip_x   = (lms[23].x + lms[24].x) / 2
        hip_y   = (lms[23].y + lms[24].y) / 2
        nose_y  = lms[0].y
        torso_h = abs(hip_y - nose_y) if abs(hip_y - nose_y) > 0.01 else 1.0
        norm = []
        for i in range(33):
            norm.extend([(row[i*3] - hip_x)/torso_h,
                         (row[i*3+1] - hip_y)/torso_h,
                         row[i*3+2]/torso_h])
        return np.array(norm, dtype=np.float32)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results   = pose.process(frame_rgb)

        if results.pose_landmarks:
            mp_draw.draw_landmarks(frame, results.pose_landmarks,
                                   mp_pose.POSE_CONNECTIONS,
                                   mp_draw.DrawingSpec(color=(0,200,150), thickness=2, circle_radius=3),
                                   mp_draw.DrawingSpec(color=(255,255,255), thickness=2))
            try:
                lms  = results.pose_landmarks.landmark
                feat = normalize_lms(lms).reshape(1, -1)
                feat_scaled = scaler.transform(feat)
                probs = model.predict(feat_scaled, verbose=0)[0]
                top3_idx  = np.argsort(probs)[::-1][:3]

                # Draw predictions on frame
                h, w = frame.shape[:2]
                overlay = frame.copy()
                cv2.rectangle(overlay, (0, 0), (380, 115), (13, 17, 23), -1)
                cv2.addWeighted(overlay, 0.75, frame, 0.25, 0, frame)

                for rank, idx in enumerate(top3_idx):
                    name = label_map[str(idx)]
                    conf = probs[idx] * 100
                    color = (0, 200, 150) if rank == 0 else (180, 180, 180)
                    bar_w = int(conf * 2.5)
                    y_pos = 28 + rank * 30

                    cv2.rectangle(frame, (10, y_pos-14), (10 + bar_w, y_pos+4),
                                  (0, 100, 60) if rank == 0 else (60,60,60), -1)
                    cv2.putText(frame, f"#{rank+1} {name}: {conf:.1f}%",
                                (15, y_pos), cv2.FONT_HERSHEY_SIMPLEX,
                                0.55, color, 1, cv2.LINE_AA)

                cv2.putText(frame, "YOGA AI — Live Detection",
                            (10, h - 15), cv2.FONT_HERSHEY_SIMPLEX,
                            0.5, (0, 200, 150), 1)
            except Exception as e:
                pass

        cv2.imshow("Yoga AI — Live Test (Q to quit)", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    pose.close()
    print("  Live test ended.")


if __name__ == "__main__":
    if not os.path.exists(os.path.join(MODEL_DIR, "yoga_pose_model.h5")):
        print("❌ No trained model found. Run step3_train_model.py first!")
        exit(1)

    evaluate_on_csv()

    if "--live" in sys.argv:
        live_test()
    else:
        print("\nTip: Run 'python ml/step4_evaluate.py --live' for webcam test")
