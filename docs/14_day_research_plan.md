# 14-Day Research Plan

## Robust YOLO11-Based Concrete Crack Detection

**Research Period:** 2–16 December 2026  
**Duration:** 14 Days  
**Purpose:** Research development and preliminary progress review  
**Status:** In Progress

---

## 1. Research Plan Overview

This research plan outlines the activities to be undertaken over a 14-day period to establish the methodological foundation for a YOLO11-based concrete crack detection study.

The initial phase focuses on understanding the available data, assessing annotation quality, reviewing relevant literature, and establishing a reproducible baseline detection model. The subsequent phase focuses on identifying a research gap, formulating a technically justified improvement, and conducting preliminary experiments.

The overall objective is to develop a clear and evidence-based research direction and prepare a meaningful progress report for supervisory review.

## 2. Research Objectives for the Review Period

The activities outlined in this plan are intended to achieve the following objectives:

1. Establish an organised and reproducible research environment.
2. Examine the characteristics and reliability of the available data.
3. Investigate relevant developments in YOLO-based concrete crack detection.
4. Establish a baseline YOLO11 object detection model.
5. Identify a specific limitation in the baseline or existing approaches.
6. Develop and implement a technically justified preliminary improvement.
7. Evaluate the preliminary approach and document the findings.

---

## 3. Week One: Data Understanding and Baseline Development

**Focus:** Establishing the research foundation and evaluating the baseline approach.

### Day 1 — Project Organisation

- Finalise the dataset documentation.
- Verify the YOLO11 `data.yaml` configuration.
- Check dataset directory integrity and organisation.
- Document the workflow of the supervisor-provided YOLO11 notebook.
- Organise the research repository and supporting documentation.

**Expected outcome:** A properly organised research environment with verified configuration and documentation.

### Day 2 — Dataset Visualisation

- Display representative concrete crack images.
- Visualise ground-truth bounding-box annotations.
- Inspect annotation alignment with the corresponding images.
- Examine variations in crack appearance and morphology.

**Expected outcome:** A visual understanding of the data and its annotation characteristics.

### Day 3 — Exploratory Data Analysis

- Examine image dimensions and resolutions.
- Analyse bounding-box size distributions.
- Investigate crack distribution and spatial characteristics.
- Examine class balance and relevant image characteristics.

**Expected outcome:** A preliminary statistical description of the data and its characteristics.

### Day 4 — Dataset Reliability Assessment

- Identify exact duplicate images.
- Investigate potential near-duplicates across data splits.
- Review annotation consistency.
- Examine potential data leakage between training, validation, and test sets.
- Preserve original images and annotations throughout the investigation.

**Expected outcome:** An assessment of dataset reliability and potential sources of experimental bias.

### Day 5 — Literature Review

- Review recent research on YOLO-based concrete crack detection.
- Examine the methodologies and model configurations adopted in relevant studies.
- Identify reported limitations and unresolved challenges.
- Develop a comparative literature review table.
- Identify potential opportunities for further investigation.

**Expected outcome:** A preliminary understanding of the research landscape and potential research gaps, supported by approximately 10–15 relevant publications.

### Day 6 — Baseline Model Preparation

- Configure the YOLO11 object detection framework.
- Assess computational requirements and CPU compatibility.
- Conduct a small training smoke test.
- Prepare reproducible training and evaluation scripts.
- Document the baseline model configuration and experimental parameters.

**Expected outcome:** A functional baseline training pipeline with documented configurations.

### Day 7 — Baseline Model Evaluation

- Evaluate the baseline model where computationally feasible.
- Record available performance metrics.
- Examine prediction outputs and detection errors.
- Identify preliminary model limitations.
- Document experimental observations and implementation challenges.

**Expected outcome:** Initial baseline results or documented computational feasibility findings.

---

## 4. Week Two: Research Gap and Preliminary Method Development

**Focus:** Identifying a defensible research contribution and evaluating an initial improvement.

### Day 8 — Research Gap Identification

- Compare findings from the literature review.
- Examine limitations identified in existing approaches.
- Relate relevant research limitations to observations from the baseline investigation.
- Select one specific and technically defensible research problem for further investigation.

**Expected outcome:** A clearly articulated preliminary research gap.

### Day 9 — Research Design

- Formulate the research question.
- Develop a testable research hypothesis.
- Define the proposed research methodology.
- Identify the experimental variables and evaluation criteria.
- Establish how the proposed approach will be compared with the baseline.

**Expected outcome:** A preliminary experimental research design.

### Day 10 — Proposed Methodological Improvement

- Develop a technically justified improvement based on the identified research gap.
- Review the feasibility of the proposed modification.
- Define the expected benefits and possible limitations.
- Establish an appropriate evaluation strategy.

**Expected outcome:** A clearly defined preliminary methodological improvement.

*Research principle: Architectural modifications or additional modules will not be introduced without a defensible technical motivation and supporting evidence.*

### Day 11 — Preliminary Implementation

- Implement the selected methodological improvement.
- Integrate it into the existing experimental workflow.
- Verify implementation correctness.
- Conduct preliminary execution tests.
- Document implementation details and challenges.

**Expected outcome:** A functional preliminary implementation suitable for controlled experimentation.

### Day 12 — Preliminary Experiments

- Conduct a manageable experiment using the baseline and proposed approaches.
- Maintain comparable experimental conditions.
- Evaluate relevant performance metrics.
- Examine prediction outputs and potential improvements.
- Document experimental limitations and observations.

**Expected outcome:** Preliminary comparative findings, where computationally feasible.

### Day 13 — Research Documentation

- Consolidate the research methodology.
- Document the baseline configuration and experimental observations.
- Prepare relevant tables and visualisations.
- Summarise the identified research gap and proposed contribution.
- Document limitations, unresolved issues, and future research activities.

**Expected outcome:** A structured preliminary research progress report.

### Day 14 — Supervisor Progress Presentation

Prepare a concise presentation covering:

1. Research background and motivation.
2. Research objectives and current progress.
3. Data investigation and preliminary findings.
4. Relevant literature and identified research gap.
5. Baseline model and available experimental results.
6. Proposed methodological improvement.
7. Preliminary comparative findings, if available.
8. Limitations and proposed next steps.

**Expected outcome:** A coherent progress presentation demonstrating the work completed, the current research direction, and the proposed continuation of the study.

---

## 5. Expected Deliverables

The following deliverables are targeted for completion by the end of the review period.

| Deliverable | Expected output |
|---|---|
| Research documentation | Organised project README and dataset documentation |
| Dataset analysis | Visualisations and preliminary statistical analysis |
| Dataset reliability assessment | Duplicate investigation and annotation consistency assessment |
| Literature review | Comparative review of approximately 10–15 relevant publications |
| Baseline model | YOLO11 baseline results or documented feasibility assessment |
| Preliminary research proposal | Research gap, research question, hypothesis, and proposed methodology |

## 6. Experimental and Research Principles

The following principles will guide the research throughout the review period.

### 6.1 Evidence-Based Method Development

Proposed improvements must be motivated by identified limitations, relevant literature, or experimental observations. Architectural complexity alone will not be considered a research contribution.

### 6.2 Baseline-First Evaluation

The baseline model must be established and its limitations examined before introducing methodological modifications.

### 6.3 Experimental Reproducibility

Model configurations, training parameters, evaluation procedures, and experimental outputs will be documented to facilitate reproducibility.

### 6.4 Data Integrity

Original research data and annotations will be preserved. Any identified anomalies will be investigated and documented before changes are considered.

### 6.5 Transparent Reporting

Only completed and verifiable experiments will be reported as results. Planned activities, preliminary observations, and confirmed findings will be clearly distinguished.

### 6.6 Computational Feasibility

Experiments will be designed in consideration of available computational resources. Where full training is not feasible locally, priority will be given to implementation verification, smoke testing, and reproducible training scripts.

## 7. Progress Monitoring

Progress will be monitored against the daily activities and expected outcomes defined in this document.

Each activity will be updated based on its actual completion status. Supporting evidence may include configuration files, scripts, analysis outputs, visualisations, experiment logs, and research documentation.

A task will only be considered complete when its expected outcome has been achieved and verified.

## 8. Scope of the Progress Review

The 14-day period is intended to establish a defensible research foundation and demonstrate preliminary progress. It does not imply that the final research methodology, novel contribution, or complete experimental evaluation must be concluded within this period.

The research gap and proposed improvement will remain subject to further literature investigation, experimental validation, and supervisory feedback.

---

**Document:** 14-Day Research Plan  
**Project:** Robust YOLO11-Based Concrete Crack Detection  
**Review Period:** 2–16 December 2026  
**Document Status:** Working Research Plan