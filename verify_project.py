import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
required = [
    "app.py",
    "api/main.py",
    "training/train_all.py",
    "src/pipeline/engine.py",
    "src/qr/qr_decoder.py",
    "src/explainability/shap_attribution.py",
    "data/demo/text_demo.csv",
    "data/demo/url_demo.csv",
]
missing = [x for x in required if not (ROOT / x).exists()]
if missing:
    raise SystemExit("Missing: " + ", ".join(missing))
if not all(
    (ROOT / file).exists()
    for file in ("models/text/svm_model.joblib", "models/url/random_forest.joblib")
):
    subprocess.run([sys.executable, "-m", "training.train_all"], cwd=ROOT, check=True)
r = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT)
if r.returncode:
    raise SystemExit(r.returncode)
print("CYGUARD verification passed.")
