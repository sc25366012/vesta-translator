```python
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

# =====================
# PAGE CONFIG
# =====================

st.set_page_config(
    page_title="Vesta",
    page_icon="🎤",
    layout="centered"
)

# =====================
# STYLE
# =====================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        180deg,
        #081120 0%,
        #111827 100%
    );
    color: white;
}

.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: bold;
    color: white;
    margin-top: 10px;
}

.sub-title {
    text-align: center;
    color: #9ca3af;
    margin-bottom: 30px;
}

.result-box {
    background: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 20px;
    margin-top: 20px;
}

.stButton>button {
    width: 100%;
    height: 55px;
    border-radius: 15px;
    border: none;
    font-size: 20px;
    background: linear-gradient(
        90deg,
        #2563eb,
        #7c3aed
    );
    color: white;
}

.stSelectbox label {
    color: white !important;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# =====================
# HEADER
# =====================

st.markdown("""
<div class='main-title'>
🎤 Vesta
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='sub-title'>
💬 Conversation History
</div>
""", unsafe_allow_html=True)

st.info("💬 Type text for translation")

if "orders" not in st.session_state:
    st.session_state.orders = []

if "history" not in st.session_state:
    st.session_state.history = []

# =====================
# LANGUAGE OPTIONS
# =====================

lang_options = {
    "🇺🇸 English": "en",
    "🇹🇭 Thai": "th",
    "🇰🇷 Korean": "ko",
    "🇨🇳 Chinese": "zh-cn",
    "🇲🇲 Myanmar": "my",
    "🇯🇵 Japanese": "ja"
}

# =====================
# LANGUAGE SELECT UI
# =====================

selected_lang = st.selectbox(
    "🌍 Translate To",
    list(lang_options.keys())
)

target_code = lang_options[selected_lang]

# =====================
# TEXT INPUT
# =====================

text_input = st.text_input(
    "💬 Enter text"
)

if text_input:

    st.markdown(f"""
    <div class='result-box'>

    <h2>📝 Original</h2>

    <p style="
        font-size:28px;
        font-weight:bold;
    ">
    {text_input}
    </p>

    </div>
    """, unsafe_allow_html=True)

    translated = GoogleTranslator(
        source="auto",
        target=target_code
    ).translate(text_input)

    st.markdown(f"""
    <div class='result-box'>

    <h2>🌍 Translation</h2>

    <p style="
        font-size:24px;
    ">
    {translated}
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.session_state.history.insert(0, {
        "original": text_input,
        "translated": translated
    })

    # =====================
    # TEXT TO SPEECH
    # =====================

    try:

        tts = gTTS(
            text=translated,
            lang=target_code
        )

        tts.save("translated.mp3")

        with open("translated.mp3", "rb") as audio_file:

            st.audio(
                audio_file.read(),
                format="audio/mp3"
            )

        os.remove("translated.mp3")

    except Exception as e:

        st.warning(
            f"TTS not supported for this language: {e}"
        )

# =====================
# QUICK PHRASES
# =====================

st.subheader("⚡ Quick Phrases")

quick_phrases = {

    "🍺 Water Refill":
        "お水を追加してください",

    "🔥 Urgent Order":
        "この注文は急ぎです",

    "🥜 Peanut Allergy":
        "ピーナッツアレルギーがあります",

    "🦐 Shrimp Allergy":
        "エビアレルギーがあります",

    "🥛 Milk Allergy":
        "乳製品アレルギーがあります",

    "🥚 Egg Allergy":
        "卵アレルギーがあります"
}

cols = st.columns(2)

index = 0

for english, japanese in quick_phrases.items():

    with cols[index % 2]:

        if st.button(english):

            st.markdown(f"""
            <div class='result-box'>

            <b>🇯🇵 Japanese Phrase</b>
            <br><br>

            {japanese}

            </div>
            """, unsafe_allow_html=True)

    index += 1

# =====================
# HISTORY
# =====================

if st.session_state.history:

    st.subheader("💬 Recent Translations")

    for item in st.session_state.history[:5]:

        st.markdown(f"""
        <div class='result-box'>

        <b>📝 Original</b><br>
        {item['original']}

        <br><br>

        <b>🌍 Translation</b><br>
        {item['translated']}

        </div>
        """, unsafe_allow_html=True)

# =====================
# FOOTER
# =====================

st.divider()
st.caption("Vesta Demo")
```
