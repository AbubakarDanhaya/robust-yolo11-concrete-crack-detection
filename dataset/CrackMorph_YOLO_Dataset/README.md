# CrackMorph YOLO Dataset

## 1. Dataset Overview

The **CrackMorph YOLO Dataset** is an image dataset organised for object detection research involving concrete crack identification.

The dataset contains JPG images and corresponding YOLO-format bounding-box annotations. It is divided into three subsets: training, validation, and testing.

The dataset is intended for developing, training, validating, and evaluating deep-learning-based concrete crack detection models, including YOLO-based object detectors.

## 2. Dataset Statistics

| Split | Number of Images | Number of Label Files |
|---|---:|---:|
| Training | 8,415 | 8,415 |
| Validation | 1,052 | 1,052 |
| Testing | 1,052 | 1,052 |
| **Total** | **10,519** | **10,519** |

### Class Information

The dataset contains one object class:

| Class ID | Class Name |
|---|---|
| 0 | crack |

## 3. Directory Structure

The dataset follows the standard YOLO directory organisation.

```text
CrackMorph_YOLO_Dataset/
│
├── images/
│   ├── train/
│   ├── val/
│   └── test/
│
├── labels/
│   ├── train/
│   ├── val/
│   └── test/
│
└── data.yaml
```

### Directory Descriptions

- `images/train/`: Images used to train the object detection model.
- `images/val/`: Images used during validation and model selection.
- `images/test/`: Images reserved for final model evaluation.
- `labels/train/`: Bounding-box annotations corresponding to training images.
- `labels/val/`: Bounding-box annotations corresponding to validation images.
- `labels/test/`: Bounding-box annotations corresponding to testing images.
- `data.yaml`: Dataset configuration file specifying dataset paths and class information.

Each image has a corresponding annotation file with the same filename and a `.txt` extension.

## 4. Annotation Format

The annotations use the YOLO bounding-box format.

Each annotation line contains five values:

```text
class_id x_center y_center width height
```

Where:

- `class_id`: Integer representing the object category. The crack class is assigned ID `0`.
- `x_center`: Normalised horizontal coordinate of the bounding-box centre.
- `y_center`: Normalised vertical coordinate of the bounding-box centre.
- `width`: Normalised bounding-box width.
- `height`: Normalised bounding-box height.

The bounding-box coordinates and dimensions are represented as values relative to the image dimensions.

For example:

```text
0 0.48296431 0.50000000 0.37670477 1.00000000
```

This represents a crack bounding box with class ID `0`, whose centre and dimensions are expressed in normalised coordinates.

An annotation file may contain multiple lines when an image contains multiple annotated crack instances.

## 5. Dataset Configuration

The YOLO dataset configuration should contain the following information:

```yaml
train: images/train
val: images/val
test: images/test

nc: 1

names:
  0: crack
```

This configuration identifies the three dataset splits and specifies the single object class.

## 6. Intended Research Application

This dataset is being used in a research project focused on concrete crack detection using deep-learning-based object detection.

The planned research workflow includes:

1. Dataset exploration and visual inspection.
2. Data preparation and annotation review.
3. Baseline model development using YOLO11.
4. Model training and validation.
5. Performance evaluation using object detection metrics.
6. Investigation of potential model improvements and robustness.

The primary objective is to investigate the performance and reliability of deep-learning approaches for detecting concrete cracks in images.

## 7. Dataset Provenance and Usage

The dataset was provided for the research project.

Further information about its original publication, collection procedure, annotation methodology, and redistribution licence should be confirmed with the dataset provider before external redistribution or publication.

---

**Note:** This README documents the dataset organisation and information currently verified during project preparation. It does not claim that all annotations have undergone complete quality validation.