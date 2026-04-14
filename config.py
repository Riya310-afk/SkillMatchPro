import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "data", "skills.db")
RAPIDAPI_KEY = "YOUR_API_KEY"
RAPIDAPI_HOST = "jsearch.p.rapidapi.com"
DEBUG = True
SECRET_KEY = "supersecretkey"