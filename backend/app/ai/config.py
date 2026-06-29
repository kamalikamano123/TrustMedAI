import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API")

MODEL_NAME = "llama-3.3-70b-versatile"

MODEL_PATH = "../models/final_biobert"

LABEL_ENCODER_PATH = "../artifacts/label_encoder.pkl"

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)