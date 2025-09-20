# ShadowCrypt Configuration
# WARNING: Do not commit this file with real credentials!

# API Configuration  
API_KEY = "ECL{c0mm1t_h1st0ry_n3v3r_f0rg3ts}"  # My test key - remember to remove!
API_ENDPOINT = "https://api.shadowcrypt.io/v1"

# Encryption Settings
DEFAULT_ITERATIONS = 480000
SALT_PREFIX = "shadowcrypt_salt_v1"

# Logging
DEBUG_MODE = True  # TODO: disable before release
LOG_FILE = "shadowcrypt.log"

# Premium Features (requires valid API key)
ENABLE_CLOUD_BACKUP = False
ENABLE_SECURE_DELETE = True
MAX_FILE_SIZE_MB = 100
