SUPPORTED_CURRENCIES = frozenset({"PLN", "EUR"})


def validate_payment(amount_minor: int, currency: str) -> None:
    """Validate a payment amount expressed in minor currency units."""
    if type(amount_minor) is not int or amount_minor <= 0:
        raise ValueError("Amount must be a positive integer in minor units")
    if currency not in SUPPORTED_CURRENCIES:
        raise ValueError("Unsupported currency")
