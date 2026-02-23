from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY=os.getenv('GROQ_API_KEY')
MODEL_NAME="llama-3.1-8b-instant"
HUGGING_FACE_API=os.getenv("HUGGING_API_KEY")

# class Settings():
    
#     # TAVILY_API_KEY=os.getenv('TAVILY_API_KEY')

#     ALLOWED_MODELS = [
#         "llama-3.3-70b-versatile",
#         "llama-3.1-8b-instant",
#         "meta-llama/llama-guard-4-12b",
#         "openai/gpt-oss-120b"
#     ]