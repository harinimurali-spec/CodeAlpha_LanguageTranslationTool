from io import BytesIO

import requests
import streamlit as st
from gtts import gTTS

LANGUAGES = {
    "English": "en", "Hindi": "hi", "Tamil": "ta", "Telugu": "te",
    "Kannada": "kn", "Malayalam": "ml", "French": "fr",
    "German": "de", "Spanish": "es", "Japanese": "ja",
}
def translate(text, source, target):
    response = requests.get(
        "https://translate.googleapis.com/translate_a/single",
        params={"client": "gtx", "sl": source, "tl": target,
                "dt": "t", "q": text},
        timeout=10,
    )
    response.raise_for_status()
    return "".join(part[0] for part in response.json()[0])


st.title("Language Translator")

left, right = st.columns(2)
source = left.selectbox("From", ["Auto detect"] + list(LANGUAGES))
target = right.selectbox("To", list(LANGUAGES), index=1)
text = st.text_area("Text to translate", max_chars=1000)

if st.button("Translate"):
    if not text.strip():
        st.warning("Type some text first.")
    else:
        try:
            result = translate(
                text, LANGUAGES.get(source, "auto"), LANGUAGES[target]
            )
        except Exception as error:
            st.error(f"Translation failed. Try again later. ({error})")
        else:
            st.subheader("Translation")
            st.code(result, language=None, wrap_lines=True)
            try:
                audio = BytesIO()
                gTTS(result, lang=LANGUAGES[target]).write_to_fp(audio)
                st.audio(audio.getvalue(), format="audio/mp3")
            except Exception:
                st.info("Audio isn't available right now.")
                
