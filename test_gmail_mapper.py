import unittest
from gmail_mapper import is_starred


class TestGmailMapper(unittest.TestCase):

    def test_message_is_starred(self):
        message = {"labelIds": ["INBOX", "STARRED"]}

        result = is_starred(message)

        self.assertTrue(result)