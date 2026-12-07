VisionGuard AI
An Explainable Deep Learning-Based System for Retinal Disease Classification Using OCT Images
   
Overview
VisionGuard AI is an explainable deep learning system that classifies retinal Optical Coherence Tomography (OCT) images into four categories. It combines an EfficientNetB0 model with Gradient-weighted Class Activation Mapping (Grad-CAM) and a Django-based web application to provide predictions and visual explanations.

The project aims to support retinal image analysis and improve the interpretability of AI-assisted disease classification.
Key Features
- Automated classification of retinal OCT images.
- Transfer learning and fine-tuning using EfficientNetB0.
- Grad-CAM heatmaps for visual explainability.
- Django-based web interface for image upload and prediction.
- Analysis history and PDF report generation.
- Model evaluation using accuracy, precision, recall, F1-score and confusion matrix.
Disease Categories
Class	Description
CNV	Choroidal Neovascularization
DME	Diabetic Macular Edema
DRUSEN	Deposits beneath the retina
NORMAL	Normal category in the OCT dataset


Technology Stack
Component	Technology
Programming language	Python
Deep learning	TensorFlow, Keras
Model architecture	EfficientNetB0
Explainable AI	Grad-CAM
Backend	Django
Frontend	HTML, CSS, JavaScript
Database	SQLite
Data analysis and visualization	NumPy, Pandas, Matplotlib, Seaborn
Development	Jupyter Notebook, VS Code, Git


## System Workflow

<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/4f03f911-322c-4e2f-a4b1-30deba2a7cf4" />

Dataset
The system uses a retinal OCT image dataset obtained from Kaggle, containing four classification categories.
Dataset split	Images
Training	76,515
Validation	21,861
Testing	10,933
Total	109,309


- Input image size: 224 × 224 pixels
- Batch size: 32
- Number of classes: 4
<!-- Add the exact Kaggle dataset URL here. -->Model Architecture and Methodology
1. Preprocess OCT images to match the model input dimensions.
2. Initialize EfficientNetB0 with pretrained ImageNet weights.
3. Apply transfer learning and fine-tuning for retinal disease classification.
4. Evaluate the trained model on the held-out test set.
5. Generate Grad-CAM heatmaps to highlight regions influencing predictions.
6. Integrate the trained model into the Django web application.
Model Performance
The final model achieved approximately 92% test accuracy on 10,933 OCT images.
Class	Precision	Recall	F1-score	Support
CNV	0.97	0.92	0.94	3,746
DME	0.84	0.92	0.88	1,161
DRUSEN	0.60	0.83	0.70	887
NORMAL	0.98	0.93	0.96	5,139
Macro average	0.85	0.90	0.87	10,933
Weighted average	0.93	0.92	0.92	10,933


The model performs strongly on CNV and NORMAL images. DRUSEN has comparatively lower precision, indicating a higher proportion of false-positive predictions for this class.
Explainable AI — Grad-CAM
Grad-CAM produces heatmaps highlighting image regions that contribute to the model's predicted class. These visualizations provide additional insight into model behavior but do not establish clinical correctness or confirm disease localization.
<!-- Add Grad-CAM examples and the confusion matrix here using Markdown image links. -->
Application Screenshots
## Application Screenshots

### Home Page
![Home Page](screenshots/homepage.png)

### Login Page
![Login Page](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### OCT Image Upload
![OCT Image Upload](screenshots/image_upload.png)

### Disease Prediction
![Disease Prediction](screenshots/prediction.png)

### Grad-CAM Visualization
![Grad-CAM](screenshots/gradcam.png)

### Analysis History
![Analysis History](screenshots/history.png)

## Installation and Setup
1. Clone the repository
git clone https://github.com/RN07Gupta/VisionGuard-AI.git
cd VisionGuard-AI
2. Create a virtual environment
python -m venv venv
Windows (PowerShell):
.\venv\Scripts\Activate.ps1
Linux/macOS:
source venv/bin/activate
3. Install dependencies
python -m pip install -r requirements.txt
4. Download the trained model
The trained model and dataset are intended to be distributed separately from the source code because of their size.

Model download: Link to be added.

Place the downloaded model at:
models/eye_disease_model.keras
5. Configure Django and initialize the database
Configure any required environment variables according to the project's Django settings. From the directory containing manage.py, run:
python manage.py migrate
6. Run the development server
python manage.py runserver
Open http://127.0.0.1:8000/ in your browser.
Future Scope
- Improve classification performance for DRUSEN and other challenging cases.
- Evaluate the model on independent datasets and diverse imaging devices.
- Introduce additional retinal disease categories.
- Explore model optimization for faster inference.
- Conduct clinical validation with qualified ophthalmologists.
- Explore secure cloud deployment and integration with clinical workflows.
Contributors
- Aryan Gupta, Abhishek Pal, Chandan Maurya
<!-- Add other project contributors and their roles before publication. -->Disclaimer
VisionGuard AI is intended for academic and research purposes. It has not been established as a clinically validated diagnostic system and must not be used as a substitute for professional medical advice, diagnosis or treatment.
License
No license has been specified in this README. Refer to the repository's LICENSE file if one is added.
