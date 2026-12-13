# EcoSort AI - Dataset Documentation

## 1. Dataset Name

Waste Classification Dataset

## 2. Dataset Creator

Gary Thung and Mindy Yang.

## 3. Dataset Source

The dataset is used in the EcoSort AI project to train and evaluate an AI-based waste classification model.

- **Platform:** Kaggle
- **Original Dataset Page:** https://www.kaggle.com/datasets/asdasdasasdas/garbage-classification
- **Access Date:** 01-December

## 4. Dataset Description

The dataset contains images of different types of waste materials.

It consists of six waste categories:

- Cardboard
- Glass
- Metal
- Organic Waste
- Paper
- Plastic

The dataset contains a total of 4,390 images distributed across the six categories.

### Class Distribution

| Waste Category | Number of Images |
|---|---:|
| Cardboard | 403 |
| Glass | 501 |
| Metal | 410 |
| Organic Waste | 2,000 |
| Paper | 594 |
| Plastic | 482 |
| **Total** | **4,390** |

## 5. Dataset Licence

- **Licence Name:** MIT License
- **Licence URL:** https://github.com/garythung/trashnet/blob/master/LICENSE

The dataset is used according to the terms and conditions of its original licence. Appropriate credit is given to the original dataset creator and source.

## 6. Dataset Usage in EcoSort AI

The dataset is used in the EcoSort AI project to develop an AI-based waste classification system using MobileNetV2 and TensorFlow.

The dataset is used for:

- Training the waste classification model.
- Applying transfer learning and fine-tuning.
- Evaluating model performance.
- Classifying waste images into six categories.
- Supporting recycling recommendations and disposal guidance.

## 7. Dataset Split

The dataset was divided into three subsets:

| Dataset Split | Number of Images |
|---|---:|
| Training Set | 3,071 |
| Validation Set | 657 |
| Testing Set | 662 |
| **Total** | **4,390** |

The training set is used to train the model, the validation set is used to monitor model performance, and the testing set is used for final evaluation.

## 8. Dataset Files and Download Links

Dataset Folder: Garbage Classification Dataset

Dataset Format: JPG image files

Original Dataset Page: https://www.kaggle.com/datasets/asdasdasasdas/garbage-classification

Original Dataset Repository: https://github.com/garythung/trashnet

Download Link: https://www.kaggle.com/datasets/asdasdasasdas/garbage-classification

Large dataset files are not included in the GitHub repository. Dataset source and download instructions are provided in this documentation.

## 9. Data Preprocessing

The dataset images are prepared for MobileNetV2 model training.

The preprocessing pipeline includes:

- Resizing images to 224 × 224 pixels.
- Preparing image data for the model input.
- Applying the preprocessing required by the MobileNetV2 architecture.
- Organizing images according to their respective waste categories.

## 10. Model Training and Evaluation

The dataset is used with transfer learning based on the MobileNetV2 architecture.

The model is trained and fine-tuned using TensorFlow in Google Colab.

The fine-tuned model achieved a test accuracy of approximately 92.15%.

## 11. Dataset Limitations

The dataset has an imbalanced class distribution, as the number of images varies across waste categories.

For example, Organic Waste has more images than the other categories. Class weights were applied during model training to help address this imbalance.

The model's predictions may also be affected by image quality, lighting conditions, background objects, and variations in waste appearance.

## 12. Dataset Availability

The original dataset is obtained from [Enter original source].

Users can access the dataset through its official source, subject to the applicable licence and usage conditions.

## 13. Attribution and Citation

Please provide appropriate credit to the original dataset creator and source when using this dataset.

**Dataset Citation:**

Thung, G., & Yang, M. (2016). *Classification of Trash for Recyclability Status*. Stanford University, CS229 Project.

Original Dataset Repository:
https://github.com/garythung/trashnet

Kaggle Dataset:
https://www.kaggle.com/datasets/asdasdasasdas/garbage-classification