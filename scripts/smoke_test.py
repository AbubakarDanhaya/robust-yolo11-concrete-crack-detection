
from ultralytics import YOLO
import torch
import ultralytics

# ==========================================
# YOLO11 CPU TRAINING SMOKE TEST
# ==========================================

# Experimental configuration
MODEL = "yolo11n.pt"
DATA = "dataset/CrackMorph_YOLO_Dataset/data.yaml"

EPOCHS = 1
IMAGE_SIZE = 320
BATCH_SIZE = 2
DEVICE = "cpu"
WORKERS = 0
TRAINING_FRACTION = 0.01
SEED = 42

PROJECT = "runs/smoke_test"
EXPERIMENT_NAME = "yolo11n_cpu"

def main():

    print("=" * 50)
    print("YOLO11 TRAINING SMOKE TEST")
    print("=" * 50)

    print(f"PyTorch version: {torch.__version__}")
    print(f"Ultralytics version: {ultralytics.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    print(f"Training device: {DEVICE}")

    print("\nLoading YOLO11n model...")

    model = YOLO(MODEL)

    print("Model loaded successfully.")
    print("\nStarting smoke test...")

    results = model.train(
        data=DATA,
        epochs=EPOCHS,
        imgsz=IMAGE_SIZE,
        batch=BATCH_SIZE,
        device=DEVICE,
        workers=WORKERS,
        fraction=TRAINING_FRACTION,
        val=False,
        cache=False,
        amp=False,
        seed=SEED,
        project=PROJECT,
        name=EXPERIMENT_NAME,
        exist_ok=False,
        plots=False,
        save=True
    )

    print("\n" + "=" * 50)
    print("SMOKE TEST FINISHED")
    print("=" * 50)

    print(f"Results directory: {results.save_dir}")

if __name__ == "__main__":
    main()
