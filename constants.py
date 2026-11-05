# Load API keys from the .env file (see .env.example)
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

# Models
VISION_MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"

STT_MODEL = "whisper-large-v3"
