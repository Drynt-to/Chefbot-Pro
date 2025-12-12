"""
Configuration file for Chefbot Pro
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# App Configuration
APP_NAME = "Chefbot Pro"
APP_ICON = "🤖"
APP_LAYOUT = "wide"

# API Keys (loaded from environment variables)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
OLLAMA_MODEL = "llama3" # Atau model lain yang sudah Anda pull di Ollama
OLLAMA_BASE_URL = "http://ollama-api.gpu1.petra.ac.id"

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# Database Configuration
RECIPES_DB = os.path.join(DATA_DIR, "recipes.json")
USER_DATA_DB = os.path.join(DATA_DIR, "user_data.json")

# App Settings
MAX_RECIPE_HISTORY = 50
DEFAULT_SERVINGS = 2
SUPPORTED_IMAGE_FORMATS = [".jpg", ".jpeg", ".png", ".webp"]

# UI Theme Colors
PRIMARY_COLOR = "#FF7F50"  # Orange
SECONDARY_COLOR = "#1E232F"  # Dark
BACKGROUND_COLOR = "#F8F9FA"  # Light Gray
