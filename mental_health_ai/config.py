"""
Configuration file for Mental Health AI System
"""

import os

# Base paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODELS_DIR = os.path.join(BASE_DIR, "models")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

# Create directories if they don't exist
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)

# Data paths
TEXT_DATA_DIR = os.path.join(DATA_DIR, "text")
AUDIO_DATA_DIR = os.path.join(DATA_DIR, "audio")
IMAGE_DATA_DIR = os.path.join(DATA_DIR, "images")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")

# Model paths
TEXT_MODEL_PATH = os.path.join(MODELS_DIR, "text_model.h5")
AUDIO_MODEL_PATH = os.path.join(MODELS_DIR, "audio_model.h5")
IMAGE_MODEL_PATH = os.path.join(MODELS_DIR, "image_model.h5")
MULTIMODAL_MODEL_PATH = os.path.join(MODELS_DIR, "multimodal_model.h5")

# Model parameters
TEXT_MAX_LENGTH = 512
AUDIO_SAMPLE_RATE = 22050
AUDIO_DURATION = 5  # seconds
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 50
LEARNING_RATE = 0.001

# Mental health disorders to detect
DISORDERS = ["depression", "anxiety", "stress", "normal"]

# Thresholds for alerts
DEPRESSION_THRESHOLD = 0.6
ANXIETY_THRESHOLD = 0.6
STRESS_THRESHOLD = 0.6

# API Keys (should be set as environment variables)
TWITTER_API_KEY = os.getenv("TWITTER_API_KEY", "")
TWITTER_API_SECRET = os.getenv("TWITTER_API_SECRET", "")

# Resource links
HELP_RESOURCES = {
    "depression": [
        {
            "name": "National Suicide Prevention Lifeline",
            "url": "https://suicidepreventionlifeline.org/",
            "phone": "988"
        },
        {
            "name": "Mental Health America",
            "url": "https://www.mhanational.org/",
            "phone": "1-800-273-8255"
        }
    ],
    "anxiety": [
        {
            "name": "Anxiety and Depression Association of America",
            "url": "https://adaa.org/",
            "phone": "240-485-1001"
        },
        {
            "name": "Crisis Text Line",
            "url": "https://www.crisistextline.org/",
            "phone": "Text HOME to 741741"
        }
    ],
    "stress": [
        {
            "name": "American Psychological Association",
            "url": "https://www.apa.org/helpcenter/stress",
            "phone": ""
        },
        {
            "name": "Mental Health First Aid",
            "url": "https://www.mentalhealthfirstaid.org/",
            "phone": ""
        }
    ]
}

