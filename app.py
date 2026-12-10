
import streamlit as st
import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.utils import img_to_array

# Page configuration
st.set_page_config(
    page_title="EcoSort AI",
    page_icon="♻️",
    layout="centered"
)

# App heading
st.title("♻️ EcoSort AI")
st.subheader("AI-Based Waste Classification and Smart Recycling Assistant")

st.write(
    "Upload a waste image or capture an image using your camera "
    "to identify its waste category."
)

# Load trained AI model
@st.cache_resource
def load_ai_model():
    return load_model("fine_tuned_best_model.keras")

model = load_ai_model()

# Waste categories
class_names = [
    "Cardboard",
    "Glass",
    "Metal",
    "Organic Waste",
    "Paper",
    "Plastic"
]

# Confidence threshold
CONFIDENCE_THRESHOLD = 70

# Upload and Capture Image
st.subheader("📷 Upload and Capture Waste Image")

uploaded_file = st.file_uploader(
    "Choose or capture an image from your device",
    type=["jpg", "jpeg", "png"]
)

# Display and classify image
if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Selected Waste Image",
        use_container_width=True
    )

    if st.button("🔍 Analyze Waste", use_container_width=True):

        with st.spinner("AI is analyzing your image..."):

            # Preprocess image
            resized_image = image.resize((224, 224))

            image_array = img_to_array(resized_image)

            image_array = np.expand_dims(
                image_array,
                axis=0
            )

            image_array = (image_array / 127.5) - 1.0

            # Model prediction
            predictions = model.predict(
                image_array,
                verbose=0
            )

            predicted_index = np.argmax(predictions[0])

            predicted_class = class_names[predicted_index]

            confidence = float(
                predictions[0][predicted_index] * 100
            )

        # Check confidence threshold
        if confidence < CONFIDENCE_THRESHOLD:

            st.warning("⚠️ Unsupported Image!")

            st.write(
                "This image does not clearly belong to "
                "any of our six supported waste categories."
            )

            st.info(
                "Please upload an image of Cardboard, Glass, "
                "Metal, Organic Waste, Paper, or Plastic."
            )

            st.metric(
                label="Confidence Score",
                value=f"{confidence:.2f}%"
            )

            st.stop()

        # Display successful classification
        st.success("Waste Classification Completed!")

        st.subheader("Classification Result")

        st.markdown(
            f"### Predicted Category: {predicted_class}"
        )

        st.metric(
            label="Confidence Score",
            value=f"{confidence:.2f}%"
        )

        # Disposal and recycling information
        disposal_tips = {
            "Cardboard": "Keep cardboard clean and dry. Flatten it before placing it in the recycling bin.",
            "Glass": "Rinse glass containers and place them in the designated glass recycling bin.",
            "Metal": "Clean metal cans and containers before recycling them.",
            "Organic Waste": "Place fruit peels and food scraps in an organic waste or compost bin.",
            "Paper": "Keep paper clean and dry before placing it in the recycling bin.",
            "Plastic": "Clean plastic containers and place recyclable plastics in the designated recycling bin."
        }

        recycling_tips = {
            "Cardboard": "Cardboard can be recycled into new boxes and paper products.",
            "Glass": "Glass can be melted and reused to make new glass products.",
            "Metal": "Metal can be recycled into new cans and other metal products.",
            "Organic Waste": "Organic waste can be converted into useful compost.",
            "Paper": "Recycled paper can be used to produce new paper products.",
            "Plastic": "Recyclable plastic can be processed into new plastic products."
        }

        st.subheader("Disposal Instructions")
        st.write(disposal_tips[predicted_class])

        st.subheader("Recycling Tips")
        st.write(recycling_tips[predicted_class])

else:
    st.info(
        "Please upload or capture an image "
        "to start waste classification."
    )
