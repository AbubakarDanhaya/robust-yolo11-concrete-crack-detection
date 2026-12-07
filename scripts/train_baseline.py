
"""
YOLO11 Baseline Training Script
Project: Robust YOLO11 Concrete Crack Detection

Purpose:
Train the initial YOLO11n baseline model using the
CrackMorph YOLO dataset.

Note:
Experimental parameters are provisional until the
baseline protocol is finalised.

Hardware:
CPU-only training on an Intel Core i5-1135G7.
"""

from pathlib import Path
import random

import numpy as np
import torch
import ultralytics
from ultralytics import YOLO


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "dataset/CrackMorph_YOLO_Dataset/data.yaml"
MODEL = ROOT / "yolo11n.pt"

OUTPUT_DIR = ROOT / "runs/baseline"
EXPERIMENT_NAME = "yolo11n_baseline"


# ==========================================
# 2. EXPERIMENTAL PARAMETERS
# ==========================================

EPOCHS = 100          # Provisional; review before training
IMAGE_SIZE = 640      # Provisional; review CPU requirements
BATCH_SIZE = 2
DEVICE = "cpu"
WORKERS = 0
SEED = 42

PRETRAINED = True
CACHE = False
AMP = False


# ==========================================
# 3. REPRODUCIBILITY
# ==========================================

def set_seed(seed):
    """Set random seeds for reproducible experiments."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


# ==========================================
# 4. ENVIRONMENT AND FILE VALIDATION
# ==========================================

def validate_environment():
    """Check that required files and settings are available."""

    if not DATA.exists():
        raise FileNotFoundError(
            f"Dataset configuration not found: {DATA}"
        )

    if not MODEL.exists():
        raise FileNotFoundError(
            f"Model weights not found: {MODEL}"
        )

    if DEVICE == "cpu" and torch.cuda.is_available():
        print("CUDA is available, but CPU training is explicitly selected.")

    if DEVICE == "cpu" and not torch.cuda.is_available():
        print("CPU-only environment confirmed.")


# ==========================================
# 5. BASELINE TRAINING
# ==========================================

def main():

    set_seed(SEED)
    validate_environment()

    print("=" * 60)
    print("YOLO11 BASELINE TRAINING")
    print("=" * 60)

    print(f"Project directory: {ROOT}")
    print(f"PyTorch version: {torch.__version__}")
    print(f"Ultralytics version: {ultralytics.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    print(f"Training device: {DEVICE}")
    print(f"Dataset configuration: {DATA}")
    print(f"Pretrained model: {MODEL}")

    print("\nExperimental parameters:")
    print(f"Epochs: {EPOCHS}")
    print(f"Image size: {IMAGE_SIZE}")
    print(f"Batch size: {BATCH_SIZE}")
    print(f"Workers: {WORKERS}")
    print(f"Random seed: {SEED}")
    print(f"Pretrained weights: {PRETRAINED}")
    print(f"Cache: {CACHE}")
    print(f"AMP: {AMP}")

    print("\nOutput configuration:")
    print(f"Project: {OUTPUT_DIR}")
    print(f"Experiment: {EXPERIMENT_NAME}")

    # Load YOLO11n pretrained weights
    model = YOLO(str(MODEL))

    # Start baseline training
    model.train(
        data=str(DATA),
        epochs=EPOCHS,
        imgsz=IMAGE_SIZE,
        batch=BATCH_SIZE,
        device=DEVICE,
        workers=WORKERS,
        seed=SEED,
        pretrained=PRETRAINED,
        cache=CACHE,
        amp=AMP,
        deterministic=True,
        project=str(OUTPUT_DIR),
        name=EXPERIMENT_NAME,
        exist_ok=False,
        save=True,
        plots=True,
        val=True
    )

    print("\nBaseline training completed.")
    print(f"Results directory: {OUTPUT_DIR / EXPERIMENT_NAME}")


# ==========================================
# 6. SCRIPT ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
