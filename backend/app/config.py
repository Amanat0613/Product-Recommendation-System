import os
import json
from dotenv import load_dotenv

load_dotenv()

class Config:
    DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:password@localhost:3306/recommendation_db")
    JWT_SECRET = os.getenv("JWT_SECRET", "your_secret_key_here")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 1 week

    GMAIL_USER = os.getenv("GMAIL_USER")
    GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")

    CLIP_MODEL_NAME = os.getenv("CLIP_MODEL_NAME", "openai/clip-vit-base-patch32")
    
    RECOMMENDATION_WEIGHTS = json.loads(os.getenv("RECOMMENDATION_WEIGHTS", '{"collaborative": 0.4, "content": 0.35, "visual": 0.25}'))
    
    ALERT_DAILY_LIMIT = int(os.getenv("ALERT_DAILY_LIMIT", 3))
    ALERT_CHECK_INTERVAL_SECONDS = int(os.getenv("ALERT_CHECK_INTERVAL_SECONDS", 900))

settings = Config()
