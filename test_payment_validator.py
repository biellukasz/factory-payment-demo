import unittest

from payment_validator import validate_payment


class PaymentValidatorTests(unittest.TestCase):
    def test_accepts_positive_amount_in_supported_currency(self):
        for currency in ("PLN", "EUR"):
            with self.subTest(currency=currency):
                self.assertIsNone(validate_payment(1250, currency))

    def test_rejects_invalid_amount(self):
        for amount in (0, -1, 12.5, True):
            with self.subTest(amount=amount):
                with self.assertRaisesRegex(ValueError, "positive integer"):
                    validate_payment(amount, "PLN")

    def test_rejects_unsupported_currency(self):
        with self.assertRaisesRegex(ValueError, "Unsupported currency"):
            validate_payment(1250, "USD")
