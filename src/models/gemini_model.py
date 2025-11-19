"""
Gemini model integration - simple functions
"""
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def get_gemini_model(temperature=0.7):
    """Initialize and return Gemini model"""
    api_key = os.getenv("GEMINI_API_KEY")
    model_name = os.getenv("GEMINI_MODEL", "gemini-flash-latest")

    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=temperature
    )


def ask_gemini(prompt, temperature=0.7):
    """Simple function to ask Gemini a question"""
    model = get_gemini_model(temperature)
    response = model.invoke(prompt)
    return response.content


if __name__ == "__main__":
    # Test
    print("Testing Gemini integration...")
    response = ask_gemini("What is 2+2? Answer in one word.")
    print(f"Response: {response}")
