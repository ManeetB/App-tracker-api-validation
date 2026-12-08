import os
from dotenv import load_dotenv
from pathlib import Path

# Get the Path of project root directory
rootDir = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(rootDir / ".env", override=True)

# Application configuration
BASE_URL = os.getenv("BASE_URL", "http://localhost:3050")
API_USERNAME = os.getenv("API_USERNAME")
API_PASSWORD = os.getenv("API_PASSWORD")

# Validate mandatory configuration
assert BASE_URL, "BASE_URL is missing. Check environment file."
assert API_USERNAME, "API_USERNAME is missing. Check environment file."
assert API_PASSWORD, "API_PASSWORD is missing. Check environment file."