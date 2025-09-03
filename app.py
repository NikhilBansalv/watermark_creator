import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("📸 Watermark Your Image")

# Step 1: Image input (upload or webcam)
option = st.radio("Choose image source:", ("Upload from Gallery", "Take a Picture"))

uploaded_file = None
if option == "Upload from Gallery":
    uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
elif option == "Take a Picture":
    uploaded_file = st.camera_input("Take a photo")

if uploaded_file is not None:
    # Step 2: Read image
    img = Image.open(uploaded_file)
    img_array = np.array(img)  # Convert to numpy array for OpenCV

    # Convert RGBA to RGB if needed
    if img_array.shape[-1] == 4:
        img_array = cv2.cvtColor(img_array, cv2.COLOR_RGBA2RGB)

    # Step 3: Add watermark
    watermarked = img_array.copy()
    h, w, _ = watermarked.shape
    text = "Watermark Demo"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 2
    color = (255, 255, 255)  # white
    thickness = 3
    pos = (w//10, h//2)  # position of text

    cv2.putText(watermarked, text, pos, font, font_scale, color, thickness, cv2.LINE_AA)

    # Step 4: Display images
    st.subheader("Original Image")
    st.image(img_array, channels="RGB")

    st.subheader("Watermarked Image")
    st.image(watermarked, channels="RGB")

    # Step 5: Download button
    result = Image.fromarray(watermarked)
    st.download_button(
        label="Download Watermarked Image",
        data=cv2.imencode('.png', watermarked)[1].tobytes(),
        file_name="watermarked.png",
        mime="image/png"
    )
