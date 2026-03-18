from .rate_provider import ExchangeRateProvider

class CurrencyConverter:
    def __init__(self, provider=None):
        self.provider = provider or ExchangeRateProvider()
        self.rates = self.provider.get_rates()
        if self.rates is None:
            raise RuntimeError("Unable to load exchange rates. Check internet or API.")

    def convert(self, amount: float, to_currency: str) -> float:
        if not isinstance(amount, (int, float)):
            raise TypeError("Amount must be numeric")
        if not isinstance(to_currency, str):
            raise TypeError("Target currency must be a string code (e.g., 'EUR')")

        rate = self.rates.get(to_currency.upper())
        if rate is None:
            raise ValueError(f"Currency '{to_currency}' not supported. Available: {list(self.rates.keys())}")

        return round(amount * rate, 2)