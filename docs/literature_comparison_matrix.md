# Literature Comparison Matrix: YOLO-Based Crack and Defect Detection

**Scope:** nine recent studies (2025 to 2026) compared on the dimensions needed to position a controlled test-time corruption and severity robustness study of YOLO crack detectors.

**Working assumption:** "the current study" is YOLO11 on concrete cracks with controlled corruption and severity evaluation, as implied by the "Relevance_to_current_study" column. 

**Conventions**

- Status labels: **Yes** = met and supported; **Partial** = met in a limited way; **No** = reviewed evidence shows it was not met; **Unverified** = the sources disagree or only the CSV asserts it.
- pp. = percentage points.

---

## 1. Paper index

| ID | First author | Year | Model | Substrate | Output | Venue |
|---|---|---|---|---|---|---|
| P1 | Huang et al. | 2025 | YOLOv11n (KW-TA-FP) | Concrete | Detection and segmentation | arXiv:2508.11517 (preprint) |
| P2 | Tiwari et al. | 2026 | YOLO11n-seg | Road / surface | Segmentation | Scientific Reports 16, 6566 |
| P3 | Li et al. | 2025 | YOLOv11 (CRS, FIG-YOLO) | Pavement | Detection and segmentation | Int. J. Computational Intelligence Systems 18, 158 |
| P4 | Abbas et al. | 2026 | YOLO26s | Pavement | Detection | Sensors 26, 5113 |
| P5 | Xu et al. | 2026 | YOLOv12l (DCN-YOLO) | Concrete (dam) | Detection | Applied Sciences 16, 6942 |
| P6 | Al-Qadri et al. | 2025 | YOLOv8n / YOLOv8s | Concrete (bridge) | Detection | Transportation Research Record |
| P7 | Pan et al. | 2025 | YOLOv5s (RM-YOLOv5s) | Pavement | Detection | Case Studies in Construction Materials 23, e05420 |
| P8 | Karimi et al. | 2025 | YOLOv5s | Masonry and concrete | Detection | Conference/proceedings (to confirm) |
| P9 | Dubey et al. | 2025 | YOLOv5s / YOLOv5x | Metal | Detection | Automation 6, 16 |

---

## 2. Relevance tiers

| Tier | Papers | Why |
|---|---|---|
| 1 | P1, P2, P4 | P1 and P2 are YOLO11 crack studies with a noise or low-light element. P4 is the clearest multi-corruption protocol, although on YOLO26s and pavement. |
| 2 | P3, P5, P6 | Architecture comparison (P3), concrete structural-defect context and an external public dataset (P5), bridge-crack application and deployment context (P6). |
| 3 | P7, P8, P9 | Small-crack and contrast-enhancement reference (P7), material-domain variation (P8), small-defect and annotation issues (P9). |

---

## 3. Coverage grid

Score = count of Yes + 0.5 x count of Partial across the five robustness-protocol columns (test-time corruption, 3+ corruption types, discrete severity, clean vs degraded reported, external dataset). Unverified and No score 0. This is a screening heuristic, not a quality rating.

| ID | YOLO11 family | Concrete | Segmentation | Test-time corruption | 3+ types | Discrete severity | Clean vs degraded | External dataset | Speed reported | Score (0-5) |
|---|---|---|---|---|---|---|---|---|---|---|
| P1 | Yes | Yes | Yes | Unverified | No | No | Unverified | Unverified | Yes | 0.0 |
| P2 | Yes | Partial | Yes | Yes | No | Partial | Yes | No | Yes | 2.5 |
| P3 | Yes | No | Yes | No | No | No | No | Partial | Yes | 0.5 |
| P4 | No | No | No | Yes | Yes | Unverified | Yes | Partial | Yes | 3.5 |
| P5 | No | Yes | No | No | No | No | No | Yes | Yes | 1.0 |
| P6 | No | Yes | No | No | No | No | No | Unverified | Yes | 0.0 |
| P7 | No | No | No | No | No | No | No | No | Partial | 0.0 |
| P8 | No | Partial | No | No | No | No | No | No | No | 0.0 |
| P9 | No | No | No | No | No | No | No | Unverified | No | 0.0 |

**Reading the grid**

- Only P2 and P4 test any corruption at test time, and neither is a YOLO11 study on concrete with graded severity.
- No paper combines YOLO11, concrete, several corruptions and discrete severity levels.
- Mean protocol score across the nine papers is 0.83.

---

## 4. Detailed paper profiles

### P1. Huang et al. (2025): Real-time concrete crack detection and segmentation with YOLOv11

| Field | Detail |
|---|---|
| Venue | arXiv preprint, arXiv:2508.11517v1 |
| Task | Concrete crack detection and segmentation |
| Model | YOLOv11-KW-TA-FP, based on YOLOv11n |
| Method | KernelWarehouse dynamic convolution (KWConv); Triple Attention; FP-IoU loss |
| Dataset and split | Concrete crack dataset; training-fraction experiments at 30, 50, 70, 90 and 100%. Composition and split not yet transcribed. CSV names Surface Crack and Crack Segmentation datasets. |
| Augmentation | Gaussian noise; rotation; flip; scale (CSV) |
| Robustness experiment | Data-scarcity experiment. Gaussian noise is used as training augmentation. A controlled noise-corrupted test set is not established. |
| External validation | Unverified (CSV lists Surface Crack and COCO) |
| Metrics | Precision, recall, mAP50, IoU, Dice |
| Results | Precision 91.3%, recall 76.6%, mAP50 86.4%, 5.83M parameters. Precision at 30% data: 72.6%. Noise augmentation: IoU 83.4% to 87.3%, Dice 76.5% to 81.9%. 128 FPS (CSV only). |
| Limitations | Precision drops at low data scales. |
| Critical observation | Conclusion reports a 13.2% IoU gain from noise enhancement, while the table shows 3.9 pp. Data scarcity, augmentation and test-time corruption are three different experimental questions. |
| Role for study | Closest direct precedent. It rules out claiming YOLO11 concrete-crack robustness has never been touched, but leaves room for controlled test-time corruption and severity analysis. |
| Evidence status | Extracted from merged PDF (pp. 19-43; duplicate 44-68). Verify the 13.2% vs 3.9 pp discrepancy against the authoritative version. Full author list to transcribe. |

### P2. Tiwari, Gola, Kanauzia and Gupta (2026): Lightweight YOLO11n-seg for real-time crack segmentation

| Field | Detail |
|---|---|
| Venue | Scientific Reports 16, 6566; DOI 10.1038/s41598-026-37073-1 |
| Task | Surface crack detection and instance segmentation |
| Model | YOLO11n-seg |
| Method | Lightweight YOLO11n-seg framework; compared with conventional and deep-learning methods |
| Dataset and split | Crack-Seg; more than 11,000 images derived from 118 high-resolution road photographs; 80:20 train/validation split |
| Augmentation | RandAugment; blur; CLAHE (CSV) |
| Robustness experiment | Brightness reduced by 60% (single low-light level). Motion blur, glare and adverse weather named as future work. |
| External validation | Not reported |
| Metrics | Box mAP, mask mAP, precision, inference speed |
| Results | Precision 78.8%; box mAP50 76.2%; mask mAP50 58.7%; 2.8M parameters; 3.6 ms/image on Tesla T4. Under -60% brightness, mask mAP50 = 56.6% (-2.1 pp). |
| Limitations | Low sensitivity in wet and low-contrast conditions; false positives from background artifacts (CSV). |
| Critical observation | The split is image-level, built from only 118 source photographs. Grouping by source photo is not established, which is a potential independence concern, not proof of leakage. One brightness level is not a severity-controlled multi-corruption benchmark. |
| Role for study | Direct YOLO11 precedent showing low light has been tested once; other corruptions and graded severity remain open. |
| Evidence status | Extracted from the published version (pp. 131-171). Verify the brightness table before quoting. |

### P3. Li et al. (2025): Attention mechanisms and fuzzy information for pavement crack detection

| Field | Detail |
|---|---|
| Venue | Int. J. Computational Intelligence Systems 18, 158; DOI 10.1007/s44196-025-00894-5 (CSV says Scientific Reports) |
| Task | Pavement crack detection and segmentation |
| Model | CRS and FIG-YOLO, both based on YOLOv11; gradual pruning also proposed |
| Method | Attention-based Crack Regional Segmentation; fuzzy-information guidance with fuzzy Jaccard loss; gradual pruning |
| Dataset and split | Combination dataset pooled from CRACK500, CrackLS315, CrackTree260 and GAPS384; 7:1:2 split; additional experiments on MT and DAGM2007 |
| Augmentation | Rotation; flip; color jitter (CSV) |
| Robustness experiment | None identified |
| External validation | Partial: extra datasets used, but no defined external protocol |
| Metrics | Precision, recall, F1, mAP |
| Results | Nano-scale mAP50: YOLO11n-seg 0.612; CRS-n 0.595; FIG-YOLOn 0.599. 10.5M parameters and 13.8 ms latency (CSV only). |
| Limitations | Low recall on imbalanced data (CSV); handling of overlapping defect categories. |
| Critical observation | Proposed variants do not beat the baseline on every metric, so attention or fuzzy modules should not be assumed to help. Pooling datasets with a random image split raises source-independence questions; the paper does not establish that leakage occurred. |
| Role for study | YOLOv11 architecture comparison; useful for separating multi-dataset evaluation from corruption robustness. |
| Evidence status | Extracted from merged PDF (pp. 172-196). Check complete author list and table context before final citation. |

### P4. Abbas, Shawon, Qamar and Adeel (2026): Evaluating YOLO26s for multi-class pavement crack detection

| Field | Detail |
|---|---|
| Venue | Sensors 26, 5113; DOI 10.3390/s26165113 (CSV says 2025) |
| Task | Multi-class pavement damage: longitudinal, transverse and alligator cracks, potholes |
| Model | YOLO26s compared with YOLOv8n, YOLOv8s and YOLO26n |
| Method | Lightweight YOLO26s evaluation with deployment benchmarking and image-degradation experiments. CSV lists C3k2, C2PSA and a dual head; confirm whether these are built-in features or the authors' changes. |
| Dataset and split | Curated RDD2022 subset, 6,972 images from the USA, Norway, Japan and China. Split percentages to confirm. |
| Augmentation | Not reported (CSV) |
| Robustness experiment | Synthetic rain, fog, low light, motion blur and shadow. CSV: moderate/high severity, not discrete. Confirm from the protocol table. |
| External validation | Partial: four countries pooled, no held-out country stated |
| Metrics | mAP@0.5, mAP@0.5:0.95, precision, recall, parameters, FLOPs |
| Results | Clean: mAP@0.5 89.0%, mAP@0.5:0.95 51.6%, precision 84.0%, recall 82.5%. Substantial drop under motion blur (CSV: -74% mAP; unclear whether relative or absolute). 14.3% parameter reduction (CSV only). |
| Limitations | Synthetic degradation does not replace testing on real adverse-weather images. Cross-study values use different datasets and are not comparable. |
| Critical observation | The clearest multi-corruption precedent, but for YOLO26s on pavement, not YOLO11 on concrete. Multinational pooling is not the same as external validation. |
| Role for study | Template for corruption selection and clean-versus-degraded reporting. |
| Evidence status | Bibliographic data and clean metrics verified from first page and table (pp. 230-254). Per-corruption values and protocol still to transcribe. |

### P5. Xu, Zhang and Xu (2026): Multiple defect types in concrete dams with improved YOLOv12

| Field | Detail |
|---|---|
| Venue | Applied Sciences 16, 6942; DOI 10.3390/app16146942 |
| Task | Multi-class concrete dam defect detection: cracks, aggregate exposure, construction joints |
| Model | DCN-YOLO based on YOLOv12 (YOLOv12l baseline) |
| Method | DCNv4 deformable convolution integrated with C3k2; BCE loss; CG module (CSV) |
| Dataset and split | UAV-acquired multi-defects dataset (3,717 boxes, CSV only); public CrackSeg for validation. Split details to transcribe. |
| Augmentation | Extensive augmentation (CSV) |
| Robustness experiment | None identified |
| External validation | Yes: CrackSeg public dataset |
| Metrics | Precision, recall, mAP50, mAP50-95 |
| Results | Precision 77.4% +/- 0.2%; +7.1 pp precision over the YOLOv12l baseline; mAP50-95 +4.2 pp; 29.9 FPS (CSV only). |
| Limitations | Limited sample size; overlapping boxes introduced in annotation conversion; no pixel-level segmentation for overlapping defects (CSV). |
| Critical observation | Deformable convolution is motivated by irregular crack geometry, but its benefit under blur, noise or low light is not tested. This is not a YOLO11 robustness study. |
| Role for study | Concrete structural-defect context and a possible architecture choice. It is not evidence that DCNv4 would improve YOLO11 robustness. |
| Evidence status | Bibliographic details and abstract results extracted (pp. 82-112). Split details need checking. |

### P6. Al-Qadri, Gao, Zhang, Chen and Zhang (2025): YOLOv8 for automated bridge crack detection

| Field | Detail |
|---|---|
| Venue | Transportation Research Record; DOI 10.1177/03611981251320388 (CSV says Sensors) |
| Task | Concrete bridge surface crack detection |
| Model | YOLOv8 (including nano) compared with YOLOv5 |
| Method | Comparative evaluation of accuracy, inference speed and model size |
| Dataset and split | 993 bridge-surface images (794 train / 99 val / 99 test) from bridges in PuKou district, Nanjing |
| Augmentation | Scaling; flip; rotation; brightness (CSV) |
| Robustness experiment | None |
| External validation | Unverified (CSV says independent ground-truth set; matrix shows a single-site split) |
| Metrics | mAP@0.5, inference speed, model size |
| Results | Abstract: mAP@0.5 = 0.602, 1.1 ms/image, 5.96 MB. Conclusion: mAP@0.5 = 0.69, 3.5 ms. |
| Limitations | Specific controlled conditions; environmental generalisation not addressed. |
| Critical observation | Abstract and conclusion disagree on both accuracy and speed. Environmental variation is discussed as a challenge but never tested in a controlled way. |
| Role for study | Bridge-crack application and deployment context; not a YOLO11 robustness benchmark. |
| Evidence status | Extracted from merged PDF (pp. 69-81). Conflicting metrics flagged; resolve before quoting. |

### P7. Pan, Zhou and Ding (2025): RM-YOLOv5s for pavement crack recognition

| Field | Detail |
|---|---|
| Venue | Case Studies in Construction Materials 23, e05420; DOI 10.1016/j.cscm.2025.e05420 |
| Task | Pavement crack detection with orientation, length and width analysis |
| Model | RM-YOLOv5s |
| Method | Histogram equalization; added small-object detection layer; RepViT block; Soft-NMS |
| Dataset and split | RDD2022 China subset: 1,934 images at 512x512 (1,160 train / 387 val / 387 test). CSV says 640x640. |
| Augmentation | Histogram equalization (preprocessing) |
| Robustness experiment | None |
| External validation | Not reported |
| Metrics | Precision, recall, F1, mAP |
| Results | mAP 94% (abstract). 91.1% accuracy (CSV only). |
| Limitations | Controlled conditions; specific dataset; dependence on large-scale data (CSV). |
| Critical observation | Preprocessing and training augmentation are not equivalent to evaluating a trained model on corrupted test images. |
| Role for study | Small-crack detection, contrast enhancement and the accuracy-versus-computation trade-off. |
| Evidence status | Extracted from merged PDF (pp. 1-18). Verify the detailed metric table. |

### P8. Karimi, Mishra and Lourenco (2025): Surface cracks in historical constructions across materials

| Field | Detail |
|---|---|
| Venue | Conference/proceedings; details to confirm |
| Task | Crack detection across historical masonry materials and concrete |
| Model | YOLOv5 with transfer learning |
| Method | Compare detection performance across materials |
| Dataset and split | 1,213 brick, 1,116 concrete, 955 cob, 882 stone and 208 tile images (4,374 total); 70:20:10 split. CSV reports 9,150 instances. |
| Augmentation | 45-degree rotation; brightness/contrast adjustment (CSV) |
| Robustness experiment | None; materials are compared as different visual domains |
| External validation | Not reported |
| Metrics | AP, mAP |
| Results | mAP: concrete 94.4%; concrete+cob 93.9%; cob 92.7%; stone 87.2%; stone+brick 83.4%; brick 81.6%; tile 70.3%. |
| Limitations | Joints between materials caused errors; labeling is time-intensive; material diversity is hard to cover. |
| Critical observation | Material-domain variation is relevant to generalization but is not synthetic-corruption robustness. |
| Role for study | Evidence that crack appearance and detection performance vary with substrate. |
| Evidence status | Authors, title, counts and abstract results extracted (pp. 197-229). Proceedings metadata needs verification. |

### P9. Dubey et al. (2025): YOLOv5 and Multi-Template Matching for small cracks on metal surfaces

| Field | Detail |
|---|---|
| Venue | Automation 6, 16; DOI not transcribed |
| Task | Small-crack defect detection on metal surfaces |
| Model | YOLOv5s and YOLOv5x compared with Multi-Template Matching (MTM) |
| Method | YOLOv5 vs MTM; examines transfer learning, defect characteristics, image resolution and annotation issues |
| Dataset and split | Metal cylinder head images (103, CSV only); GC10-DET (CSV only). Composition and split to confirm. |
| Augmentation | Mosaic; blur; color space (CSV) |
| Robustness experiment | Not a controlled test. Illumination, acquisition perspective, resolution and dataset variety are discussed as needing further work. |
| External validation | Unverified (CSV lists GC10-DET) |
| Metrics | AP; recall with bootstrap confidence interval |
| Results | YOLOv5 outperforms MTM. YOLOv5x recall CI 94.70% to 95.75%; MTM average recall 12.37%. |
| Limitations | Small dataset noise; labeling inconsistencies; broader crack types and better control of illumination, viewpoint and resolution needed. |
| Critical observation | Natural variability and future-work discussion should not be presented as a quantified corruption benchmark. |
| Role for study | Small-defect detection, annotation reliability and the effect of acquisition conditions. |
| Evidence status | Findings extracted (pp. 113-130). Exact dataset and full reference details need verification. |

---

## 5. Cross-paper comparison tables

### 5.1 Datasets and splits

| ID | Dataset | Size | Split | Independence note |
|---|---|---|---|---|
| P1 | Concrete crack dataset | Not transcribed | Training fractions 30 to 100% | Composition to transcribe |
| P2 | Crack-Seg | More than 11,000 images from 118 photographs | 80:20 | Source-photo grouping not established |
| P3 | CRACK500 + CrackLS315 + CrackTree260 + GAPS384 (pooled) | Not stated | 7:1:2 | Random split of pooled data may raise independence questions |
| P4 | RDD2022 subset | 6,972 images, 4 countries | To confirm | Countries pooled, none held out |
| P5 | UAV multi-defects + CrackSeg | 3,717 boxes (CSV only) | To transcribe | CrackSeg is a public external set |
| P6 | Bridge images, Nanjing | 993 images | 794 / 99 / 99 | Single site |
| P7 | RDD2022 China | 1,934 images (512x512) | 1,160 / 387 / 387 | Single national subset |
| P8 | Masonry and concrete | 4,374 images | 70:20:10 | Material-specific datasets |
| P9 | Metal surface images | 103 (CSV only) | To confirm | Small dataset |

### 5.2 Robustness testing

| ID | Test-time corruption | Corruption types | Severity | Clean vs degraded |
|---|---|---|---|---|
| P1 | Unverified | Gaussian noise as training augmentation | Data fractions 30 to 100% (not severity) | Unverified |
| P2 | Yes | Low light | One level (-60% brightness) | Yes (mask mAP50 58.7% to 56.6%) |
| P3 | No | None | None | No |
| P4 | Yes | Rain, fog, low light, motion blur, shadow | Moderate/high, not discrete (CSV) | Yes (clean mAP@0.5 = 89.0%) |
| P5 | No | None | None | No |
| P6 | No | None | None | No |
| P7 | No | None | None | No |
| P8 | No | None (materials compared) | None | No |
| P9 | No | Illumination discussed qualitatively | None | No |

### 5.3 Headline results (not directly comparable across datasets)

| ID | Reported result | Caveat |
|---|---|---|
| P1 | Precision 91.3%, recall 76.6%, mAP50 86.4% | Internal discrepancy on noise gain |
| P2 | Box mAP50 76.2%, mask mAP50 58.7%, 3.6 ms on T4 | Low-light mask mAP50 56.6% |
| P3 | Nano mAP50: 0.612 (baseline), 0.595 (CRS-n), 0.599 (FIG-YOLOn) | Variants do not win on every metric |
| P4 | mAP@0.5 89.0%, mAP@0.5:0.95 51.6% | Large motion-blur drop |
| P5 | Precision 77.4%, +7.1 pp over baseline | Not a robustness result |
| P6 | mAP@0.5 0.602 (abstract) or 0.69 (conclusion) | Internal discrepancy |
| P7 | mAP 94% | Per-paper test protocol |
| P8 | mAP 94.4% (concrete) down to 70.3% (tile) | Material comparison |
| P9 | YOLOv5x recall 94.70% to 95.75% (CI) | MTM recall 12.37% |

---

## 6. Flags and conflicts

| # | ID | Field | CSV says | Detailed matrix says | Type | Recommended handling |
|---|---|---|---|---|---|---|
| 1 | P1 | Robustness evaluation | Yes: Gaussian noise; severity 30% to 100% scale | Noise used as training augmentation; controlled noisy test set not established | Source conflict | Treat as Unverified; do not call data fractions severity levels |
| 2 | P1 | IoU gain from noise | Not stated | Conclusion 13.2%; table 83.4% to 87.3% (3.9 pp) | Internal discrepancy | Cite the table value and note the conclusion's figure |
| 3 | P1 | External validation, FPS, dataset | Surface Crack; COCO; 128 FPS | Composition and split to transcribe | CSV only | Confirm before quoting |
| 4 | P2 | Split independence | Not reported | Image-level split from 118 photographs; grouping unclear | Methodological concern | Phrase as a potential independence concern, not leakage |
| 5 | P3 | Venue | Scientific Reports | IJCIS 18, 158 (DOI supports this) | Source conflict | Use the matrix venue; confirm on the article page |
| 6 | P3 | Parameters, latency, external datasets | 10.5M; 13.8 ms; MT and DAGM2007 as external | Extra datasets, no defined external protocol | CSV only / scope | Confirm numbers and model scale |
| 7 | P3 | Split independence | Not reported | Pooled datasets with random split | Methodological concern | State as a question, not an established leak |
| 8 | P4 | Year | 2025 | 2026 (Sensors 26, 5113) | Source conflict | Use 2026 |
| 9 | P4 | Severity levels | Moderate/high, not discrete | Check protocol tables | Unverified | Transcribe the protocol before comparing designs |
| 10 | P4 | External validation | Multinational (4 countries) | Pooled subset from four countries | Interpretation | Pooling is not external validation unless a country is held out |
| 11 | P4 | -74% mAP under motion blur; 14.3% parameter reduction | Stated | Only "substantial degradation" | CSV only | Confirm; state relative or absolute |
| 12 | P4 | Modifications (C3k2, C2PSA, dual head) | Listed as modifications | Described as an evaluation of YOLO26s | Source conflict | Do not call these authors' changes without checking |
| 13 | P5 | 3,717 boxes; 29.9 FPS; CG module; augmentation | Stated | Not mentioned; split to transcribe | CSV only | Confirm before quoting |
| 14 | P6 | Venue | Sensors | Transportation Research Record | Source conflict | Use TRR; confirm |
| 15 | P6 | mAP and speed | 0.602; 1.1 ms | Abstract 0.602 / 1.1 ms; conclusion 0.69 / 3.5 ms | Internal discrepancy | Do not quote until resolved; name the section |
| 16 | P6 | External validation | Independent ground-truth set | Single-site split, no external set | Source conflict | Treat as Unverified |
| 17 | P7 | Image size and dataset | 640x640; "Road crack dataset" | 1,934 images at 512x512, RDD2022 China | Source conflict | Use the matrix; confirm in methods |
| 18 | P7 | 91.1% accuracy | Stated | Only mAP 94% in abstract | CSV only | Confirm |
| 19 | P8 | Dataset size | 9,150 instances | 4,374 images across five materials | Unit difference | Likely instances vs images; state the unit |
| 20 | P8 | Venue | SAHC paper | Proceedings; metadata to verify | Incomplete | Complete the citation |
| 21 | P9 | Datasets | 103 images; GC10-DET | Composition and split to transcribe | CSV only | Confirm both |
| 22 | P9 | Robustness | Illumination (qualitative) | Not a controlled test | Interpretation | Classify as No |
| 23 | P1, P3, P9 | Author lists, DOI | "et al." | Full lists to transcribe; Dubey DOI missing | Incomplete | Complete from first pages |

---

## 7. Research gaps supported by this set

| # | Gap | Evidence | Papers | Suggested positioning |
|---|---|---|---|---|
| 1 | No controlled test-time corruption study with graded severity on a YOLO11 concrete-crack model | Only YOLO11 test is a single low-light level (P2); only multi-corruption study is YOLO26s on pavement (P4); P1's noise evidence is ambiguous | P1, P2, P4 | Extend single-corruption and cross-architecture precedents to YOLO11 on concrete with multiple corruptions and discrete severity |
| 2 | Corruptions other than low light are untested for YOLO11 | P2 lists motion blur, glare and weather as future work; P4 finds motion blur most damaging for YOLO26s | P2, P4 | Prioritise motion blur, noise and weather-like corruptions; compare with P4 without assuming transfer |
| 3 | Augmentation and preprocessing are conflated with robustness testing | Noise augmentation (P1); histogram equalization (P7); rotation and brightness augmentation (P5, P6, P8, P9) | P1, P5, P6, P7, P8, P9 | Apply corruptions to held-out test images only; report augmentation separately |
| 4 | Severity is missing or a single level | P2 uses one level; P4 is moderate/high (CSV) | P2, P4 | Define graded levels per corruption and plot metric against severity |
| 5 | Split independence is rarely addressed | P2 builds more than 11,000 images from 118 photographs; P3 pools datasets with a random split | P2, P3 | Split by source image or site before augmentation, and say so |
| 6 | External validation is rare and inconsistently defined | Only P5 is clearly external; P4 pools countries; P3 has no protocol; P1, P6, P9 unverified | P1, P3, P4, P5, P6, P9 | Evaluate on at least one held-out dataset and describe the protocol |
| 7 | Internal inconsistencies weaken citeability | P1 13.2% vs 3.9 pp; P6 0.602/1.1 ms vs 0.69/3.5 ms | P1, P6 | Cite table values, flag the discrepancy, avoid headline numbers as benchmarks |
| 8 | Segmentation robustness is barely examined | P1, P2, P3 output masks; only P2 tests a corruption (-2.1 pp mask mAP50) | P1, P2, P3 | Report box and mask metrics under each corruption if segmentation is in scope |
| 9 | Concrete-specific evidence is thin | Concrete appears in P1, P5, P6 (partly P8); the rest are pavement, road photographs or metal | P1, P5, P6, P8 | Justify the concrete focus; do not transfer pavement conclusions unchecked |
| 10 | Synthetic corruptions are not real adverse conditions | P4 says synthetic degradation does not replace real adverse-weather testing; P9 notes uncontrolled illumination and viewpoint | P4, P9 | Describe the synthesis method, validate on a small real-condition subset if possible, state the limitation |

---
