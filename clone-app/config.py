import os

class Config:
    """Application configuration"""

    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = os.environ.get('DEBUG', 'False').lower() == 'true'

    # Upload settings
    UPLOAD_FOLDER = 'static/uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'pdf'}

    # Model settings
    MODEL_NAME = 'deepseek-ai/DeepSeek-OCR'
    LOAD_MODEL_ON_STARTUP = False  # Set to True to load model on startup
    USE_GPU = True  # Set to False to use CPU only

    # OCR settings
    DEFAULT_BASE_SIZE = 1024
    DEFAULT_IMAGE_SIZE = 640
    DEFAULT_CROP_MODE = True
    SAVE_RESULTS = True
    TEST_COMPRESS = True

    # Server settings
    HOST = '0.0.0.0'
    PORT = 5000

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    LOAD_MODEL_ON_STARTUP = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    LOAD_MODEL_ON_STARTUP = True

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
