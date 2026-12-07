
"""
YOLO11 Baseline Evaluation Script
Project: Robust YOLO11 Concrete Crack Detection

Purpose:
Evaluate the trained YOLO11n baseline model on the
held-out test set and save the evaluation metrics.

Important:
Run this script only after baseline training is complete
and the final baseline model has been selected.
"""

from pathlib import Path
import json
from datetime import datetime, timezone

import torch
import ultralytics
from ultralytics import YOLO


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "dataset/CrackMorph_YOLO_Dataset/data.yaml"

BEST_MODEL = (
    ROOT
    / "runs/baseline/yolo11n_baseline/weights/best.pt"
)

OUTPUT_DIR = ROOT / "runs/evaluation"
EXPERIMENT_NAME = "yolo11n_test_evaluation"


# ==========================================
# 2. EVALUATION PARAMETERS
# ==========================================

IMAGE_SIZE = 640       # Must match the baseline configuration
BATCH_SIZE = 2
DEVICE = "cpu"
WORKERS = 0

CONFIDENCE_THRESHOLD = 0.001
IOU_THRESHOLD = 0.7
MAX_DETECTIONS = 300


# ==========================================
# 3. FILE VALIDATION
# ==========================================

def validate_files():
    """Check that the dataset configuration and model exist."""

    if not DATA.exists():
        raise FileNotFoundError(
            f"Dataset configuration not found: {DATA}"
        )

    if not BEST_MODEL.exists():
        raise FileNotFoundError(
            f"Trained baseline weights not found: {BEST_MODEL}\n"
            "Complete baseline training before evaluation."
        )


# ==========================================
# 4. TEST SET EVALUATION
# ==========================================

def main():

    validate_files()

    print("=" * 60)
    print("YOLO11 BASELINE TEST SET EVALUATION")
    print("=" * 60)

    print(f"PyTorch version: {torch.__version__}")
    print(f"Ultralytics version: {ultralytics.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    print(f"Evaluation device: {DEVICE}")
    print(f"Dataset configuration: {DATA}")
    print(f"Trained model: {BEST_MODEL}")

    print("\nEvaluation parameters:")
    print(f"Image size: {IMAGE_SIZE}")
    print(f"Batch size: {BATCH_SIZE}")
    print(f"Workers: {WORKERS}")
    print(f"Confidence threshold: {CONFIDENCE_THRESHOLD}")
    print(f"IoU threshold: {IOU_THRESHOLD}")
    print(f"Maximum detections: {MAX_DETECTIONS}")

    # Load the trained baseline model
    model = YOLO(str(BEST_MODEL))

    # Evaluate exclusively on the held-out test split
    metrics = model.val(
        data=str(DATA),
        split="test",
        imgsz=IMAGE_SIZE,
        batch=BATCH_SIZE,
        device=DEVICE,
        workers=WORKERS,
        conf=CONFIDENCE_THRESHOLD,
        iou=IOU_THRESHOLD,
        max_det=MAX_DETECTIONS,
        plots=True,
        verbose=True,
        project=str(OUTPUT_DIR),
        name=EXPERIMENT_NAME,
        exist_ok=False
    )

    # ==========================================
    # 5. SAVE EVALUATION METRICS
    # ==========================================

    results = {
        key: float(value)
        for key, value in metrics.results_dict.items()
    }

    evaluation_record = {
        "experiment": EXPERIMENT_NAME,
        "model": str(BEST_MODEL),
        "dataset": str(DATA),
        "evaluation_split": "test",
        "evaluation_date_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "environment": {
            "pytorch": torch.__version__,
            "ultralytics": ultralytics.__version__,
            "device": DEVICE
        },
        "parameters": {
            "image_size": IMAGE_SIZE,
            "batch_size": BATCH_SIZE,
            "workers": WORKERS,
            "confidence_threshold": CONFIDENCE_THRESHOLD,
            "iou_threshold": IOU_THRESHOLD,
            "max_detections": MAX_DETECTIONS
        },
        "metrics": results
    }

    results_dir = Path(metrics.save_dir)
    results_dir.mkdir(parents=True, exist_ok=True)

    metrics_file = results_dir / "test_metrics.json"

    with open(metrics_file, "w", encoding="utf-8") as file:
        json.dump(
            evaluation_record,
            file,
            indent=4
        )

    # ==========================================
    # 6. DISPLAY RESULTS
    # ==========================================

    print("\n" + "=" * 60)
    print("TEST SET EVALUATION RESULTS")
    print("=" * 60)

    for metric_name, metric_value in results.items():
        print(f"{metric_name}: {metric_value:.6f}")

    print("\nEvaluation completed.")
    print(f"Results directory: {results_dir}")
    print(f"Metrics file: {metrics_file}")


# ==========================================
# 7. SCRIPT ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
