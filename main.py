import streamlit as st
import numpy as np
import json
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import cv2
import os
from PIL import Image

# Load class indices
with open("class_indices.json", "r") as f:
    class_indices = json.load(f)

# Load model
MODEL_PATH = os.path.join("trained_model", "plant_disease_prediction_model.h5")
model = load_model(MODEL_PATH)

# Function: check if image contains enough green to look like a leaf
def is_leaf_image(img_array):
    img_bgr = cv2.cvtColor(np.array(img_array), cv2.COLOR_RGB2BGR)
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    lower = (25, 40, 40)
    upper = (95, 255, 255)
    mask = cv2.inRange(hsv, lower, upper)
    green_ratio = cv2.countNonZero(mask) / (img_bgr.shape[0] * img_bgr.shape[1])
    return green_ratio > 0.05

# Function: preprocess image
def preprocess(img):
    img = img.resize((224, 224))  # change if model needs different size
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0
    return img_array

# Streamlit UI
st.title("🌱 Plant Disease Prediction")
st.write("Upload a leaf image. If it’s not a leaf, I’ll warn you!")

uploaded_file = st.file_uploader("Upload a leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    img = Image.open(uploaded_file)

    # Layout: Image on left, button on right
    col1, col2 = st.columns([2, 1])

    with col1:
        st.image(img, caption="Uploaded Image", width=250)  # smaller image

    with col2:
        classify = st.button("🔍 Classify")

    if classify:
        # Check if it's a leaf
        if not is_leaf_image(img):
            st.error("❌ This image does not look like a plant leaf. Please upload a valid leaf image.")
        else:
            st.write("Analyzing image...")

            # Preprocess & predict
            img_array = preprocess(img)
            preds = model.predict(img_array)[0]
            max_prob = np.max(preds)
            pred_class = np.argmax(preds)

            if max_prob < 0.85:
                st.warning("⚠️ The model is not confident this is a leaf disease (low confidence). Try another image.")
            else:
                disease = class_indices[str(pred_class)]
                st.success(f"✅ Prediction: {disease} (confidence: {max_prob:.2f})")
