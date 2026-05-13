/**
 * YOGA AI — Deep Learning Pose Classifier (Browser)
 * Loads trained TF.js model, classifies poses from MediaPipe landmarks.
 * Falls back to angle-based scoring if model not available.
 */
class YogaPoseClassifier {
    constructor() {
        this.model       = null;
        this.labelMap    = null;
        this.scalerMean  = null;
        this.scalerScale = null;
        this.isLoaded    = false;
        this.BASE        = '/static/ml_model/';
    }

    async load() {
        try {
            this.model    = await tf.loadLayersModel(this.BASE + 'model.json');
            const lb      = await fetch(this.BASE + 'label_encoder.json');
            this.labelMap = await lb.json();
            const sc      = await fetch(this.BASE + 'scaler_params.json');
            const sp      = await sc.json();
            this.scalerMean  = sp.mean_;
            this.scalerScale = sp.scale_;
            this.isLoaded = true;
            console.log('[YogaAI-DL] Model loaded:', Object.keys(this.labelMap).length, 'classes');
            return true;
        } catch(e) {
            console.warn('[YogaAI-DL] Model unavailable, using angle-based scoring:', e.message);
            return false;
        }
    }

    normalizeLandmarks(lms) {
        const hx = (lms[23].x + lms[24].x) / 2;
        const hy = (lms[23].y + lms[24].y) / 2;
        const th = Math.max(Math.abs(hy - lms[0].y), 0.01);
        const f  = [];
        for (let i = 0; i < 33; i++) {
            f.push((lms[i].x - hx) / th, (lms[i].y - hy) / th, lms[i].z / th);
        }
        return f;
    }

    scaleFeatures(f) {
        return f.map((v, i) => (v - this.scalerMean[i]) / (this.scalerScale[i] || 1));
    }

    async predict(landmarks) {
        if (!this.isLoaded) return null;
        try {
            const raw    = this.normalizeLandmarks(landmarks);
            const scaled = this.scaleFeatures(raw);
            const inp    = tf.tensor2d([scaled]);
            const probs  = await this.model.predict(inp).data();
            inp.dispose();
            return Array.from(probs)
                .map((p, i) => ({ label: this.labelMap[String(i)], confidence: Math.round(p * 100), index: i }))
                .sort((a, b) => b.confidence - a.confidence);
        } catch(e) { return null; }
    }

    async scoreForPose(landmarks, targetPoseId) {
        const results = await this.predict(landmarks);
        if (!results) return null;
        const match   = results.find(r => r.label === targetPoseId);
        const isTop1  = results[0].label === targetPoseId;
        return {
            dlScore:     isTop1 ? results[0].confidence : Math.round((match ? match.confidence : 0) * 0.7),
            isTop1,
            top1Pose:    results[0].label,
            top1Conf:    results[0].confidence,
            top3:        results.slice(0, 3),
            targetConf:  match ? match.confidence : 0,
        };
    }
}

const yogaClassifier = new YogaPoseClassifier();
yogaClassifier.load(); // auto-load on page start
