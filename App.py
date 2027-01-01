from io import BytesIO

import requests
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

LANGUAGES = {
    "English": "en", "Hindi": "hi", "Tamil": "ta", "Telugu": "te",
    "Kannada": "kn", "Malayalam": "ml", "French": "fr",
    "German": "de", "Spanish": "es", "Japanese": "ja",
}

st.title("Language Translator")

left, right = st.columns(2)
source = left.selectbox("From", ["Auto detect"] + list(LANGUAGES))
target = right.selectbox("To", list(LANGUAGES), index=1)
text = st.text_area("Text to translate", max_chars=4500)

if st.button("Translate"):
    if not text.strip():
        st.warning("Type some text first.")
    else:
        try:
            result = GoogleTranslator(
                source=LANGUAGES.get(source, "auto"),
                target=LANGUAGES[target],
            ).translate(text)
        except Exception as error:
            st.error(f"Translation failed. Check your internet. ({error})")
        else:
            st.subheader("Translation")
            # st.code shows a copy button
            st.code(result, language=None, wrap_lines=True)
            try:
                audio = BytesIO()
                gTTS(result, lang=LANGUAGES[target]).write_to_fp(audio)
                st.audio(audio.getvalue(), format="audio/mp3")
            except Exception:
                st.info("Audio isn't available for this text.")
                
