import os
from dotenv import load_dotenv

load_dotenv('LLM_PROTO.env') 

api_key = os.getenv("OPENAI_API_KEY")