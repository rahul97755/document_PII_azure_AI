import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True,verbose=True)

# 🔥 DEBUG BLOCK (ADD HERE)
print("ENV FILE PATH:", env_path)
print("FILE EXISTS:", env_path.exists())

with open(env_path) as f:
    print("RAW ENV FILE:\n", f.read())

print("LANGUAGE_KEY (raw):", os.getenv("LANGUAGE_KEY"))

# Now read variables
LANGUAGE_ENDPOINT = os.getenv("LANGUAGE_ENDPOINT")
LANGUAGE_KEY = os.getenv("LANGUAGE_KEY")

DOC_INTELLIGENCE_ENDPOINT = os.getenv("DOC_INTELLIGENCE_ENDPOINT")
DOC_INTELLIGENCE_KEY = os.getenv("DOC_INTELLIGENCE_KEY")

INPUT_FILE="data/input.pdf"
OUTPUT_FILE="data/redacted_output.pdf"