"""
Monitoring and alerting for errors and abuse
"""
import logging
from config import LOGGING_CONFIG, SECURITY_CONFIG

class Monitor:
    def __init__(self):
        self.logger = logging.getLogger('chatbot')
        self.abuse_threshold = 5
        self.user_warnings = {}

    def log_error(self, error_msg):
        self.logger.error(error_msg)

    def detect_abuse(self, user_id):
        self.user_warnings[user_id] = self.user_warnings.get(user_id, 0) + 1
        if self.user_warnings[user_id] > self.abuse_threshold:
            self.logger.warning(f'User {user_id} flagged for abuse/spam.')
            return True
        return False

# Example usage:
# monitor = Monitor()
# monitor.log_error('Database connection failed')
# if monitor.detect_abuse('user123'): print('Block user')
