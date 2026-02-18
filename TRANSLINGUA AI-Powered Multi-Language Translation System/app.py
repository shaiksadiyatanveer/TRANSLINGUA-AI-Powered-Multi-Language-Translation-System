from dotenv import load_dotenv
import streamlit as st
import os
import google.generativeai as genai

# =========================
# Page Configuration
# =========================
st.set_page_config(
    page_title="TransLingua – AI Translation Platform",
    page_icon="🌍",
    layout="centered"
)

# =========================
# Modern Professional CSS
# =========================
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: #ffffff;
}

/* Main card */
.block-container {
    background: #111827;
    padding: 2.5rem;
    border-radius: 20px;
    border: 1px solid #1f2937;
    box-shadow: 0 10px 40px rgba(0,0,0,0.4);
}

/* Title */
h1 {
    text-align: center;
    font-weight: 800;
    background: linear-gradient(90deg, #3b82f6, #06b6d4, #8b5cf6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #94a3b8;
    margin-bottom: 25px;
}

/* Labels */
label {
    color: #38bdf8 !important;
    font-weight: 600;
}

/* Textarea */
textarea {
    background: #1e293b !important;
    color: white !important;
    border-radius: 12px !important;
    border: 1px solid #334155 !important;
}

/* Selectbox */
div[data-baseweb="select"] > div {
    background: #1e293b !important;
    color: white !important;
    border-radius: 12px !important;
    border: 1px solid #334155 !important;
}

/* Button */
button[kind="primary"] {
    background: linear-gradient(90deg, #3b82f6, #06b6d4);
    color: white !important;
    border-radius: 50px;
    height: 3.2em;
    font-size: 18px !important;
    font-weight: 700;
    border: none;
    transition: 0.3s;
}

button[kind="primary"]:hover {
    transform: scale(1.05);
    background: linear-gradient(90deg, #2563eb, #0891b2);
}

/* Stats box */
.stats-box {
    background: #0f172a;
    padding: 1rem;
    border-radius: 12px;
    margin-top: 20px;
    border: 1px solid #334155;
}

/* History box */
.history-box {
    background: #0f172a;
    padding: 1rem;
    border-radius: 12px;
    margin-top: 20px;
    border: 1px solid #334155;
    max-height: 250px;
    overflow-y: auto;
}

/* Footer */
.footer {
    text-align: center;
    margin-top: 30px;
    font-size: 14px;
    color: #64748b;
}

</style>
""", unsafe_allow_html=True)

# =========================
# Title
# =========================
st.markdown("""
<h1>🌍 TransLingua</h1>
<p class="subtitle">
AI-Powered Universal Language Translation Platform
</p>
""", unsafe_allow_html=True)

# =========================
# Load Environment Variables
# =========================
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

# =========================
# Initialize Gemini Model
# =========================
model = genai.GenerativeModel("models/gemini-flash-latest")

# =========================
# Session State for History
# =========================
if "translation_count" not in st.session_state:
    st.session_state.translation_count = 0

if "history" not in st.session_state:
    st.session_state.history = []

# =========================
# Translation Function
# =========================
def translate_text(text, source_language, target_language):
    if source_language == "Auto Detect":
        prompt = f"Detect the language and translate the following text to {target_language}: {text}"
    else:
        prompt = f"Translate the following text from {source_language} to {target_language}: {text}"

    response = model.generate_content(prompt)
    return response.text

# =========================
# Main App Logic
# =========================
def main():

    text = st.text_area("📝 Enter text to translate:")

    languages = [
        "Auto Detect",
        "English", "Spanish", "French", "German", "Italian", "Portuguese",
        "Chinese", "Japanese", "Korean", "Hindi", "Tamil", "Telugu",
        "Arabic", "Russian", "Urdu"
    ]

    source_language = st.selectbox("🌍 Select source language:", languages)
    target_language = st.selectbox("🌍 Select target language:", languages[1:])

    if st.button("🔁 Translate"):
        if text.strip():
            try:
                translated_text = translate_text(text, source_language, target_language)

                # Increase counter
                st.session_state.translation_count += 1

                # Save history
                st.session_state.history.append({
                    "source": source_language,
                    "target": target_language,
                    "original": text,
                    "translated": translated_text
                })

                st.subheader("🗣️ Translated Text:")
                st.write(translated_text)

            except Exception as e:
                st.error(f"⚠️ Error: {e}")
        else:
            st.warning("⚠️ Please enter text to translate.")

    # =========================
    # Stats Section
    # =========================
    st.markdown('<div class="stats-box">', unsafe_allow_html=True)
    st.markdown(f"### 📊 Total Translations: {st.session_state.translation_count}")
    st.markdown('</div>', unsafe_allow_html=True)

    # =========================
    # History Section
    # =========================
    st.markdown('<div class="history-box">', unsafe_allow_html=True)
    st.markdown("### 🕘 Translation History")

    if st.session_state.history:
        for item in reversed(st.session_state.history):
            st.markdown(f"""
            **{item['source']} → {item['target']}**

            🔹 Original: {item['original']}

            🔸 Translated: {item['translated']}

            ---
            """)
    else:
        st.write("No translations yet.")

    st.markdown('</div>', unsafe_allow_html=True)


# =========================
# Run App
# =========================
main()
