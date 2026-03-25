from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

print("API KEY VALUE:", api_key)
print("SECRET VALUE:", api_secret)

def get_client():
    return Client(api_key, api_secret, testnet=True)