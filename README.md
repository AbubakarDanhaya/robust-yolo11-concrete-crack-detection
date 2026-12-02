# Robust YOLO11-Based Concrete Crack Detection

## 1. Introduction

Concrete cracks are among the most common indicators of deterioration in reinforced concrete structures. Their timely identification and assessment are important for structural condition evaluation, maintenance planning, and infrastructure safety.

Recent advances in computer vision and deep learning have created opportunities for automating crack detection. In particular, object detection models can identify and localise cracks in images, potentially reducing the time and subjectivity associated with conventional visual inspection.

This research investigates the application of the YOLO11 object detection framework to automated concrete crack detection, with an emphasis on developing a reliable and experimentally validated approach suitable for structural health monitoring applications.

## 2. Research Problem and Motivation

Although deep learning-based object detection has demonstrated promising performance in infrastructure inspection, reliable crack detection remains challenging. Variations in crack appearance, image quality, illumination, surface texture, and background conditions can affect model performance.

Furthermore, high detection accuracy under controlled experimental conditions does not necessarily guarantee reliable performance under different imaging conditions.

This research therefore seeks to investigate the performance of YOLO11 for concrete crack detection and examine approaches that may improve its reliability for practical structural inspection scenarios.

## 3. Research Aim and Objectives

### Aim

To investigate and develop a reliable YOLO11-based approach for automated concrete crack detection, with potential application to structural health monitoring.

### Objectives

1. Establish a reproducible baseline for concrete crack detection using the YOLO11 framework.
2. Evaluate the baseline model using appropriate object detection performance metrics.
3. Investigate factors that may influence crack detection performance.
4. Identify limitations in the baseline model through quantitative evaluation and qualitative analysis.
5. Develop and experimentally evaluate suitable improvements to the baseline approach.
6. Assess the implications of the findings for automated structural inspection.

## 4. Research Methodology

The research will follow a systematic experimental approach.

### 4.1 Baseline Model Development

A pretrained YOLO11 model will be fine-tuned for concrete crack detection. The initial implementation will establish a reference performance against which subsequent experiments can be compared.

### 4.2 Model Evaluation

The trained model will be evaluated using standard object detection metrics, including:

- Precision
- Recall
- F1-score
- Mean Average Precision at IoU 0.50 (mAP@0.50)
- Mean Average Precision across IoU thresholds 0.50–0.95 (mAP@0.50:0.95)

### 4.3 Performance Analysis

Quantitative results will be complemented by qualitative examination of model predictions. Particular attention will be given to detection failures, missed cracks, false positives, and localisation errors.

### 4.4 Model Improvement

Based on the baseline findings and relevant literature, potential improvements will be identified and investigated experimentally. Any proposed modification will be evaluated against the baseline under comparable experimental conditions.

### 4.5 Comparative Evaluation

The performance of the improved approach, where applicable, will be compared with the baseline model to determine whether the proposed changes provide measurable benefits.

## 5. Research Evaluation and Experimental Considerations

The experiments will be designed to support fair and reproducible comparisons. Model configurations, training parameters, evaluation procedures, and relevant implementation details will be documented.

The research will distinguish between observed experimental results and proposed improvements. Claims concerning robustness, generalisation, or practical applicability will be made only where supported by appropriate experiments.

## 6. Computational Environment

The initial development environment consists of:

- Operating system: Ubuntu 22.04 through Windows Subsystem for Linux (WSL)
- Programming language: Python
- Deep learning framework: PyTorch
- Object detection framework: Ultralytics YOLO11
- Development environment: Visual Studio Code

Computational configurations will be documented to support reproducibility and facilitate subsequent experimentation.

## 7. Research Integrity and Reproducibility

The research will follow principles of experimental transparency and reproducibility.

Key practices include:

- Maintaining clear separation between training, validation, and testing procedures.
- Preserving the integrity of original research materials.
- Recording model configurations and experimental parameters.
- Reporting evaluation results accurately.
- Avoiding unsupported performance or novelty claims.
- Documenting modifications to the baseline implementation.

## 8. Project Organisation

The repository is organised to support systematic development, experimentation, and documentation.

As the research progresses, implementation scripts, experimental configurations, evaluation outputs, and supporting documentation will be maintained in clearly organised directories.

## 9. Current Research Status

The project is currently at the preliminary investigation and methodology development stage.

Initial work has focused on establishing the research environment, examining the provided implementation workflow, and identifying the methodological considerations required for a reliable baseline experiment.

The immediate next stage is to establish and evaluate the baseline YOLO11 model before determining the most appropriate research improvements.

## 10. Expected Research Outcomes

The research is expected to provide:

1. An experimentally evaluated YOLO11 baseline for concrete crack detection.
2. An assessment of the model's strengths and limitations.
3. Evidence-based recommendations for improving detection performance.
4. A reproducible experimental workflow.
5. Findings that may contribute to the application of computer vision in structural health monitoring.

---

**Research status:** Ongoing — Preliminary Investigation and Methodology Development.