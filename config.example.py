# ShadowCrypt Configuration
# Copy this file to config.py and fill in your values

# API Configuration
API_KEY = ""  # Get your key at shadowcrypt.io/api
API_ENDPOINT = "https://api.shadowcrypt.io/v1"

# Encryption Settings
DEFAULT_ITERATIONS = 480000
SALT_PREFIX = "shadowcrypt_salt_v1"

# Logging
DEBUG_MODE = False
LOG_FILE = "shadowcrypt.log"

# Premium Features (requires valid API key)
ENABLE_CLOUD_BACKUP = False
ENABLE_SECURE_DELETE = True
MAX_FILE_SIZE_MB = 100
