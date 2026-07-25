import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize Model
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_ai_response(prompt: str):
    """
    Generate AI response using Gemini.
    """

    try:
        response = model.generate_content(prompt)

        if response and hasattr(response, "text"):
            return response.text

        return "No response generated."

    except Exception as e:
        return f"AI Error: {str(e)}"


from PIL import Image
def generate_image_ai_response(image, prompt):
    """
    Analyze uploaded image using Gemini Vision.
    """

    try:

        img = Image.open(image)

        response = model.generate_content(
            [
                prompt,
                img
            ]
        )

        if response and hasattr(response, "text"):

            return response.text

        return "No AI response generated."

    except Exception as e:

        return f"AI Error: {str(e)}"