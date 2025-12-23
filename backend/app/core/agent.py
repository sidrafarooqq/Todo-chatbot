from openai import AsyncOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Define the model to use
MODEL = "gpt-4o"

def get_agent_client():
    return client
