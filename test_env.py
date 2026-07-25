from dotenv import load_dotenv
import os

loaded = load_dotenv(".env")

print("Loaded:", loaded)
print("Current Directory:", os.getcwd())
print("API:", os.getenv("GEMINI_API_KEY"))