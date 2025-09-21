import os
from dotenv import load_dotenv

load_dotenv()

# VirusTotal API Configuration
VIRUSTOTAL_API_KEY = "5e7462ff1292d17f79cbd3b71c19c9ea67819c131672c8effa389360cee23ed5"
VIRUSTOTAL_BASE_URL = "https://www.virustotal.com/api/v3"

# Application Configuration
APP_NAME = "SafePredict"
APP_VERSION = "1.0.0"
DEBUG = True

# File upload settings
MAX_FILE_SIZE = 32 * 1024 * 1024  # 32MB
ALLOWED_EXTENSIONS = {'.exe', '.dll', '.pdf', '.doc', '.docx', '.zip', '.rar', '.7z'}

# Risk assessment thresholds
RISK_THRESHOLDS = {
    'low': 0.1,
    'medium': 0.3,
    'high': 0.7,
    'critical': 0.9
}
