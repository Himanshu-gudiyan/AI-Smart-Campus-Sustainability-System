import os
from PIL import Image
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def analyze_electricity_image(image):

    prompt = """
You are an AI Sustainability Expert.

Analyze the uploaded room image.

Identify all visible electrical appliances.

For every appliance provide:

- Appliance Name
- Estimated Wattage (Watts)
- Estimated Daily Usage (Hours)

Finally provide:

1. Total Estimated Daily Electricity Consumption (kWh)

2. Estimated Monthly Electricity Consumption

3. Estimated Monthly Electricity Bill (₹)

4. Estimated Monthly CO₂ Emission

5. Sustainability Score (0-100)

6. Top 5 Energy Saving Recommendations.

Keep the response professional.
"""

    response = model.generate_content(
        [prompt, image]
    )

    return response.text
