"""
STEP 3 — Train the Deep Learning Model
═══════════════════════════════════════════════════════════
Architecture: Multi-Layer Perceptron (MLP) Classifier
  Input:  99 normalized landmark values (33 joints × x,y,z)
  Hidden: Dense(256) → BN → Dropout(0.3)
          Dense(128) → BN → Dropout(0.3)
          Dense(64)  → BN → Dropout(0.2)
  Output: Dense(N_CLASSES) → Softmax

Install first:
  pip install tensorflow scikit-learn numpy pandas matplotlib seaborn

Run:
  python ml/step3_train_model.py

Output files:
  ml/model/yoga_pose_model.h5        ← Keras model
  ml/model/yoga_pose_model.tflite    ← TensorFlow Lite (mobile)
  ml/model/label_encoder.json        ← class index → pose name
  ml/model/training_history.png      ← accuracy/loss plots
  ml/model/confusion_matrix.png      ← per-class accuracy heatmap
  ml/model/model_report.txt          ← full classification report
"""

import os
import json
import numpy as np
import pandas as pd

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers, regularizers
    from tensorflow.keras.callbacks import (EarlyStopping, ModelCheckpoint,
                                            ReduceLROnPlateau, TensorBoard)
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import LabelEncoder, StandardScaler
    from sklearn.metrics import classification_report, confusion_matrix
    import matplotlib.pyplot as plt
    import seaborn as sns
except ImportError:
    print("❌ Missing dependencies. Run:")
    print("   pip install tensorflow scikit-learn matplotlib seaborn pandas numpy")
    exit(1)

# ── Paths ────────────────────────────────────────────────
BASE       = os.path.dirname(os.path.abspath(__file__))
CSV_PATH   = os.path.join(BASE, "dataset", "keypoints.csv")
MODEL_DIR  = os.path.join(BASE, "model")
os.makedirs(MODEL_DIR, exist_ok=True)

# ── Hyperparameters ──────────────────────────────────────
EPOCHS       = 100
BATCH_SIZE   = 32
LEARNING_RATE= 0.001
DROPOUT_1    = 0.35
DROPOUT_2    = 0.25
TEST_SIZE    = 0.20
VAL_SIZE     = 0.15
RANDOM_SEED  = 42

print("=" * 60)
print("  YOGA POSE CLASSIFIER — DEEP LEARNING TRAINING")
print("=" * 60)


# ══════════════════════════════════════════════════════════
#  1. LOAD & PREPARE DATA
# ══════════════════════════════════════════════════════════
print("\n[1/6] Loading dataset...")

if not os.path.exists(CSV_PATH):
    print(f"❌ keypoints.csv not found at {CSV_PATH}")
    print("   Run step2_extract_keypoints.py first!")
    exit(1)

df = pd.read_csv(CSV_PATH)
print(f"  Dataset shape: {df.shape}")
print(f"  Classes found: {df['label_name'].nunique()}")
print(f"\n  Samples per class:")
print(df['label_name'].value_counts().to_string())

# Features = first 99 columns (landmarks), Label = label_name
feature_cols = [c for c in df.columns if c.startswith('lm_')]
X = df[feature_cols].values.astype(np.float32)
y_raw = df['label_name'].values

print(f"\n  Feature matrix shape: {X.shape}")
print(f"  Features per sample:  {X.shape[1]} (33 landmarks × 3 = 99)")


# ══════════════════════════════════════════════════════════
#  2. ENCODE LABELS & SCALE FEATURES
# ══════════════════════════════════════════════════════════
print("\n[2/6] Preprocessing...")

# Label encoding
le = LabelEncoder()
y  = le.fit_transform(y_raw)
N_CLASSES = len(le.classes_)
print(f"  Classes: {N_CLASSES}")
print(f"  Labels:  {list(le.classes_)}")

# Feature scaling (StandardScaler)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# One-hot encode labels for categorical crossentropy
y_onehot = keras.utils.to_categorical(y, N_CLASSES)

# Save label map
label_map = {int(i): str(name) for i, name in enumerate(le.classes_)}
with open(os.path.join(MODEL_DIR, "label_encoder.json"), "w") as f:
    json.dump(label_map, f, indent=2)

# Save scaler params
scaler_params = {
    "mean_":  scaler.mean_.tolist(),
    "scale_": scaler.scale_.tolist(),
    "n_features_in_": int(scaler.n_features_in_)
}
with open(os.path.join(MODEL_DIR, "scaler_params.json"), "w") as f:
    json.dump(scaler_params, f, indent=2)

print(f"  ✅ Label encoder saved → label_encoder.json")
print(f"  ✅ Scaler params saved → scaler_params.json")


# ══════════════════════════════════════════════════════════
#  3. TRAIN / VALIDATION / TEST SPLIT
# ══════════════════════════════════════════════════════════
print("\n[3/6] Splitting dataset...")

# First split off test set
X_trainval, X_test, y_trainval, y_test = train_test_split(
    X_scaled, y_onehot,
    test_size=TEST_SIZE,
    random_state=RANDOM_SEED,
    stratify=y  # preserve class proportions
)

# Then split train/val
val_fraction = VAL_SIZE / (1 - TEST_SIZE)
X_train, X_val, y_train, y_val = train_test_split(
    X_trainval, y_trainval,
    test_size=val_fraction,
    random_state=RANDOM_SEED
)

print(f"  Train:      {X_train.shape[0]} samples ({X_train.shape[0]/len(X)*100:.0f}%)")
print(f"  Validation: {X_val.shape[0]}  samples ({X_val.shape[0]/len(X)*100:.0f}%)")
print(f"  Test:       {X_test.shape[0]}  samples ({X_test.shape[0]/len(X)*100:.0f}%)")


# ══════════════════════════════════════════════════════════
#  4. BUILD MODEL
# ══════════════════════════════════════════════════════════
print("\n[4/6] Building neural network...")

def build_model(input_dim, n_classes):
    """
    MLP with Batch Normalization, Dropout, L2 regularization.
    
    Architecture:
      Input(99) → Dense(256) → BN → ReLU → Dropout(0.35)
               → Dense(128) → BN → ReLU → Dropout(0.35)
               → Dense(64)  → BN → ReLU → Dropout(0.25)
               → Dense(32)  → BN → ReLU → Dropout(0.20)
               → Dense(N_CLASSES) → Softmax
    """
    inputs = keras.Input(shape=(input_dim,), name="landmarks")

    # Block 1
    x = layers.Dense(256, kernel_regularizer=regularizers.l2(1e-4),
                     name="dense_256")(inputs)
    x = layers.BatchNormalization(name="bn_1")(x)
    x = layers.Activation("relu")(x)
    x = layers.Dropout(DROPOUT_1, name="drop_1")(x)

    # Block 2
    x = layers.Dense(128, kernel_regularizer=regularizers.l2(1e-4),
                     name="dense_128")(x)
    x = layers.BatchNormalization(name="bn_2")(x)
    x = layers.Activation("relu")(x)
    x = layers.Dropout(DROPOUT_1, name="drop_2")(x)

    # Block 3
    x = layers.Dense(64, kernel_regularizer=regularizers.l2(1e-4),
                     name="dense_64")(x)
    x = layers.BatchNormalization(name="bn_3")(x)
    x = layers.Activation("relu")(x)
    x = layers.Dropout(DROPOUT_2, name="drop_3")(x)

    # Block 4
    x = layers.Dense(32, kernel_regularizer=regularizers.l2(1e-4),
                     name="dense_32")(x)
    x = layers.BatchNormalization(name="bn_4")(x)
    x = layers.Activation("relu")(x)
    x = layers.Dropout(0.20, name="drop_4")(x)

    # Output
    outputs = layers.Dense(n_classes, activation="softmax",
                           name="predictions")(x)

    model = keras.Model(inputs=inputs, outputs=outputs, name="YogaPoseClassifier")
    return model


model = build_model(X_train.shape[1], N_CLASSES)

# Compile
optimizer = keras.optimizers.Adam(learning_rate=LEARNING_RATE)
model.compile(
    optimizer=optimizer,
    loss="categorical_crossentropy",
    metrics=["accuracy", keras.metrics.TopKCategoricalAccuracy(k=3, name="top3_acc")]
)

model.summary()

# Count parameters
total_params = model.count_params()
print(f"\n  Total parameters: {total_params:,}")
print(f"  Trainable:        {sum(tf.size(v).numpy() for v in model.trainable_variables):,}")


# ══════════════════════════════════════════════════════════
#  5. TRAIN
# ══════════════════════════════════════════════════════════
print(f"\n[5/6] Training for up to {EPOCHS} epochs...")
print(f"  Batch size:    {BATCH_SIZE}")
print(f"  Learning rate: {LEARNING_RATE}")
print()

callbacks = [
    EarlyStopping(
        monitor="val_accuracy",
        patience=15,
        restore_best_weights=True,
        verbose=1
    ),
    ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=7,
        min_lr=1e-6,
        verbose=1
    ),
    ModelCheckpoint(
        filepath=os.path.join(MODEL_DIR, "best_model.h5"),
        monitor="val_accuracy",
        save_best_only=True,
        verbose=0
    ),
]

history = model.fit(
    X_train, y_train,
    epochs=EPOCHS,
    batch_size=BATCH_SIZE,
    validation_data=(X_val, y_val),
    callbacks=callbacks,
    verbose=1
)

# Final evaluation on test set
print("\n  Evaluating on held-out test set...")
test_loss, test_acc, test_top3 = model.evaluate(X_test, y_test, verbose=0)
print(f"  Test Accuracy:      {test_acc*100:.2f}%")
print(f"  Test Top-3 Accuracy:{test_top3*100:.2f}%")
print(f"  Test Loss:          {test_loss:.4f}")


# ══════════════════════════════════════════════════════════
#  6. SAVE + PLOTS + REPORT
# ══════════════════════════════════════════════════════════
print("\n[6/6] Saving model and generating reports...")

# Save Keras model
model_path = os.path.join(MODEL_DIR, "yoga_pose_model.h5")
model.save(model_path)
print(f"  ✅ Keras model  → {model_path}")

# Save TFLite model (for mobile/browser)
converter = tf.lite.TFLiteConverter.from_keras_model(model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
tflite_model = converter.convert()
tflite_path  = os.path.join(MODEL_DIR, "yoga_pose_model.tflite")
with open(tflite_path, "wb") as f:
    f.write(tflite_model)
print(f"  ✅ TFLite model → {tflite_path}  ({len(tflite_model)/1024:.1f} KB)")

# ── Training history plot ────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Yoga Pose Classifier — Training History", fontsize=14, fontweight='bold')

# Accuracy
axes[0].plot(history.history['accuracy'],     label='Train Acc', color='#00C896', linewidth=2)
axes[0].plot(history.history['val_accuracy'], label='Val Acc',   color='#F5C842', linewidth=2)
axes[0].set_title('Accuracy'); axes[0].set_xlabel('Epoch'); axes[0].set_ylabel('Accuracy')
axes[0].legend(); axes[0].grid(True, alpha=0.3)
axes[0].set_ylim([0, 1])

# Loss
axes[1].plot(history.history['loss'],     label='Train Loss', color='#00C896', linewidth=2)
axes[1].plot(history.history['val_loss'], label='Val Loss',   color='#F5C842', linewidth=2)
axes[1].set_title('Loss'); axes[1].set_xlabel('Epoch'); axes[1].set_ylabel('Loss')
axes[1].legend(); axes[1].grid(True, alpha=0.3)

plt.tight_layout()
hist_path = os.path.join(MODEL_DIR, "training_history.png")
plt.savefig(hist_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"  ✅ Training plot → {hist_path}")

# ── Confusion matrix ─────────────────────────────────────
y_pred_prob = model.predict(X_test, verbose=0)
y_pred      = np.argmax(y_pred_prob, axis=1)
y_true      = np.argmax(y_test,      axis=1)

cm     = confusion_matrix(y_true, y_pred)
labels = le.classes_

fig, ax = plt.subplots(figsize=(18, 16))
sns.heatmap(cm, annot=True, fmt='d', cmap='Greens',
            xticklabels=labels, yticklabels=labels,
            ax=ax, linewidths=0.5)
ax.set_title("Confusion Matrix — Yoga Pose Classifier", fontsize=14, pad=20)
ax.set_xlabel("Predicted"); ax.set_ylabel("Actual")
plt.xticks(rotation=45, ha='right'); plt.yticks(rotation=0)
plt.tight_layout()
cm_path = os.path.join(MODEL_DIR, "confusion_matrix.png")
plt.savefig(cm_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"  ✅ Confusion matrix → {cm_path}")

# ── Classification report ────────────────────────────────
report = classification_report(y_true, y_pred, target_names=labels)
report_path = os.path.join(MODEL_DIR, "model_report.txt")
with open(report_path, "w") as f:
    f.write("YOGA POSE CLASSIFIER — CLASSIFICATION REPORT\n")
    f.write("=" * 55 + "\n\n")
    f.write(f"Architecture:    MLP (4 hidden layers)\n")
    f.write(f"Input features:  {X_train.shape[1]} (33 landmarks × x,y,z)\n")
    f.write(f"Classes:         {N_CLASSES}\n")
    f.write(f"Training samples:{X_train.shape[0]}\n")
    f.write(f"Test samples:    {X_test.shape[0]}\n")
    f.write(f"Total parameters:{total_params:,}\n\n")
    f.write(f"TEST RESULTS:\n")
    f.write(f"  Accuracy:       {test_acc*100:.2f}%\n")
    f.write(f"  Top-3 Accuracy: {test_top3*100:.2f}%\n")
    f.write(f"  Loss:           {test_loss:.4f}\n\n")
    f.write("PER-CLASS RESULTS:\n")
    f.write(report)

print(f"  ✅ Model report  → {report_path}")

# ── Summary ──────────────────────────────────────────────
print("\n" + "=" * 60)
print("  TRAINING COMPLETE!")
print("=" * 60)
print(f"  Test Accuracy:      {test_acc*100:.1f}%")
print(f"  Top-3 Accuracy:     {test_top3*100:.1f}%")
print(f"  Epochs trained:     {len(history.history['accuracy'])}")
print(f"  Model size:         {os.path.getsize(model_path)/1024:.0f} KB")
print(f"  TFLite size:        {len(tflite_model)/1024:.0f} KB")
print()
print("  Output files:")
print(f"    ml/model/yoga_pose_model.h5")
print(f"    ml/model/yoga_pose_model.tflite")
print(f"    ml/model/label_encoder.json")
print(f"    ml/model/scaler_params.json")
print(f"    ml/model/training_history.png")
print(f"    ml/model/confusion_matrix.png")
print(f"    ml/model/model_report.txt")
print()
print("🚀 Next: python ml/step4_evaluate.py")
print("🚀 Then: python ml/step5_convert_tfjs.py")
