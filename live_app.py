import streamlit as st
import speech_recognition as sr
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

st.info("🎙 Speak naturally for real-time translation")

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

input_lang_options = {
    "🇯🇵 Japanese": "ja-JP",
    "🇺🇸 English": "en-US",
    "🇹🇭 Thai": "th-TH",
    "🇰🇷 Korean": "ko-KR",
    "🇨🇳 Chinese": "zh-CN",
    "🇲🇲 Myanmar": "my"
}

# =====================
# LANGUAGE SELECT UI
# =====================

col1, col2 = st.columns(2)

with col1:

    selected_input_lang = st.selectbox(
        "🎤 Input Language",
        list(input_lang_options.keys())
    )

with col2:

    selected_lang = st.selectbox(
        "🌍 Translate To",
        list(lang_options.keys())
    )

input_lang_code = input_lang_options[selected_input_lang]
target_code = lang_options[selected_lang]

# =====================
# RECORD BUTTON
# =====================

if st.button("🎙 Start Recording"):

    recognizer = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            st.info("🎤 Speak now...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=8
            )

        st.success("✅ Recording complete!")

        # =====================
        # SPEECH TO TEXT
        # =====================

        text_input = recognizer.recognize_google(
            audio,
            language=input_lang_code
        )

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


        # =====================
        # TRANSLATE
        # =====================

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
    # ERRORS
    # =====================

    except sr.WaitTimeoutError:

        st.error("⌛ No speech detected")

    except sr.UnknownValueError:

        st.error("❌ Could not recognize speech")

    except Exception as e:

        st.error(f"❌ Error: {e}")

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
st.subheader("🌶 Spice Level")

spice_options = {
    "1️⃣ Mild": "少し辛くしてください",
    "2️⃣ Medium": "普通の辛さでお願いします",
    "4️⃣ Very Hot": "とても辛くしてください",
}

selected_spice = st.radio(
    "Choose Spice Level",
    list(spice_options.keys()),
    horizontal=True
)
st.session_state.history.insert(0, {
    "original": "Spice Level",
    "translated": spice_options[selected_spice]
})



st.markdown(f"""
<div class='result-box'>

<b>🌶 Spice Request</b>
<br><br>

{spice_options[selected_spice]}

</div>
""", unsafe_allow_html=True)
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

            try:

                tts = gTTS(
                    text=japanese,
                    lang="ja"
                )

                tts.save("quick_phrase.mp3")

                with open("quick_phrase.mp3", "rb") as audio_file:

                    st.audio(
                        audio_file.read(),
                        format="audio/mp3"
                    )

            except Exception as e:

                st.error(f"Error: {e}")

    index += 1

# =====================
# HISTORY
# =====================
if st.session_state.history:

    st.subheader("💬 Recent Translations")

    for index, item in enumerate(
        st.session_state.history[:5]
    ):

        st.markdown(f"""
        <div class='result-box'>

        <b>📝 Original</b><br>
        {item['original']}

        <br><br>

        <b>🌍 Translation</b><br>
        {item['translated']}

        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "📤 Send to Kitchen",
            key=f"send_{index}"
        ):

            st.session_state.orders.insert(
                0,
                item['translated']
            )

            st.success("✅ Sent to kitchen!")

if st.button("🗑 Clear History"):

    st.session_state.history = []

    st.rerun()

# =====================
# KITCHEN ORDERS
# =====================

if st.session_state.orders:

    st.subheader("👨‍🍳 Kitchen Orders")

    for order in st.session_state.orders:

        st.markdown(f"""
        <div class='result-box'>

        🍽 {order}

        </div>
        """, unsafe_allow_html=True)

# =====================
# FOOTER
# =====================

st.divider()
st.caption("Vesta Demo")