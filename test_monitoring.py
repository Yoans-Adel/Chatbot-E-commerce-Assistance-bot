import unittest
from monitoring import Monitor

class TestMonitor(unittest.TestCase):
    def test_log_error_and_abuse(self):
        monitor = Monitor()
        monitor.log_error('Test error')
        for i in range(6):
            abuse = monitor.detect_abuse('user1')
        self.assertTrue(abuse)

if __name__ == '__main__':
    unittest.main()
