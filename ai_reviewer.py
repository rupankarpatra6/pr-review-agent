# ai_reviewer.py
import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

# Load secrets from .env
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

# Initialize Hugging Face client if token is available
client = InferenceClient("bigcode/starcoder", token=HF_TOKEN) if HF_TOKEN else None

def ai_review(diff_text: str) -> str:
    """
    Uses Hugging Face StarCoder model to review code diffs.
    Returns AI-generated feedback or error message.
    """
    if not HF_TOKEN:
        return "⚠️ ERROR: Hugging Face token missing. Please add HF_TOKEN to your .env file."

    if not client:
        return "⚠️ ERROR: Hugging Face client could not be initialized."

    # Prompt for AI
    prompt = f"""
    You are a senior software engineer reviewing a pull request.

    Review the following code diff and provide:
    1. Code quality feedback
    2. Readability improvements
    3. Potential bugs or risks
    4. Security concerns

    Code diff:
    {diff_text}
    """

    try:
        response = client.text_generation(
            prompt,
            max_new_tokens=300,
            temperature=0.5,   # balanced creativity
        )
        return response.strip()

    except Exception as e:
        return f"⚠️ ERROR: Hugging Face request failed → {e}"


# ✅ Quick test (run: python ai_reviewer.py)
if __name__ == "__main__":
    sample_diff = """- print('Hello World')\n+ print('Hello, World!')"""
    print(ai_review(sample_diff))
