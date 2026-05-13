<<<<<<< HEAD
# Yoga AI Trainer — Final Year Major Project

## HOW TO RUN (3 steps)

Step 1: Open the yoga_ai_trainer folder in VS Code

Step 2: Open Terminal (Ctrl + backtick)

Step 3: Run these two commands:
    pip install flask
    python run.py

Then open http://127.0.0.1:5000 in Google Chrome.
USE GOOGLE CHROME - MediaPipe requires it.

---

## TROUBLESHOOTING

"ModuleNotFoundError: No module named flask"
    pip install flask==3.0.3

"Port 5000 already in use"
    Open run.py, change port=5000 to port=5001
    Then open http://127.0.0.1:5001

Camera not working:
    - Must use Google Chrome
    - Click Allow when asked for camera permission
    - If denied: Chrome Settings > Privacy > Camera > Allow

Score shows 0%:
    - Stand 2-3 metres from camera
    - Full body must be visible (head to ankles)
    - Good lighting required
    - This is correct - system prevents fake scores

---

## PROJECT STRUCTURE

yoga_ai_trainer/
  run.py                  <- START HERE
  app.py                  <- Flask backend
  requirements.txt        <- flask only
  requirements_ml.txt     <- ML training (optional)
  templates/
    base.html             <- Layout + chatbot widget
    index.html            <- Home + daily plan
    poses.html            <- 7 poses per issue
    instruction.html      <- Steps + image + TTS
    detect.html           <- Live webcam + AI scoring
    summary.html          <- Results + scores
  static/
    css/style.css
    js/chatbot.js
    js/pose_classifier.js
    images/               <- 25 pose images
  ml/
    step1_collect_dataset.py
    step2_extract_keypoints.py
    step3_train_model.py
    step4_evaluate.py
    step5_convert_tfjs.py

---

## DEEP LEARNING (OPTIONAL)

The app works without training the model.
To add the trained AI model:

    pip install -r requirements_ml.txt
    python ml/step1_collect_dataset.py
    # Add images to ml/dataset/raw/<pose_name>/
    python ml/step2_extract_keypoints.py
    python ml/step3_train_model.py
    python ml/step4_evaluate.py
    python ml/step5_convert_tfjs.py

After step5, the model auto-loads in the browser.
