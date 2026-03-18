import requests
import json
import time
import os
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.WARNING)
ch = logging.StreamHandler()
ch.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
logger.addHandler(ch)


class ExchangeRateProvider:
    DEFAULT_API_URL = "https://api.exchangerate-api.com/v4/latest/USD"
    CACHE_FILE = "exchange_rates.json"
    CACHE_EXPIRY = 3600  # 1 hour

    def __init__(self, api_url: str = None, cache_file: str = None, cache_expiry: int = None):
        self.api_url = (api_url or self.DEFAULT_API_URL).strip()
        self.cache_file = cache_file or self.CACHE_FILE
        self.cache_expiry = cache_expiry or self.CACHE_EXPIRY

    def _load_from_cache(self):
        try:
            if os.path.exists(self.cache_file):
                with open(self.cache_file, 'r') as f:
                    data = json.load(f)
                    if time.time() - data.get('timestamp', 0) < self.cache_expiry:
                        return data.get('rates')
        except (json.JSONDecodeError, KeyError, OSError):
            pass
        return None

    def _save_to_cache(self, rates):
        try:
            with open(self.cache_file, 'w') as f:
                json.dump({'timestamp': time.time(), 'rates': rates}, f)
        except OSError as e:
            logger.warning(f"Failed to save cache: {e}")

    def get_rates(self):
        rates = self._load_from_cache()
        if rates is not None:
            return rates

        try:
            response = requests.get(self.api_url, timeout=5)
            response.raise_for_status()
            data = response.json()
            rates = data['rates']
            self._save_to_cache(rates)
            return rates
        except Exception as e:
            logger.error(f"Failed to fetch rates from {self.api_url}: {e}")
            return None