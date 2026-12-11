
from dotenv import load_dotenv
from google import genai
import os

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY", "").strip()

try:
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Explain machine learning in simple words."
    )

    print("Gemini connection successful!")
    print("\nAI Response:")
    print(response.text)

    client.close()

except Exception as e:
    print("Connection failed:")
    print(e)
