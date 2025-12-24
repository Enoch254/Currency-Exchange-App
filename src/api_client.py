import requests
import json
import os
try:
    from config import API_BASE_URL, API_KEY
except ImportError:
    API_BASE_URL = "https://api.exchangerate-api.com/v4/latest/"
    API_KEY = ""

class CurrencyAPI:
    def __init__(self):
        self.base_url = API_BASE_URL
        self.api_key = API_KEY
        self.CURRENCY_NAMES = {
            "USD": "United States Dollar",
            "EUR": "Euro",
            "GBP": "British Pound Sterling",
            "JPY": "Japanese Yen",
            "AUD": "Australian Dollar",
            "CAD": "Canadian Dollar",
            "CHF": "Swiss Franc",
            "CNY": "Chinese Yuan",
            "SEK": "Swedish Krona",
            "NZD": "New Zealand Dollar",
            "MXN": "Mexican Peso",
            "SGD": "Singapore Dollar",
            "HKD": "Hong Kong Dollar",
            "NOK": "Norwegian Krone",
            "KRW": "South Korean Won",
            "TRY": "Turkish Lira",
            "RUB": "Russian Ruble",
            "INR": "Indian Rupee",
            "BRL": "Brazilian Real",
            "ZAR": "South African Rand",
            "KES": "Kenyan Shilling",
            "NGN": "Nigerian Naira",
            "GHS": "Ghanaian Cedi",
            "EGP": "Egyptian Pound",
            # Add more as needed, covering major global currencies
        }

    def get_rates(self, base_currency="USD"):
        """
        Fetches exchange rates for a given base currency.
        Tries to fetch from API first, then falls back to local cache.
        """
        cache_file = "rates_cache.json"
        
        # Try fetching from API
        try:
            url = f"{self.base_url}{base_currency}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if "rates" in data:
                # Save to cache
                with open(cache_file, "w") as f:
                    json.dump(data, f)
                return data
        except Exception as e:
            print(f"Error fetching rates from API: {e}")
            print("Attempting to load from cache...")

        # Fallback to cache if API failed
        if os.path.exists(cache_file):
            try:
                with open(cache_file, "r") as f:
                    data = json.load(f)
                if "rates" in data:
                    print("Loaded rates from cache.")
                    return data
            except Exception as cache_e:
                print(f"Error reading cache: {cache_e}")
                
        return None

    def get_supported_currencies(self):
        """
        Returns a list of tuples (code, full_name) for supported currencies.
        """
        return [(code, name) for code, name in self.CURRENCY_NAMES.items()]

    def get_flag_url(self, currency_code):
        """
        Returns the URL for the country flag associated with the currency.
        Uses flagcdn.com.
        """
        # Map currency to country code (ISO 3166-1 alpha-2)
        # This is a partial list for major currencies.
        currency_to_country = {
            "USD": "us", "EUR": "eu", "GBP": "gb", "JPY": "jp",
            "AUD": "au", "CAD": "ca", "CHF": "ch", "CNY": "cn",
            "SEK": "se", "NZD": "nz", "MXN": "mx", "SGD": "sg",
            "HKD": "hk", "NOK": "no", "KRW": "kr", "TRY": "tr",
            "RUB": "ru", "INR": "in", "BRL": "br", "ZAR": "za",
            "KES": "ke", "NGN": "ng", "GHS": "gh", "EGP": "eg",
        }
        
        country_code = currency_to_country.get(currency_code)
        if country_code:
            return f"https://flagcdn.com/w40/{country_code}.png"
        return "https://flagcdn.com/w40/un.png" # Placeholder/UN flag


