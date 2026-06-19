import streamlit as st
from transformers import pipeline

st.set_page_config(
    page_title="Language Detection System",
    page_icon="🌍",
    layout="centered"
)

@st.cache_resource
def load_model():
    return pipeline(
        "text-classification",
        model="papluca/xlm-roberta-base-language-detection"
    )

detector = load_model()

LANG_MAP = {
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "hi": "Hindi",
    "zh": "Chinese",
    "ko": "Korean",
    "vi": "Vietnamese",
    "th": "Thai",
    "ar": "Arabic",
    "ja": "Japanese",
    "ru": "Russian",
    "it": "Italian",
    "pt": "Portuguese",
    "nl": "Dutch",
    "tr": "Turkish",
    "pl": "Polish",
    "el": "Greek",
    "sv": "Swedish",
    "da": "Danish",
    "fi": "Finnish"
}

st.title("🌍 Language Detection System")
st.write(
    "Detect the language of any text using a pretrained XLM-RoBERTa Transformer model."
)

text = st.text_area(
    "Enter Text",
    height=150,
    placeholder="Type text here..."
)

if st.button("Detect Language"):

    if text.strip():

        result = detector(text)[0]

        code = result["label"]
        confidence = result["score"]

        language = LANG_MAP.get(code, code)

        st.success(f"Predicted Language: {language}")

        st.metric(
            label="Confidence",
            value=f"{confidence*100:.2f}%"
        )

        st.write("### Model Output")

        st.json({
            "language_code": code,
            "language": language,
            "confidence": round(confidence, 4)
        })

    else:
        st.warning("Please enter some text.")