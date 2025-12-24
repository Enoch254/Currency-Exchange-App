import sys
import os

# Add src to path just in case
sys.path.append(os.getcwd())

from src.api_client import CurrencyAPI

def test_api():
    print("Testing Currency Exchange API...")
    api = CurrencyAPI()
    
    print(f"Base URL: {api.base_url}")
    # Don't print the key if it's sensitive, but here it's likely empty or public
    
    print("Fetching rates for USD...")
    data = api.get_rates("USD")
    
    if data:
        print("Successfully fetched rates!")
        if "rates" in data:
            rates = data["rates"]
            print(f"Total currencies found: {len(rates)}")
            print(f"EUR Rate: {rates.get('EUR', 'N/A')}")
            print(f"GBP Rate: {rates.get('GBP', 'N/A')}")
        else:
            print("Response valid but 'rates' key missing.")
            print(data)
    else:
        print("Failed to fetch rates. Check console for errors.")

if __name__ == "__main__":
    test_api()
