import streamlit as st
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os

# Load env
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

if not HF_TOKEN:
    st.error("HF_TOKEN not found")
    st.stop()

# Hugging Face Client
client = InferenceClient(
    provider="hf-inference",
    api_key=HF_TOKEN
)

# UI
st.set_page_config(page_title="AI Review Bot")

st.title("🤖 AI Review Sentiment Chatbot")

review = st.text_area("Enter your review")

if st.button("Analyze Review"):

    if review:

        try:
            result = client.text_classification(
                review,
                model="cardiffnlp/twitter-roberta-base-sentiment-latest"
            )

            label = result[0].label
            score = result[0].score

            if label == "POSITIVE":
                emoji = "😊"
                msg = "Users generally had a good experience."

            else:
                emoji = "😕"
                msg = "This review shows dissatisfaction."

            st.success(f"Sentiment: {label} {emoji}")
            st.write(f"Confidence: {score:.2%}")
            st.write("### Analysis")
            st.write(msg)

        except Exception as e:
            st.error(str(e))