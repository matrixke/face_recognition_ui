import streamlit as st
import face_recognition
from PIL import Image
import numpy as np

st.title("Face Recognition UI")
st.write("Upload an image to detect faces.")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Load the image
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Convert to numpy array
    image_array = np.array(image)

    # Find faces
    face_locations = face_recognition.face_locations(image_array)

    if face_locations:
        st.success(f"Found {len(face_locations)} face(s)!")

        # Draw rectangles on the image
        from PIL import ImageDraw
        draw = ImageDraw.Draw(image)
        for (top, right, bottom, left) in face_locations:
            draw.rectangle([left, top, right, bottom], outline="red", width=3)

        st.image(image, caption="Detected Faces", use_column_width=True)
    else:
        st.warning("No faces detected.")