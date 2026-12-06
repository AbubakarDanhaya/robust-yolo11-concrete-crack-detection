
# Day 5 — Literature Review

**Research Title:** Robustness Evaluation and Improvement of YOLO11 for Concrete Crack Detection

## 1. Overview of the Literature Reviewed

A comparative review of nine recent studies published between 2025 and 2026 was conducted. The studies covered YOLO-based crack and defect detection across concrete structures, bridges, pavements, historical constructions, and metal surfaces.

The review focused on model architectures, methodological approaches, datasets, evaluation metrics, reported limitations, and the treatment of image degradation.

The nine studies reviewed were:

1. Huang et al. (2025)
2. Tiwari et al. (2026)
3. Li et al. (2025)
4. Abbas et al. (2026)
5. Xu et al. (2026)
6. Al-Qadri et al. (2025)
7. Pan et al. (2025)
8. Karimi et al. (2025)
9. Dubey et al. (2025)

## 2. Methodologies and Model Configurations

The reviewed studies adopted different YOLO architectures and improvement strategies.

| Study | Model | Main Methodological Approach |
|---|---|---|
| Huang et al. (2025) | YOLOv11n-KW-TA-FP | Dynamic convolution, Triple Attention, and FP-IoU loss for concrete crack detection and segmentation |
| Tiwari et al. (2026) | YOLO11n-seg | Lightweight crack detection and segmentation |
| Li et al. (2025) | YOLOv11-based CRS and FIG-YOLO | Attention mechanisms and fuzzy information |
| Abbas et al. (2026) | YOLO26s | Multi-class pavement crack detection and synthetic image degradation experiments |
| Xu et al. (2026) | YOLOv12-based DCN-YOLO | Deformable convolution for detecting multiple concrete dam defects |
| Al-Qadri et al. (2025) | YOLOv8 | Comparative evaluation for bridge crack detection |
| Pan et al. (2025) | RM-YOLOv5s | Histogram equalisation, small-object detection layer, RepViT, and Soft-NMS |
| Karimi et al. (2025) | YOLOv5 | Crack detection across different construction materials |
| Dubey et al. (2025) | YOLOv5 | Comparison with multi-template matching for small metal-surface cracks |

The reviewed studies demonstrate the use of attention mechanisms, lightweight architectures, deformable convolutions, image enhancement, segmentation, and small-object detection to improve crack detection performance.

## 3. Reported Limitations and Unresolved Challenges

The following challenges emerged from the reviewed studies:

- **Environmental sensitivity:** Changes in illumination, blur, shadows, fog, and other image conditions can affect detection performance.
- **Small and thin cracks:** Hairline, narrow, and irregular cracks remain challenging, particularly when image resolution is limited.
- **Background interference:** Shadows, stains, surface textures, and other background features can produce false detections.
- **Dataset limitations:** Some studies rely on specific locations, materials, or relatively restricted datasets, limiting the evidence available about generalisation.
- **Annotation reliability:** Inconsistent labels and difficult crack boundaries can affect model training and evaluation.
- **Computational efficiency:** Architectural improvements may increase model complexity, creating a trade-off between detection performance and deployment requirements.
- **Limited robustness evaluation:** Several studies report improvements in clean-image detection performance without systematically examining model behaviour under different degraded image conditions.

## 4. Findings on Robustness Evaluation

An important observation is that robustness has already received some attention in YOLO-based crack detection research.

Two studies in the reviewed set provide particularly relevant evidence:

- **Tiwari et al. (2026):** Evaluated YOLO11n-seg under reduced brightness. At 60% reduced brightness, the reported mask mAP@0.5 decreased from 58.7% to 56.6%, representing a reduction of 2.1 percentage points.
- **Abbas et al. (2026):** Evaluated YOLO26s under synthetic rain, fog, low-light, motion-blur, and shadow conditions. Their findings indicate substantial sensitivity to some degradations, particularly motion blur.

Huang et al. (2025) also investigated data scarcity and used Gaussian noise augmentation. However, these experiments should not be interpreted as equivalent to systematically testing a trained model on noise-corrupted test images.

This distinction is important:

- **Training augmentation:** Applies transformations to training images to improve model learning.
- **Data scarcity evaluation:** Examines performance when the amount of training data is reduced.
- **Test-time corruption evaluation:** Tests a trained model using degraded images to measure its robustness.

These approaches address different research questions.

## 5. Potential Opportunities for Further Investigation

Within the nine studies reviewed, the following research opportunities were identified:

1. **Multi-corruption evaluation:** Investigate YOLO11 performance under several controlled image degradation conditions rather than focusing on a single condition.
2. **Severity-based assessment:** Examine how detection performance changes as corruption severity increases.
3. **Clean-versus-corrupted comparison:** Establish a clean test-set baseline and quantify performance degradation under each corruption condition.
4. **Robustness improvement:** Investigate suitable methods for improving detection performance under degraded image conditions.
5. **Performance trade-off assessment:** Determine whether robustness improvements affect clean-image accuracy, model complexity, and inference speed.

The literature suggests a potential research gap in the systematic evaluation and improvement of YOLO11 for concrete crack detection under multiple controlled image corruptions and graded severity levels.

This is a candidate research gap identified within the nine reviewed studies, not proof that no other published research has addressed it.

## 6. Day 5 Outcomes

The following activities were completed:

- Reviewed nine recent YOLO-based crack and defect detection studies.
- Compared their model architectures and methodological approaches.
- Examined reported performance, limitations, and unresolved challenges.
- Distinguished test-time corruption evaluation from data augmentation and data-scarcity experiments.
- Developed a comparative literature review matrix.
- Identified potential research opportunities relevant to the YOLO11 robustness study.

### Main Conclusion

Existing studies demonstrate progress in YOLO-based crack detection, including early robustness investigations. However, within the reviewed literature, there remains an opportunity to conduct a more systematic, multi-corruption and severity-based robustness evaluation of YOLO11 for concrete crack detection, followed by experimentally validated improvements.

## 7. Project Documentation

The detailed comparative literature review is documented in:

`literature_comparison_matrix.md`

This file contains the detailed paper-by-paper comparison and should be retained in the project repository as the supporting literature-review record.

**Note:** Numerical and bibliographic discrepancies identified during the review should be verified against the original papers before the findings are used in a thesis or publication.
