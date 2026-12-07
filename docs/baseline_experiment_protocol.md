
# YOLO11 Baseline Experiment Protocol

## 1. Purpose

This document records the initial configuration for the YOLO11
baseline experiment in the concrete crack detection research project.

The baseline will provide a reference point for subsequent
experiments evaluating model performance and robustness.

## 2. Dataset

- Dataset: CrackMorph YOLO Dataset
- Task: Object detection
- Number of classes: 1
- Class name: crack
- Training images: 8,415
- Validation images: 1,052
- Test images: 1,052
- Configuration: `dataset/CrackMorph_YOLO_Dataset/data.yaml`

## 3. Baseline Model

- Model: YOLO11n
- Initial weights: Pretrained YOLO11n weights (`yolo11n.pt`)
- Framework: Ultralytics
- Task: Object detection

## 4. Experimental Configuration

| Parameter | Value | Status |
|---|---|---|
| Epochs | 100 | Provisional |
| Image size | 640 | Provisional |
| Batch size | 2 | Provisional |
| Device | CPU | Confirmed |
| Workers | 0 | Confirmed |
| Random seed | 42 | Confirmed |
| Pretrained weights | True | Confirmed |
| Cache | False | Confirmed |
| AMP | False | Confirmed |
| Deterministic mode | True | Configured |
| Validation | True | Configured |

## 5. Computational Environment

- Operating system: Ubuntu 22.04 on WSL
- Processor: Intel Core i5-1135G7
- CPU cores: 4 physical cores / 8 logical threads
- Available WSL memory: approximately 7.6 GiB
- GPU acceleration: CUDA unavailable
- PyTorch: 2.14.1+cpu
- Ultralytics: 8.4.229

## 6. Preliminary Smoke Test

A preliminary CPU smoke test was completed using:

- Model: YOLO11n
- Training fraction: 1%
- Training images: 84
- Epochs: 1
- Image size: 320
- Batch size: 2
- Device: CPU

The model completed training and generated checkpoint files.

This test confirms that the training pipeline can execute on the
available CPU environment. Its metrics are not considered the
research baseline results.

## 7. Reproducibility

The training script is:

`scripts/train_baseline.py`

The script defines:
- Random seed configuration
- Dataset and model paths
- Training parameters
- Output directory
- Deterministic training setting

## 8. Output Directory

Expected baseline output:

`runs/baseline/yolo11n_baseline/`

## 9. Outstanding Decisions

The following parameters remain provisional:

- Number of training epochs
- Image size
- Practical training duration on CPU

These parameters must be reviewed before full baseline training.

## 10. Experimental Integrity

The original dataset and annotations must remain unchanged.

The smoke test is a pipeline verification exercise and must not
be reported as the final baseline experiment.
