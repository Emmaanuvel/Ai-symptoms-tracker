"""
Configuration file for the Symptom Analyzer Chatbot
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Flask Configuration
class Config:
    """Base configuration"""
    DEBUG = False
    TESTING = False
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-me')
    SESSION_TYPE = 'filesystem'
    PERMANENT_SESSION_LIFETIME = 3600  # 1 hour
    
    # Model Configuration
    MODEL_NAME = "facebook/bart-large-mnli"
    USE_GPU = os.getenv('USE_GPU', 'False').lower() == 'true'
    MAX_INPUT_LENGTH = 500
    
    # Application Configuration
    MAX_CHAT_HISTORY_LENGTH = 50
    ENABLE_ANALYTICS = False
    
    # Symptom Analysis Configuration
    MIN_CONFIDENCE_THRESHOLD = 0.15  # 15% minimum confidence
    TOP_N_CONDITIONS = 5  # Show top 5 conditions
    INCLUDE_DISCLAIMER = True


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False
    FLASK_ENV = 'development'


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    FLASK_ENV = 'production'
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Strict'


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DEBUG = True
    WTF_CSRF_ENABLED = False


# Select configuration based on environment
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config(env=None):
    """Get configuration for the given environment"""
    if env is None:
        env = os.getenv('FLASK_ENV', 'development')
    return config.get(env, config['default'])
