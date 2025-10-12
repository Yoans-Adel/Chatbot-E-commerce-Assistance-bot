"""Logging setup for the E-commerce Chatbot."""
import logging
from pathlib import Path
from config import LOGGING_CONFIG


log_file_path = Path(LOGGING_CONFIG['log_file'])
log_file_path.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=getattr(logging, LOGGING_CONFIG['level']),
    format='%(asctime)s %(levelname)s %(message)s',
    filename=str(log_file_path),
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
