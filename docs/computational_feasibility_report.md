# YOLO11 Computational Feasibility Report

**Project:** Robust YOLO11 Concrete Crack Detection  
**Experiment:** YOLO11n 10% CPU feasibility pilot at 640-pixel resolution  
**Date:** 8 December 2026  
**Status:** Pilot completed; full baseline training protocol pending supervisor guidance

---

## 1. Purpose

This experiment was conducted to assess whether the available CPU-based computing environment could support training the YOLO11n concrete crack detection model at the intended image resolution of 640 × 640 pixels.

The pilot used 10% of the training split for one epoch. Its purpose was to measure computational requirements and inform planning for the full baseline experiment. It was **not** designed to establish or report the research baseline model's detection performance.

## 2. Computing environment

| Component | Configuration |
|---|---|
| Processor | 11th Gen Intel Core i5-1135G7 @ 2.40 GHz |
| Training device | CPU |
| PyTorch | 2.14.1+cpu |
| Ultralytics | 8.4.229 |
| Python | 3.10.12 |
| PyTorch CPU threads | 4 |
| Dataloader workers | 0 |
| CUDA availability | False |

## 3. Experimental configuration

| Parameter | Setting |
|---|---:|
| Model | YOLO11n |
| Initial weights | Pretrained `yolo11n.pt` |
| Dataset | CrackMorph YOLO Dataset |
| Full training split | 8,415 images |
| Pilot training fraction | 0.10 (10%) |
| Pilot training images | 842 |
| Validation images | 1,052 |
| Epochs | 1 |
| Image size | 640 × 640 |
| Batch size | 2 |
| Device | CPU |
| Random seed | 42 |
| Cache | False |
| AMP | False |
| Deterministic mode | True |
| Training output directory | `runs/feasibility/yolo11n_10percent_640` |

The pilot was run using `scripts/benchmark_feasibility.py`. The script compiled successfully before execution.

## 4. Execution results

The pilot completed successfully. The training epoch processed 842 images in approximately 4 minutes 29 seconds. The training log also showed a validation pass over 1,052 validation images, taking approximately 2 minutes 5 seconds. Ultralytics subsequently performed a final validation of the saved best checkpoint, taking approximately 1 minute 10 seconds.

| Measurement | Observed result |
|---|---:|
| Training epoch duration | 4 min 29 sec |
| Validation during training | 2 min 5 sec |
| Final checkpoint validation | 1 min 10 sec |
| Script-reported training-call duration | 470.38 sec (7 min 50 sec) |
| `/usr/bin/time` wall-clock duration | 473.42 sec (7 min 53 sec) |
| Maximum resident set size | 1,495,912 KB (approximately 1.50 GB) |
| Swap use | 0 |
| Process exit status | 0 (successful) |

The model contained 2,590,035 parameters before fusion. The run transferred 493 of 499 pretrained weight items and saved `best.pt` and `last.pt` checkpoints in the feasibility output directory.

### Validation observations from the pilot

The validation output after the pilot epoch reported:

| Metric | Pilot value |
|---|---:|
| Precision | 0.0322 |
| Recall | 0.374 |
| mAP@50 | 0.0368 |
| mAP@50–95 | 0.00854 |

These values are included to preserve the experiment record. They are **pilot validation metrics only** and must not be presented as the baseline model's final performance. The model had been trained for only one epoch on 842 training images.

## 5. Computational projection for the full training split

The full training split contains 8,415 images, approximately ten times the 842 images used in the pilot.

The pilot's training epoch took approximately 269 seconds (4 minutes 29 seconds). A simple linear estimate is therefore:

\[
269 \times \frac{8415}{842}
\approx 2688 \text{ seconds}
\]

This is approximately **44.8 minutes of training time per full-dataset epoch**, before accounting for validation and other overhead.

The validation set contains 1,052 images. The validation pass observed during the pilot took approximately 125 seconds (2 minutes 5 seconds). If this validation duration remains broadly similar, an illustrative estimate is:

| Projected component | Approximate duration |
|---|---:|
| Full-dataset training per epoch | 44.8 min |
| Validation per epoch | 2.1 min |
| One full epoch including this validation | 46.9 min |
| 100 epochs | 78.2 hours (approximately 3.3 days) |

**Projection caveat:** This estimate assumes approximately linear scaling of training time with the number of training images and broadly similar validation time. It is not a measured full-dataset runtime. Actual duration may differ due to data loading, image processing, CPU conditions, run overhead and other factors. The estimate also assumes that the same hardware and configuration are used continuously.

## 6. Implementation observations and limitations

1. **The training pipeline executed successfully.** The model loaded, pretrained weights were transferred, training completed, and checkpoints were saved.
2. **The available CPU supported the pilot at 640-pixel resolution.** The process completed with approximately 1.50 GB maximum resident memory and no swap use.
3. **Validation ran despite `val=False` in the pilot script.** The terminal output shows validation during the training run and a final validation of the best checkpoint. Runtime projections should therefore distinguish training time from validation overhead.
4. **The pilot is not a baseline performance experiment.** It used only 10% of the training split and one epoch. Its metrics are not representative of a fully trained baseline model.
5. **The full-dataset runtime remains an estimate.** A one-epoch full-dataset benchmark would provide a more direct measurement, if approved.
6. **The baseline training duration and final protocol remain undecided.** The proposed 100 epochs and 640-pixel image size are provisional pending supervisor guidance.

## 7. Conclusion

The feasibility pilot demonstrates that YOLO11n can complete a one-epoch training run on 10% of the CrackMorph training split at 640 × 640 resolution using the available CPU environment. No execution error or swap use was observed.

However, the preliminary projection suggests that training for 100 epochs on the full training split could require approximately 3.3 days of continuous execution. This estimate should be treated cautiously until a full-dataset benchmark is conducted.

The next decision is to confirm the baseline training protocol with the supervisor, particularly the appropriate number of epochs and whether alternative computing resources are available. No full baseline training run or final test-set evaluation is claimed in this report.

---

## Experiment reproducibility

- **Pilot script:** `scripts/benchmark_feasibility.py`
- **Output directory:** `runs/feasibility/yolo11n_10percent_640`
- **Model checkpoint source:** `yolo11n.pt` (pretrained YOLO11n weights)
- **Dataset configuration:** `dataset/CrackMorph_YOLO_Dataset/data.yaml`
- **Execution command:** `/usr/bin/time -v python scripts/benchmark_feasibility.py`

The dataset, pretrained weights, virtual environment and generated run outputs are not included in this report file.
