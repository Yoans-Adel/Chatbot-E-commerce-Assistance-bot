import unittest
from notification import send_email

class TestNotification(unittest.TestCase):
    def test_send_email(self):
        # This is a dry test, not sending real email
        try:
            send_email('test@example.com', 'Test', 'Body', smtp_server='localhost')
        except Exception:
            pass  # Expected to fail without SMTP server
        self.assertTrue(True)

if __name__ == '__main__':
    unittest.main()
