
import streamlit as st

st.set_page_config(
    page_title="EcoSort AI | Home",
    page_icon="♻️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #f2f8f4;
    color: #263b30;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar Styling */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #064e3b, #087653);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    font-size: 16px;
}

[data-testid="stSidebarNav"] {
    padding-top: 20px;
}

[data-testid="stSidebarNav"] a {
    border-radius: 10px;
    margin-bottom: 7px;
}

[data-testid="stSidebarNav"] a:hover {
    background-color: #15966b;
}

/* Hero Section */

.hero {
    background: linear-gradient(120deg, #064e3b, #07845c, #10b981);
    padding: 60px 35px;
    border-radius: 24px;
    text-align: center;
    color: white;
    margin-bottom: 35px;
    box-shadow: 0 10px 25px rgba(4, 120, 87, 0.15);
}

.hero h1 {
    color: white;
    font-size: 50px;
    font-weight: 800;
    margin-bottom: 15px;
}

.hero p {
    color: #e0f8eb;
    font-size: 19px;
    line-height: 1.7;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.16);
    border: 1px solid rgba(255,255,255,0.3);
    padding: 9px 18px;
    border-radius: 30px;
    font-size: 14px;
    margin-bottom: 18px;
}

/* Section Headings */

.section-title {
    color: #075b42;
    font-size: 29px;
    font-weight: 800;
    margin-top: 38px;
    margin-bottom: 12px;
}

.section-description {
    color: #65766b;
    font-size: 17px;
    line-height: 1.8;
    margin-bottom: 20px;
}

/* Feature Cards */

.feature-card {
    background: linear-gradient(145deg, #ffffff, #e9f8ef);
    padding: 27px 20px;
    border-radius: 18px;
    border: 1px solid #c9e8d5;
    border-bottom: 5px solid #10a36b;
    text-align: center;
    min-height: 185px;
    box-shadow: 0 5px 16px rgba(0,0,0,0.04);
}

.feature-card h3 {
    color: #08734f;
    font-size: 21px;
    font-weight: 800;
}

.feature-card p {
    color: #52675b;
    font-size: 16px;
    line-height: 1.6;
}

/* Category Cards */

.category-card {
    background: white;
    padding: 22px 12px;
    border-radius: 17px;
    border: 1px solid #d5eadd;
    border-bottom: 4px solid #10a36b;
    text-align: center;
    margin-bottom: 18px;
    min-height: 145px;
    box-shadow: 0 4px 13px rgba(0,0,0,0.035);
}

.category-card h3 {
    color: #08734f;
    font-size: 19px;
    font-weight: 800;
}

.category-card p {
    color: #64756b;
    font-size: 15px;
}

/* Information Panel */

.info-panel {
    background: linear-gradient(110deg, #dff5e8, #effaf3);
    border: 1px solid #b8e2c9;
    border-left: 6px solid #07845c;
    border-radius: 17px;
    padding: 25px;
    color: #315b43;
    font-size: 17px;
    line-height: 1.8;
    margin-top: 15px;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(100deg, #047857, #10a36b);
    color: white;
    border: none;
    border-radius: 13px;
    min-height: 53px;
    font-size: 18px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #065f46;
    color: white;
    border: none;
}

/* Footer */

.footer {
    text-align: center;
    color: #60766a;
    border-top: 1px solid #d5eadd;
    padding-top: 25px;
    margin-top: 50px;
    font-size: 15px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">
    <div class="hero-tag">♻️ SMART RECYCLING PLATFORM</div>
    <h1>Welcome to EcoSort AI</h1>
    <p>AI-Based Waste Classification and Smart Recycling Assistant</p>
    <p>Turn waste into opportunity. Identify, sort and recycle smarter.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- ABOUT SECTION ----------------

st.markdown(
    '<div class="section-title">🌱 About EcoSort AI</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-panel">
    EcoSort AI is an Artificial Intelligence-powered application
    designed to identify different types of waste through images.
    <br><br>
    Using a deep learning model, the system predicts the waste category
    and provides useful disposal instructions and recycling tips.
    Our goal is to encourage responsible waste management and promote
    a cleaner and greener environment.
</div>
""", unsafe_allow_html=True)


# ---------------- FEATURES SECTION ----------------

st.markdown(
    '<div class="section-title">✨ Our Features</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Explore the smart features of EcoSort AI.</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size:42px;">📸</div>
        <h3>Smart Detection</h3>
        <p>Identify different waste categories by uploading an image.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size:42px;">🗑️</div>
        <h3>Disposal Guidance</h3>
        <p>Get useful instructions for proper waste disposal.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size:42px;">🌍</div>
        <h3>Recycling Tips</h3>
        <p>Learn how waste can be recycled and reused.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- CATEGORIES SECTION ----------------

st.markdown(
    '<div class="section-title">🗂️ Supported Waste Categories</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Our AI model recognizes six types of waste.</div>',
    unsafe_allow_html=True
)

categories = [
    ("📦", "Cardboard", "Boxes and packaging"),
    ("🍾", "Glass", "Bottles and glass jars"),
    ("🥫", "Metal", "Cans and metal objects"),
    ("🍃", "Organic Waste", "Food and natural waste"),
    ("📄", "Paper", "Newspapers and paper"),
    ("🧴", "Plastic", "Plastic bottles and containers")
]

cols = st.columns(3)

for i, (emoji, name, description) in enumerate(categories):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="category-card">
            <div style="font-size:38px;">{emoji}</div>
            <h3>{name}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- CALL TO ACTION ----------------

st.markdown(
    '<div class="section-title">🌿 Ready to Make a Difference?</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-panel">
    Start classifying waste with EcoSort AI and take a small step
    towards a cleaner, healthier and more sustainable environment.
</div>
""", unsafe_allow_html=True)

st.write("")



if st.button(
    "♻️ Start Classifying Waste",
    type="primary",
    use_container_width=True
):
    st.switch_page(st.session_state["classify_page"])




# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    <h3 style="color:#07845c;">♻️ EcoSort AI</h3>
    Smart Waste Classification for a Cleaner and Greener Future.
    <br><br>
    AI-Powered Recycling Assistant
</div>
""", unsafe_allow_html=True)
