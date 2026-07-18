import os

API_PREFIX = '/api'
DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')
