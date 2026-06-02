import logging
import sys
from datetime import datetime
from logtail import LogtailHandler

token = 'R3zxTRndWKrzBZLscytvtf3R'
logger = logging.getLogger()
logger_error = logging.getLogger()

formate = logging.Formatter(
    fmt = '%(asctime)-s %(levelname)-s %(message)s'
)
current_date = datetime.now().strftime("%Y-%m-%d")
log_file_name = f"{current_date}.log"
error_log_file = f"{current_date}_error.log"

better_stack_handler = LogtailHandler(source_token = token)
stream_handler = logging.StreamHandler(sys.stdout)
file_handler = logging.FileHandler(log_file_name)
error_file_handler = logging.FileHandler(error_log_file)

file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formate)

stream_handler.setFormatter(formate)
better_stack_handler.setFormatter(format)
error_file_handler.setLevel(logging.ERROR)
error_file_handler.setFormatter(format)

logger.handlers = [file_handler , stream_handler, better_stack_handler]
logger_error.handlers = [error_file_handler]
logger.setLevel(logging.INFO)
logger_error.setLevel(logging.ERROR)

logger_error.error('error occured')

