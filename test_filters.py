import unittest
from filters import should_delete, filter_emails


class TestFilters(unittest.TestCase):

    def test_email_on_limit_date_is_selected(self):
        email = {
            "subject": "Oferta especial",
            "starred": False,
            "category": "promotions",
            "date": "2025-01-01"
        }

        result = should_delete(email, "2025-01-01")

        self.assertTrue(result)

    def test_new_email_is_not_selected(self):
        email = {
                    "subject": "Oferta especial",
                    "starred": False,
                    "category": "promotions",
                    "date": "2025-06-20"
                }

        result = should_delete(email, "2025-01-01")
        
        self.assertFalse(result)

    def test_filter_emails_by_keyword(self):
        emails = [
            {
                "subject": "Oferta especial",
                "starred": False,
                "category": "promotions",
                "date": "2024-03-15"
            },
            {
                "subject": "Descuento anual",
                "starred": False,
                "category": "promotions",
                "date": "2024-01-10"
            }
        ]

        results = filter_emails(emails, "2025-01-01", "oferta")

        self.assertEqual(results, [emails[0]])

    def test_starred_email_is_preserved(self):
        email = {
            "subject": "Factura",
            "starred": True,
            "category": "promotions",
            "date": "2023-01-10"
        }

        result = should_delete(email, "2025-01-01")

        self.assertFalse(result)

    def test_old_promotion_is_selected(self):
        email = {
                "subject": "Factura",
                "starred": False,
                "category": "promotions",
                "date": "2024-03-15"
        }

        result = should_delete(email, "2025-01-01")
        
        self.assertTrue(result)