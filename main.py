from dotenv import load_dotenv
import os

print("Current directory:", os.getcwd())

loaded = load_dotenv()
print("load_dotenv returned:", loaded)

print("GOOGLE_API_KEY =", os.getenv("GOOGLE_API_KEY"))



