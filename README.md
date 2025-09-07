# 🌱 Plant Disease Prediction using CNN + Docker

This project is a **Plant Disease Classification App** built with **Convolutional Neural Networks (CNNs)** using TensorFlow.  
It allows users to upload a **leaf image**, and the system predicts whether the leaf is healthy or diseased.  
The app is containerized with **Docker** for easy deployment.

---

## Features

- **Leaf Image Prediction** – Upload a leaf image to check if it’s healthy or diseased.  
- **CNN-based Model** – Uses a trained Convolutional Neural Network for accurate detection.  
- **Non-Leaf Filtering** – Rejects unrelated images with confidence checks.  
- **Streamlit UI** – Simple interface with image preview and “Classify” button.  
- **Image Preprocessing** – Pillow & OpenCV handle resizing and validation.  
- **Dockerized App** – Portable, reproducible setup with Docker.  
 

---

##  Technologies Used

- **TensorFlow / Keras** : used to train the Convolutional Neural Network (CNN) that learns to detect plant diseases from leaf images.
- **Pillow (PIL)** : Image library which is used to display the image
- **OpenCV** : Used for additional image validation (leaf detection heuristics like green pixel ratio).
- **Streamlit** : Used for the User Interface for web app
- **Docker & Docker Compose** : Containerizes the app which makes it reproducible in other machines more efficient

---

## How to Run Locally (without Docker)
1. Clone the repository:
```
git clone https://github.com/your-username/plant-disease-prediction.git
cd plant-disease-prediction
```
2. Install dependencies:
```
pip install -r requirements.txt
```

3. Run the Streamlit app:
```
streamlit run main.py
```

4. Open browser → http://localhost:8501

##  Run with Docker

1. Build & Run (Docker Compose)
```
docker compose up --build
```

2. Open → http://localhost:8501
