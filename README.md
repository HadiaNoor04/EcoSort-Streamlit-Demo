# ♻️ EcoSort AI – AI-Based Waste Classification and Smart Recycling Assistant

## 1. Project Overview

EcoSort AI is an AI-powered waste classification and smart recycling assistant designed to help users identify different types of waste and learn how to dispose of them responsibly.

The application uses a trained MobileNetV2 deep learning model to classify uploaded or captured waste images into six categories. It also provides recycling information, disposal instructions, and environmental benefits.

## 2. Problem Statement

Improper waste disposal is a major environmental problem. Many people do not know how to identify recyclable waste or dispose of it correctly.

EcoSort AI addresses this problem by using Artificial Intelligence to identify waste categories and guide users towards responsible waste management and recycling practices.

## 3. Project Information

- Project Title: AI-Based Waste Classification and Smart Recycling Assistant
- Project Name: EcoSort AI
- Course: Artificial Intelligence
- Project Track: Track B – Product
- Team Members:
  - Hadia Noor – AI Model Training, Evaluation and GitHub Management
  - Momna Zia – Streamlit Application Development and Model Integration

## 4. Technologies Used

- Python
- TensorFlow
- Keras
- MobileNetV2
- Google Colab
- Streamlit
- NumPy
- Pillow (PIL)
- Git and GitHub

## 5. Waste Categories

The trained model classifies waste into six categories:

1. Plastic
2. Paper
3. Glass
4. Metal
5. Cardboard
6. Organic Waste

## 6. Model Development

The EcoSort AI model was developed using MobileNetV2 and Transfer Learning.

The model training and fine-tuning process was performed using TensorFlow and Google Colab.

Dataset classes were prepared for six waste categories. Class weights were also used to help address class imbalance during training.

### Model Performance

| Model | Test Accuracy |
|---|---:|
| Base Model | 88.97% |
| Fine-Tuned Model | 92.15% |

The fine-tuned model achieved an improved test accuracy of 92.15%.

## 7. Application Features

- Upload a waste image for classification.
- Capture an image using the camera.
- Predict the waste category using the trained AI model.
- Display prediction confidence.
- View recycling methods and disposal instructions.
- Explore classification history.

## 8. Project Structure

The repository contains the Streamlit application, trained model, supporting files, and project documentation.

Example structure:

EcoSort-AI/
│
├── app.py
├── requirements.txt
├── fine_tuned_best_model.keras
│
├── pages/
│   ├── _Home.py
│   └── _History.py
│
├── README.md

## 9. Installation and Setup

### Step 1: Clone the Repository

git clone https://github.com/HadiaNoor04/EcoSort-Streamlit-Demo.git

### Step 2: Open the Project Folder

cd EcoSort-Streamlit-Demo

### Step 3: Activate the Python Virtual Environment

The application uses a Python 3.12 virtual environment.

For Windows, activate the environment using:

"C:\Path\To\venv312\Scripts\activate.bat"

### Step 5: Install Required Libraries
pip install -r requirements.txt

### Step 6: Run the Application
python -m streamlit run app.py --server.address 0.0.0.0

The application will start, and the local URL will be displayed in the terminal. The network address can be used to access the application from other devices on the same network, subject to network and firewall settings.

## 10. Live Demo

Streamlit Application:https://ecosort-app-demo-ddqukarc84sasff82xmd9y.streamlit.app/Home

**GitHub Repository:** https://github.com/HadiaNoor04/EcoSort-Streamlit-Demo
**Demo Video:** https://drive.google.com/file/d/1X63npT0SJQ29dmDGcBLY4UN_tx8JgAhH/view?usp=sharing

## 11. Limitations

- The model is trained to recognize only six predefined waste categories.
- Prediction performance may vary depending on image quality, lighting, background, and camera angle.
- The model may not correctly classify unusual or unseen waste items.
- Classification confidence does not guarantee that every prediction is correct.
- The application provides general recycling guidance, which may vary according to local recycling facilities.

## 12. AI Tools Usage Statement

ChatGPT was used as an assistance tool during project development for understanding technical concepts, troubleshooting errors, improving code, and guidance related to model training and application development.

All generated suggestions and code were reviewed, modified where necessary, and tested by the team. The team is responsible for understanding and explaining the project's implementation and results.

## 13. Team Contributions

Momna Zia:
- Dataset preparation and preprocessing.
- MobileNetV2 model training and fine-tuning.
- Model evaluation and performance analysis.
- GitHub repository management and code updates.

Hadia Noor:
- Streamlit application interface development.
- Image upload and camera capture functionality.
- Integration of the trained AI model with Streamlit.
- Display of classification results and confidence scores.
- GitHub repository management and code updates.

