"""
Logging setup for E-commerce Chatbot
"""
import logging
from config import LOGGING_CONFIG

logging.basicConfig(
    level=getattr(logging, LOGGING_CONFIG['level']),
    format='%(asctime)s %(levelname)s %(message)s',
    filename=LOGGING_CONFIG['log_file'],
    filemode='a'
)

if LOGGING_CONFIG['enable_console']:
    console = logging.StreamHandler()
    console.setLevel(getattr(logging, LOGGING_CONFIG['level']))
    formatter = logging.Formatter('%(asctime)s %(levelname)s %(message)s')
    console.setFormatter(formatter)
    logging.getLogger('').addHandler(console)

logger = logging.getLogger('chatbot')

# Usage:
# logger.info('Chatbot started')
# logger.error('Something went wrong')
