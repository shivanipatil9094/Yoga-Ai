"""
STEP 5 — Convert Model to TensorFlow.js
═══════════════════════════════════════════════════════════
Converts the trained Keras model to TF.js format so it
runs directly in the browser alongside MediaPipe.

Install first:
  pip install tensorflowjs

Run:
  python ml/step5_convert_tfjs.py

Output:
  static/ml_model/model.json
  static/ml_model/group1-shard1of1.bin
  static/ml_model/label_encoder.json
  static/ml_model/scaler_params.json
"""

import os
import sys
import json
import shutil

BASE       = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR  = os.path.join(BASE, "model")
# Output goes directly into static/ so Flask can serve it
STATIC_ML  = os.path.join(BASE, "..", "static", "ml_model")

try:
    import tensorflowjs as tfjs
    from tensorflow import keras
except ImportError:
    print("❌ Run: pip install tensorflowjs")
    exit(1)

print("=" * 55)
print("  CONVERTING MODEL TO TENSORFLOW.JS")
print("=" * 55)

# Load trained model
model_path = os.path.join(MODEL_DIR, "yoga_pose_model.h5")
if not os.path.exists(model_path):
    print(f"❌ Model not found at {model_path}")
    print("   Run step3_train_model.py first!")
    exit(1)

print(f"\n  Loading: {model_path}")
model = keras.models.load_model(model_path)
model.summary()

# Convert + save
os.makedirs(STATIC_ML, exist_ok=True)
print(f"\n  Converting to TF.js format...")
tfjs.converters.save_keras_model(model, STATIC_ML)

# Copy supporting files into static/ml_model/
for fname in ["label_encoder.json", "scaler_params.json"]:
    src = os.path.join(MODEL_DIR, fname)
    dst = os.path.join(STATIC_ML, fname)
    if os.path.exists(src):
        shutil.copy(src, dst)
        print(f"  ✅ Copied {fname}")

# List output files
print(f"\n  Output files in static/ml_model/:")
for f in sorted(os.listdir(STATIC_ML)):
    size = os.path.getsize(os.path.join(STATIC_ML, f))
    print(f"    {f:40} {size/1024:.1f} KB")

print("\n" + "=" * 55)
print("  ✅ CONVERSION COMPLETE!")
print("=" * 55)
print()
print("  The model is now in: static/ml_model/")
print("  It will be auto-loaded by the detection page.")
print()
print("  Run: python app.py  and open http://localhost:5000")
print("  Your deep learning model is now LIVE in the browser!")
