from dotenv import load_dotenv
import os

load_dotenv()

SITE_URL = os.getenv('SITE_URL')
USERNAME = os.getenv('USERNAME')
PASSWORD = os.getenv('PASSWORD')
SEARCH_QUERY = os.getenv('SEARCH_QUERY')
HEADLESS = os.getenv('HEADLESS', 'false').lower() == 'true'

