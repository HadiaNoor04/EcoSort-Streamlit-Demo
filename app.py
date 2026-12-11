
import streamlit as st
import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.utils import img_to_array

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="EcoSort AI",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #f7faf8;
    color: #24352c;
}

.block-container {
    max-width: 1100px;
    padding: 1.5rem 2rem 3rem 2rem;
}

/* Header */

.header {
    background: linear-gradient(120deg, #064e3b, #047857, #10b981);
    padding: 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(4,120,87,0.13);
}

.header h1 {
    color: white;
    font-size: 39px;
    font-weight: 800;
    margin-bottom: 8px;
}

.header p {
    color: #d1fae5;
    font-size: 16px;
    margin-bottom: 0;
}

.header-tag {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.25);
    padding: 7px 15px;
    border-radius: 30px;
    font-size: 12px;
    margin-bottom: 14px;
}

/* Section headings */

.section-title {
    color: #064e3b;
    font-size: 23px;
    font-weight: 800;
    margin-top: 25px;
    margin-bottom: 7px;
}

.section-subtitle {
    color: #718078;
    font-size: 14px;
    margin-bottom: 20px;
}

/* Upload container */

.upload-card {
    background: white;
    padding: 23px;
    border: 1px solid #dcece3;
    border-radius: 18px;
    box-shadow: 0 4px 18px rgba(0,0,0,0.035);
    margin-bottom: 18px;
}

[data-testid="stFileUploader"] {
    background: #f0fdf4;
    border: 2px dashed #6ee7b7;
    border-radius: 15px;
    padding: 16px;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(100deg, #047857, #10b981);
    color: white;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
    font-size: 16px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #065f46;
    color: white;
    border: none;
}

/* Result cards */

.result-card {
    background: linear-gradient(120deg, #ecfdf5, #d1fae5);
    border: 1px solid #a7f3d0;
    border-radius: 18px;
    padding: 24px;
    margin: 15px 0;
}

.result-card h2 {
    color: #065f46;
    font-size: 30px;
    margin: 5px 0;
}

.result-card p {
    color: #47725e;
    font-size: 14px;
    margin: 0;
}

/* Information cards */

.info-card {
    background: white;
    border: 1px solid #e1eee6;
    border-left: 5px solid #10b981;
    padding: 20px;
    border-radius: 13px;
    color: #405449;
    line-height: 1.7;
    box-shadow: 0 3px 12px rgba(0,0,0,0.025);
}

/* Metrics */

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #dcece3;
    border-radius: 15px;
    padding: 18px;
}

/* Images */

[data-testid="stImage"] {
    border-radius: 15px;
    overflow: hidden;
}

/* Footer */

.footer {
    text-align: center;
    color: #718078;
    border-top: 1px solid #dcece3;
    padding-top: 22px;
    margin-top: 45px;
    font-size: 13px;
}

/* Mobile */

@media (max-width: 640px) {
    .block-container {
        padding: 1rem 1rem 2rem 1rem;
    }

    .header {
        padding: 25px 20px;
    }

    .header h1 {
        font-size: 29px;
    }

    .section-title {
        font-size: 20px;
    }
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="header">
    <div class="header-tag">♻️ SMART RECYCLING PLATFORM</div>
    <h1>EcoSort AI</h1>
    <p>AI-Based Waste Classification and Smart Recycling Assistant</p>
    <p style="margin-top:14px;">
        Turn waste into opportunity. Identify, sort and recycle smarter.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- MODEL LOADING ----------------

@st.cache_resource
def load_ai_model():
    return load_model("fine_tuned_best_model.keras")


model = load_ai_model()


# ---------------- WASTE CATEGORIES ----------------

class_names = [
    "Cardboard",
    "Glass",
    "Metal",
    "Organic Waste",
    "Paper",
    "Plastic"
]

CONFIDENCE_THRESHOLD = 40


# ---------------- CATEGORY INFORMATION ----------------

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


# ---------------- UPLOAD SECTION ----------------

st.markdown(
    '<div class="section-title">📷 Classify Your Waste</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Upload a clear image to identify its waste category.</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.markdown("#### Choose Your Waste Image")

    uploaded_file = st.file_uploader(
        "Upload JPG, JPEG or PNG image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Your Selected Image",
            use_container_width=True
        )

        analyze_button = st.button(
            "🔍  Analyze Waste Image",
            use_container_width=True
        )

    else:
        st.info(
            "Upload an image of cardboard, glass, metal, "
            "organic waste, paper or plastic."
        )
        analyze_button = False


# ---------------- CLASSIFICATION ----------------

if uploaded_file is not None and analyze_button:

    with st.spinner("Analyzing your image with EcoSort AI..."):

        resized_image = image.resize((224, 224))

        image_array = img_to_array(resized_image)

        image_array = np.expand_dims(
            image_array,
            axis=0
        )

        image_array = (image_array / 127.5) - 1.0

        predictions = model.predict(
            image_array,
            verbose=0
        )

        predicted_index = np.argmax(predictions[0])

        predicted_class = class_names[predicted_index]

        confidence = float(
            predictions[0][predicted_index] * 100
        )

    # Low confidence result

    if confidence < CONFIDENCE_THRESHOLD:

        st.warning("⚠️ Low Confidence")

        st.markdown("""
        <div class="info-card">
            The AI could not confidently identify this image
            as one of the six supported waste categories.
            <br><br>
            Please upload a clear image of Cardboard, Glass,
            Metal, Organic Waste, Paper or Plastic.
        </div>
        """, unsafe_allow_html=True)

        st.metric(
            "Confidence Score",
            f"{confidence:.2f}%"
        )

    # Successful classification

    else:

        st.success("Waste Classification Completed!")

        st.markdown(
            '<div class="section-title">📊 Classification Result</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="result-card">
                <p>IDENTIFIED WASTE CATEGORY</p>
                <h2>♻️ {predicted_class}</h2>
                <p>EcoSort AI successfully identified your waste image.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("#### Model Confidence")

        st.metric(
            label="Prediction Confidence",
            value=f"{confidence:.2f}%"
        )

        st.progress(
            min(confidence / 100, 1.0)
        )

        # Disposal instructions

        st.markdown(
            '<div class="section-title">🗑️ Disposal Instructions</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="info-card">
                {disposal_tips[predicted_class]}
            </div>
            """,
            unsafe_allow_html=True
        )

        # Recycling tips

        st.markdown(
            '<div class="section-title">🌱 Recycling Tips</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="info-card">
                {recycling_tips[predicted_class]}
            </div>
            """,
            unsafe_allow_html=True
        )


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    <h4 style="color:#047857;">♻️ EcoSort AI</h4>
    Smart Waste Classification for a Cleaner and Greener Future.
    <br><br>
    AI-Powered Recycling Assistant
</div>
""", unsafe_allow_html=True)
