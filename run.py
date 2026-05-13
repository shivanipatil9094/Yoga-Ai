"""
run.py  —  One-click starter for Yoga AI Trainer
══════════════════════════════════════════════════
Just double-click this file OR run:
    python run.py

It will:
  1. Check Python version (needs 3.8+)
  2. Auto-install Flask if not found
  3. Start the web server
  4. Print the URL to open in browser
"""

import sys
import os
import subprocess

# ── 1. Python version check ───────────────────────────────
print("=" * 55)
print("  🧘 YOGA AI TRAINER — Starting...")
print("=" * 55)

ver = sys.version_info
print(f"\n  Python version: {ver.major}.{ver.minor}.{ver.micro}")

if ver.major < 3 or (ver.major == 3 and ver.minor < 8):
    print("\n  ❌ Python 3.8 or higher is required!")
    print("  Download from: https://www.python.org/downloads/")
    input("\n  Press Enter to exit...")
    sys.exit(1)

print("  ✅ Python version OK")

# ── 2. Auto-install Flask if missing ─────────────────────
try:
    import flask
    print(f"  ✅ Flask {flask.__version__} found")
except ImportError:
    print("\n  ⚠️  Flask not found. Installing now...")
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "flask==3.0.3"],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        print("  ✅ Flask installed successfully!")
    else:
        print("  ❌ Failed to install Flask!")
        print("  Run manually: pip install flask")
        print(f"\n  Error: {result.stderr[:200]}")
        input("\n  Press Enter to exit...")
        sys.exit(1)

# ── 3. Check we're in the right directory ────────────────
if not os.path.exists("app.py"):
    print("\n  ❌ app.py not found!")
    print("  Make sure you're running this from inside the")
    print("  yoga_ai_trainer/ folder.")
    input("\n  Press Enter to exit...")
    sys.exit(1)

print("  ✅ app.py found")

# ── 4. Quick import test ─────────────────────────────────
try:
    import importlib.util
    spec = importlib.util.spec_from_file_location("app", "app.py")
    mod  = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    pose_count = sum(len(v['poses']) for v in mod.YOGA_DATA.values())
    print(f"  ✅ App loaded OK ({pose_count} poses, {len(mod.YOGA_DATA)} health issues)")
except Exception as e:
    print(f"\n  ❌ Error loading app.py: {e}")
    input("\n  Press Enter to exit...")
    sys.exit(1)

# ── 5. Start server ──────────────────────────────────────
print("\n" + "=" * 55)
print("  🚀 Starting Yoga AI Trainer...")
print("=" * 55)
print("\n  ✅ Open this URL in Google Chrome:")
print("\n       http://127.0.0.1:5000")
print("\n  ⚠️  Use CHROME for best experience")
print("     (MediaPipe + Web Speech API work best in Chrome)")
print("\n  Press Ctrl+C to stop the server")
print("-" * 55)

os.environ['FLASK_ENV'] = 'development'

# Start Flask app
from app import app
app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False)
