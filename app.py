
import streamlit as st
import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.utils import img_to_array
from datetime import datetime

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="EcoSort AI",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------

if "classification_history" not in st.session_state:
    st.session_state.classification_history = []

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None


# ---------------- MODEL LOADING ----------------

@st.cache_resource
def load_ai_model():
    return load_model("fine_tuned_best_model.keras")


# ---------------- MAIN CLASSIFICATION PAGE ----------------

def app_page():

    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    * {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background: linear-gradient(120deg, #effcf4, #e0f9eb);
        color: #17251e;
    }

    .block-container {
        max-width: 1250px;
        padding: 2rem 2rem 3rem 2rem;
    }

    #MainMenu, footer, header {
        visibility: hidden;
    }

    /* Main Heading */

    .main-heading {
        text-align: center;
        margin: 5px 0 30px 0;
    }

    .main-heading h1 {
        color: #17251e;
        font-size: 34px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .main-heading p {
        color: #69766e;
        font-size: 15px;
    }

    /* White Cards */

    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E5EDE7 !important;
        border-radius: 18px;
        padding: 20px;
        box-shadow: 0 5px 18px rgba(0,0,0,0.05);
    }

    [data-testid="stVerticalBlockBorderWrapper"] > div {
        background-color: #FFFFFF !important;
    }

    .card-heading {
        color: #202a24;
        font-size: 19px;
        font-weight: 700;
        margin-bottom: 20px;
    }

    /* Dark Green Sidebar */

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #064e3b, #087653) !important;
        border-right: 1px solid #064e3b;
    }

    [data-testid="stSidebar"] > div {
        background: transparent !important;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    [data-testid="stSidebarNav"] a:hover {
        background-color: #065f46 !important;
        color: white !important;
    }

    [data-testid="stSidebarNav"] a[aria-current="page"] {
        background-color: #10a36b !important;
        color: white !important;
    }

    /* Upload */

    [data-testid="stFileUploader"] {
        background: #ffffff;
        border: 2px dashed #d5e0d8;
        border-radius: 14px;
        padding: 15px;
        margin-top: 15px;
    }

    [data-testid="stFileUploader"] section {
        background: white;
    }

    [data-testid="stFileUploader"] button {
        background: #43a45b;
        color: white;
        border: none;
        border-radius: 8px;
    }

    /* Analyze Button */

    .stButton > button {
        background: #43a45b;
        color: white;
        border: none;
        border-radius: 10px;
        min-height: 45px;
        font-size: 15px;
        font-weight: 700;
    }

    .stButton > button:hover {
        background: #318847;
        color: white;
        border: none;
    }

    /* Empty Result */

    .empty-result {
        text-align: center;
        padding: 35px 10px 20px 10px;
    }

    .empty-icon {
        font-size: 48px;
        color: #c8d0ca;
        margin-bottom: 10px;
    }

    .empty-result h4 {
        color: #858e88;
        font-size: 15px;
        font-weight: 500;
    }

    /* Steps */

    .step-row {
        display: flex;
        align-items: center;
        gap: 12px;
        margin: 14px 0;
        color: #68756d;
        font-size: 13px;
    }

    .step-number {
        background: #e7f8ec;
        color: #319b5b;
        min-width: 22px;
        height: 22px;
        border-radius: 50%;
        display: flex;
        justify-content: center;
        align-items: center;
        font-weight: 700;
    }

    /* Result Card */

    .result-card {
        background: linear-gradient(120deg, #e9f9ee, #d8f4e1);
        border: 1px solid #bce7c9;
        border-radius: 14px;
        padding: 20px;
        margin: 15px 0;
    }

    .result-label {
        color: #64816d;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1px;
    }

    .result-card h2 {
        color: #18753b;
        font-size: 26px;
        margin: 8px 0;
    }

    /* Information Cards */

    .info-card {
        background: #f7fcf8;
        border: 1px solid #e1eee4;
        border-left: 4px solid #43a45b;
        border-radius: 10px;
        padding: 14px;
        color: #46584b;
        line-height: 1.6;
        margin: 10px 0;
    }

    [data-testid="stMetric"] {
        background: #f7fcf8;
        border: 1px solid #e2eee5;
        border-radius: 10px;
        padding: 12px;
    }

    .stProgress > div > div > div > div {
        background-color: #43a45b;
    }

    @media (max-width: 700px) {
        .block-container {
            padding: 1rem;
        }

        .main-heading h1 {
            font-size: 27px;
        }
    }

    </style>
    """, unsafe_allow_html=True)

    # ---------------- MAIN HEADING ----------------

    st.markdown("""
    <div class="main-heading">
        <h1>Classify Your Waste</h1>
        <p>Upload or capture an image to get AI-powered disposal recommendations</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- MODEL ----------------

    model = load_ai_model()

    class_names = [
        "Cardboard",
        "Glass",
        "Metal",
        "Organic Waste",
        "Paper",
        "Plastic"
    ]

    CONFIDENCE_THRESHOLD = 40

    # ---------------- DISPOSAL TIPS ----------------

    disposal_tips = {
        "Cardboard": "Keep cardboard clean and dry. Flatten it before placing it in the recycling bin.",
        "Glass": "Rinse glass containers and place them in the designated glass recycling bin.",
        "Metal": "Clean metal cans and containers before recycling them.",
        "Organic Waste": "Place fruit peels and food scraps in an organic waste or compost bin.",
        "Paper": "Keep paper clean and dry before placing it in the recycling bin.",
        "Plastic": "Clean plastic containers and place recyclable plastics in the designated recycling bin."
    }

    # ---------------- RECYCLING TIPS ----------------

    recycling_tips = {
        "Cardboard": "Cardboard can be recycled into new boxes and paper products.",
        "Glass": "Glass can be melted and reused to make new glass products.",
        "Metal": "Metal can be recycled into new cans and other metal products.",
        "Organic Waste": "Organic waste can be converted into useful compost.",
        "Paper": "Recycled paper can be used to produce new paper products.",
        "Plastic": "Recyclable plastic can be processed into new plastic products."
    }

    # ---------------- TWO COLUMNS ----------------

    left_column, right_column = st.columns(
        [1, 1],
        gap="large"
    )

    # ---------------- LEFT CARD ----------------

    with left_column:

        with st.container(border=True):

            st.markdown(
                '<div class="card-heading">Capture or Upload</div>',
                unsafe_allow_html=True
            )

            uploaded_file = st.file_uploader(
                "Click or drag to upload an image",
                type=["jpg", "jpeg", "png"],
                key="waste_upload"
            )

            selected_image = None

            if uploaded_file is not None:

                selected_image = Image.open(
                    uploaded_file
                ).convert("RGB")

                st.image(
                    selected_image,
                    caption="Selected Image",
                    use_container_width=True
                )

            else:

                st.markdown("""
                <div style="
                    text-align:center;
                    padding:12px;
                    color:#929b95;
                    font-size:13px;">
                    Supports JPG, PNG, JPEG
                </div>
                """, unsafe_allow_html=True)

            if selected_image is not None:

                analyze_button = st.button(
                    "🔍 Analyze Waste Image",
                    use_container_width=True
                )

            else:
                analyze_button = False

    # ---------------- CLASSIFICATION ----------------

    if selected_image is not None and analyze_button:

        with st.spinner("Analyzing your image..."):

            resized_image = selected_image.resize((224, 224))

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

        result_status = (
            "Low Confidence"
            if confidence < CONFIDENCE_THRESHOLD
            else "Successful"
        )

        st.session_state.latest_result = {
            "category": predicted_class,
            "confidence": confidence,
            "filename": uploaded_file.name,
            "status": result_status
        }

        # Save history

        st.session_state.classification_history.append({
            "filename": uploaded_file.name,
            "category": predicted_class,
            "confidence": confidence,
            "timestamp": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
            "status": result_status
        })

    # ---------------- RIGHT CARD ----------------

    with right_column:

        with st.container(border=True):

            st.markdown(
                '<div class="card-heading">Analysis Results</div>',
                unsafe_allow_html=True
            )

            result = st.session_state.latest_result

            if result is None:

                st.markdown("""
                <div class="empty-result">
                    <div class="empty-icon">♻️</div>
                    <h4>Upload or capture an image to get started</h4>
                </div>

                <div class="step-row">
                    <div class="step-number">1</div>
                    Take a photo or upload an image
                </div>

                <div class="step-row">
                    <div class="step-number">2</div>
                    AI analyzes all items in frame
                </div>

                <div class="step-row">
                    <div class="step-number">3</div>
                    Get personalized disposal tips
                </div>

                <div class="step-row">
                    <div class="step-number">4</div>
                    See your environmental impact
                </div>
                """, unsafe_allow_html=True)

            else:

                predicted_class = result["category"]
                confidence = result["confidence"]

                if confidence < CONFIDENCE_THRESHOLD:

                    st.warning("⚠️ Low Confidence")

                    st.markdown("""
                    <div class="info-card">
                        The AI could not confidently identify this image.
                        Please upload a clear image of one of the six
                        supported waste categories.
                    </div>
                    """, unsafe_allow_html=True)

                    st.metric(
                        "Confidence Score",
                        f"{confidence:.2f}%"
                    )

                else:

                    st.success("Waste Classification Completed!")

                    st.markdown(f"""
                    <div class="result-card">
                        <div class="result-label">
                            IDENTIFIED WASTE CATEGORY
                        </div>
                        <h2>♻️ {predicted_class}</h2>
                        <p>EcoSort AI successfully identified your waste image.</p>
                    </div>
                    """, unsafe_allow_html=True)

                    st.markdown("**Model Confidence**")

                    st.metric(
                        "Prediction Confidence",
                        f"{confidence:.2f}%"
                    )

                    st.progress(
                        min(confidence / 100, 1.0)
                    )

                    st.markdown("**🗑️ Disposal Instructions**")

                    st.markdown(f"""
                    <div class="info-card">
                        {disposal_tips[predicted_class]}
                    </div>
                    """, unsafe_allow_html=True)

                    st.markdown("**🌱 Recycling Tips**")

                    st.markdown(f"""
                    <div class="info-card">
                        {recycling_tips[predicted_class]}
                    </div>
                    """, unsafe_allow_html=True)


# ---------------- NAVIGATION ----------------

classify_page = st.Page(
    app_page,
    title="app",
    icon="♻️",
    url_path="app",
    default=True
)

# Keep the registered page available for Home.py navigation

# ---------------- PAGE NAVIGATION ----------------

classify_page = st.Page(
    app_page,
    title="app",
    icon="♻️",
    url_path="app",
    default=True
)

# Make the registered page available to other pages
st.session_state["classify_page"] = classify_page

pages = [
    classify_page,
    st.Page(
        "pages/_Home.py",
        title="Home",
        icon="🏠"
    ),
    st.Page(
        "pages/_History.py",
        title="History",
        icon="📊"
    )
]

navigation = st.navigation(pages)
navigation.run()
