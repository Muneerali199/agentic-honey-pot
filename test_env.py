from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Print the API key
api_key = os.environ.get('HONEY_POT_API_KEY')
print(f"HONEY_POT_API_KEY from environment: {api_key}")

# Print all environment variables that contain 'HONEY'
for key, value in os.environ.items():
    if 'HONEY' in key:
        print(f"{key}: {value}")