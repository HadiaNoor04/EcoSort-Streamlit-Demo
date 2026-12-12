
import streamlit as st

st.set_page_config(
    page_title="EcoSort AI | History",
    page_icon="📜",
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
    max-width: 1150px;
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #064e3b, #087653);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.hero {
    background: linear-gradient(120deg, #064e3b, #07845c, #10b981);
    padding: 40px 30px;
    border-radius: 22px;
    text-align: center;
    color: white;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 40px;
    font-weight: 800;
}

.hero p {
    color: #e0f8eb;
    font-size: 17px;
}

.section-title {
    color: #075b42;
    font-size: 27px;
    font-weight: 800;
    margin-top: 30px;
    margin-bottom: 18px;
}

.history-card {
    background: white;
    border: 1px solid #d5eadd;
    border-left: 6px solid #10a36b;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 15px;
    box-shadow: 0 4px 13px rgba(0,0,0,0.035);
}

.history-card h3 {
    color: #08734f;
    font-size: 21px;
}

.history-card p {
    color: #52675b;
    font-size: 15px;
    line-height: 1.7;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #d5eadd;
    border-radius: 15px;
    padding: 18px;
}

.stButton > button {
    background: #07845c;
    color: white;
    border: none;
    border-radius: 12px;
    min-height: 45px;
    font-size: 16px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #065f46;
    color: white;
}

.footer {
    text-align: center;
    color: #718078;
    border-top: 1px solid #d5eadd;
    padding-top: 20px;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">
    <h1>📜 Classification History</h1>
    <p>Keep track of your previously classified waste images.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- HISTORY DATA ----------------

if "classification_history" not in st.session_state:
    st.session_state.classification_history = []

history = st.session_state.classification_history


# ---------------- SUMMARY ----------------

st.markdown(
    '<div class="section-title">📊 History Overview</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Classifications",
        len(history)
    )

with col2:
    if history:
        categories_count = len(set(
            item["category"] for item in history
        ))
    else:
        categories_count = 0

    st.metric(
        "Different Categories",
        categories_count
    )


# ---------------- HISTORY RECORDS ----------------

st.markdown(
    '<div class="section-title">🗂️ Previous Classifications</div>',
    unsafe_allow_html=True
)

if history:

    for index, item in enumerate(reversed(history), start=1):

        st.markdown(f"""
        <div class="history-card">
            <h3>♻️ {item['category']}</h3>
            <p>
                <b>Image:</b> {item['filename']}<br>
                <b>Confidence:</b> {item['confidence']:.2f}%<br>
                <b>Date & Time:</b> {item['timestamp']}<br>
                <b>Status:</b> {item['status']}
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    if st.button("🗑️ Clear History", use_container_width=True):
        st.session_state.classification_history = []
        st.rerun()

else:

    st.info(
        "📭 No classification history available yet. "
        "Go to Waste Classification and analyze an image "
        "to see your records here."
    )


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    <h3 style="color:#07845c;">♻️ EcoSort AI</h3>
    Your Smart Waste Classification Assistant
    <br><br>
    Keeping track of a greener future 🌱
</div>
""", unsafe_allow_html=True)
