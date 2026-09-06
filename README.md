# Celebrity Face Recognition using HOG and Logistic Regression

An end-to-end **Face Recognition / Image Classification** project that automatically collects celebrity images from the web using **Selenium WebDriver**, detects and crops faces using **OpenCV Haar Cascade**, extracts **HOG (Histogram of Oriented Gradients)** features, and trains a **Logistic Regression** machine learning model to recognize celebrities.

The trained model achieved an accuracy of approximately **82%** on the test dataset.

---

## 📌 Project Overview

The goal of this project is to build a machine learning pipeline capable of identifying celebrities from images.

Instead of manually collecting and processing images, the project automates the entire data preparation process:

```text
Web Image Search
       ↓
Selenium WebDriver
       ↓
Download Celebrity Images
       ↓
Image Preprocessing
       ↓
Face Detection
(OpenCV Haar Cascade)
       ↓
Face Cropping
       ↓
Select Clear / Valid Faces
       ↓
HOG Feature Extraction
       ↓
Feature CSV Dataset
       ↓
Label Encoding
       ↓
Logistic Regression
       ↓
Celebrity Prediction
```

---

## 🚀 Features

* Automated image collection using Selenium WebDriver
* Stores downloaded celebrity images locally
* Image preprocessing using OpenCV
* Face detection using Haar Cascade Classifier
* Cropping detected celebrity faces
* Selection of images where the face is clearly visible
* HOG feature extraction
* Feature and celebrity-label storage in CSV format
* Label encoding for celebrity names
* Logistic Regression model training
* Model evaluation with approximately **82% accuracy**
* Model and LabelEncoder saved using Joblib
* Reusable prediction pipeline for new images

---

## 🛠️ Technologies Used

### Programming Language

* Python

### Libraries & Tools

* **Selenium** – Automated web browsing and image collection
* **OpenCV** – Image processing and face detection
* **NumPy** – Numerical operations
* **Pandas** – Dataset and CSV management
* **Scikit-learn** – Machine learning and model evaluation
* **scikit-image** – HOG feature extraction
* **Joblib** – Saving and loading trained models and encoders
* **Git & GitHub** – Version control and project management

---

# 📂 Project Workflow

## 1. Data Collection

Celebrity images were collected automatically from the web using **Selenium WebDriver**.

The process:

1. Open the required image search page using Selenium.
2. Search for the celebrity's name.
3. Locate image results.
4. Download the images.
5. Store them locally according to the celebrity name.

Example:

```text
dataset/
│
├── Amitabh_Bachchan/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── image3.jpg
│
├── Shah_Rukh_Khan/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── image3.jpg
│
└── Virat_Kohli/
    ├── image1.jpg
    ├── image2.jpg
    └── image3.jpg
```

This made the data collection process significantly more efficient than manually downloading images.

---

# 2. Image Processing

The collected images were processed using **OpenCV**.

The preprocessing pipeline included:

* Reading images
* Converting images to grayscale
* Detecting faces
* Extracting the face region
* Cropping the detected face
* Checking whether the detected face was suitable for training

---

# 3. Face Detection using Haar Cascade

The project uses the **Haar Cascade Classifier** provided by OpenCV to detect faces.

The basic process is:

```text
Original Image
      ↓
Convert to Grayscale
      ↓
Haar Cascade Face Detection
      ↓
Locate Face
      ↓
Crop Face
```

Only images where the celebrity's face was sufficiently clear and usable were selected for the training dataset.

This helped reduce noise caused by:

* Images without faces
* Multiple unrelated faces
* Very small faces
* Poorly visible faces
* Blurred images
* Incorrect detections

---

# 4. HOG Feature Extraction

After detecting and cropping the face, **Histogram of Oriented Gradients (HOG)** was used to extract features from the images.

HOG represents the structure and shape of an image by analyzing the distribution of image gradients.

The process can be represented as:

```text
Cropped Face
     ↓
Resize / Normalize
     ↓
HOG Feature Extraction
     ↓
Numerical Feature Vector
```

Instead of directly providing the image pixels to the machine learning model, the extracted HOG features were used as the input features.

Example:

```text
Face Image
     ↓
HOG
     ↓
[0.12, 0.45, 0.08, 0.71, ...]
     ↓
Machine Learning Model
```

---

# 5. Creating the Feature Dataset

The extracted HOG features were stored along with the corresponding celebrity name in a CSV file.

Conceptually, the dataset looks like:

| HOG Feature 1 | HOG Feature 2 | HOG Feature 3 | ... | Celebrity   |
| ------------- | ------------- | ------------- | --- | ----------- |
| 0.12          | 0.45          | 0.08          | ... | Celebrity A |
| 0.17          | 0.39          | 0.12          | ... | Celebrity A |
| 0.71          | 0.21          | 0.44          | ... | Celebrity B |
| 0.65          | 0.18          | 0.39          | ... | Celebrity B |

This CSV file became the machine learning dataset.

---

# 6. Label Encoding

Celebrity names are categorical values, so **LabelEncoder** from Scikit-learn was used to convert celebrity names into numerical labels.

For example:

```text
Amitabh Bachchan → 0
Shah Rukh Khan   → 1
Virat Kohli      → 2
```

The trained `LabelEncoder` was saved using **Joblib** so that the same mapping could be reused during prediction.

```python
joblib.dump(label_encoder, "label_encoder.pkl")
```

This prevents the model from receiving inconsistent label mappings when making predictions later.

---

# 7. Machine Learning Model

After feature extraction and label encoding, the dataset was used to train a **Logistic Regression** classifier.

The workflow was:

```text
HOG Features
     ↓
Train/Test Split
     ↓
Logistic Regression
     ↓
Model Training
     ↓
Prediction
     ↓
Accuracy Evaluation
```

Logistic Regression was selected as the classification algorithm because it works well as a baseline classifier for numerical feature vectors and provides a relatively simple and efficient model.

---

# 📊 Model Performance

The trained Logistic Regression model achieved approximately:

## **82% Accuracy**

This result demonstrates that the combination of:

```text
Face Detection
      +
Face Cropping
      +
HOG Features
      +
Logistic Regression
```

can be used to build a working celebrity face recognition system.

> **Note:** Accuracy can vary depending on the celebrities included, dataset size, image quality, train/test split, and preprocessing.

---

# 8. Saving the Trained Model

After training, the Logistic Regression model was saved using **Joblib**.

```python
joblib.dump(model, "celebrity_model.pkl")
```

The LabelEncoder was also saved:

```python
joblib.dump(label_encoder, "label_encoder.pkl")
```

The saved files can later be loaded without retraining the model.

```python
model = joblib.load("celebrity_model.pkl")

label_encoder = joblib.load("label_encoder.pkl")
```

---

# 🔮 Prediction Pipeline

For a new image, the prediction process is:

```text
New Image
    ↓
Image Preprocessing
    ↓
Face Detection
    ↓
Face Cropping
    ↓
HOG Feature Extraction
    ↓
Load Trained Model
    ↓
Logistic Regression Prediction
    ↓
LabelEncoder
    ↓
Celebrity Name
```

For example:

```text
Input Image
     ↓
Detected Face
     ↓
HOG Features
     ↓
Logistic Regression
     ↓
Encoded Label: 2
     ↓
LabelEncoder
     ↓
"Virat Kohli"
```

---

# 📁 Project Structure

```text
Celebrity-Face-Recognition/
│
├── dataset/
│   ├── Celebrity_1/
│   ├── Celebrity_2/
│   └── Celebrity_3/
│
├── cropped_faces/
│   ├── Celebrity_1/
│   ├── Celebrity_2/
│   └── Celebrity_3/
│
├── model/
│   ├── celebrity_model.pkl
│   └── label_encoder.pkl
│
├── data/
│   └── celebrity_features.csv
│
├── haarcascade/
│   └── haarcascade_frontalface_default.xml
│
├── collect_images.py
├── face_detection.py
├── feature_extraction.py
├── train_model.py
├── predict.py
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/celebrity-face-recognition.git
```

Navigate to the project:

```bash
cd celebrity-face-recognition
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment.

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 📦 Requirements

The project requires libraries such as:

```text
opencv-python
numpy
pandas
scikit-learn
scikit-image
selenium
joblib
```

---

# ▶️ Running the Project

### Step 1 — Collect Images

Run the Selenium image collection script:

```bash
python collect_images.py
```

This downloads and stores celebrity images.

### Step 2 — Detect and Crop Faces

```bash
python face_detection.py
```

This detects faces using Haar Cascade and creates cropped face images.

### Step 3 — Extract HOG Features

```bash
python feature_extraction.py
```

This extracts HOG features and stores them in the CSV dataset.

### Step 4 — Train the Model

```bash
python train_model.py
```

This trains the Logistic Regression classifier and saves:

```text
celebrity_model.pkl
label_encoder.pkl
```

### Step 5 — Predict a Celebrity

```bash
python predict.py
```

The prediction script processes a new image and predicts the corresponding celebrity.

---

# 🧠 Key Concepts Demonstrated

This project demonstrates practical knowledge of:

* Web automation
* Data collection
* Image processing
* Computer Vision
* Face detection
* Feature engineering
* HOG feature extraction
* Data preprocessing
* Label encoding
* Supervised machine learning
* Classification
* Model evaluation
* Model serialization
* Python programming
* Git/GitHub

---

# 📈 Future Improvements

The project can be improved further by:

* Increasing the size and diversity of the dataset
* Adding more celebrities
* Improving face-quality filtering
* Detecting and handling multiple faces
* Using CNN-based feature extraction
* Using transfer learning with models such as ResNet or MobileNet
* Comparing Logistic Regression with SVM, Random Forest, and other classifiers
* Adding confidence scores to predictions
* Building a web interface using Flask/Django/Streamlit
* Deploying the model as an API
* Adding real-time webcam-based face recognition

---

# 🎯 Learning Outcome

Through this project, I gained practical experience in building an end-to-end machine learning pipeline starting from **automated data collection to model training and prediction**.

The project helped me understand how raw images can be transformed into meaningful numerical features using **HOG**, how those features can be used for classification using **Logistic Regression**, and how trained models and preprocessing components can be saved and reused using **Joblib**.

---

## 👨‍💻 Author

**Umesh Jadhav**

If you found this project useful, feel free to ⭐ the repository.
