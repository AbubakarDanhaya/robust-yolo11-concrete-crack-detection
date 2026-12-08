
"""
YOLO11 Computational Feasibility Pilot
Project: Robust YOLO11 Concrete Crack Detection

Purpose:
Estimate CPU training time and memory requirements
using 10% of the training split at 640-pixel resolution.

This is a feasibility experiment, NOT the research baseline.
"""

from pathlib import Path
import random
import time

import numpy as np
import torch
import ultralytics
from ultralytics import YOLO


ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "dataset/CrackMorph_YOLO_Dataset/data.yaml"
MODEL = ROOT / "yolo11n.pt"

OUTPUT_DIR = ROOT / "runs/feasibility"
EXPERIMENT_NAME = "yolo11n_10percent_640"

EPOCHS = 1
IMAGE_SIZE = 640
BATCH_SIZE = 2
TRAINING_FRACTION = 0.10

DEVICE = "cpu"
WORKERS = 0
SEED = 42

CACHE = False
AMP = False


def set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def validate_environment():
    if not DATA.exists():
        raise FileNotFoundError(f"Dataset configuration not found: {DATA}")

    if not MODEL.exists():
        raise FileNotFoundError(f"Model weights not found: {MODEL}")

    print("CPU-only environment:", not torch.cuda.is_available())


def main():
    set_seed(SEED)
    validate_environment()

    print("=" * 60)
    print("YOLO11 COMPUTATIONAL FEASIBILITY PILOT")
    print("=" * 60)

    print(f"PyTorch: {torch.__version__}")
    print(f"Ultralytics: {ultralytics.__version__}")
    print(f"CPU threads: {torch.get_num_threads()}")
    print(f"Training fraction: {TRAINING_FRACTION}")
    print(f"Epochs: {EPOCHS}")
    print(f"Image size: {IMAGE_SIZE}")
    print(f"Batch size: {BATCH_SIZE}")
    print(f"Device: {DEVICE}")
    print(f"Workers: {WORKERS}")
    print(f"Output: {OUTPUT_DIR / EXPERIMENT_NAME}")

    model = YOLO(str(MODEL))

    start_time = time.perf_counter()

    model.train(
        data=str(DATA),
        epochs=EPOCHS,
        imgsz=IMAGE_SIZE,
        batch=BATCH_SIZE,
        fraction=TRAINING_FRACTION,
        device=DEVICE,
        workers=WORKERS,
        seed=SEED,
        pretrained=True,
        cache=CACHE,
        amp=AMP,
        deterministic=True,
        project=str(OUTPUT_DIR),
        name=EXPERIMENT_NAME,
        exist_ok=False,
        save=True,
        plots=False,
        val=False,
    )

    elapsed = time.perf_counter() - start_time

    print("\nPILOT COMPLETED")
    print(f"Elapsed training call time: {elapsed:.2f} seconds")
    print(f"Elapsed training call time: {elapsed / 60:.2f} minutes")
    print(f"Results directory: {OUTPUT_DIR / EXPERIMENT_NAME}")


if __name__ == "__main__":
    main()
