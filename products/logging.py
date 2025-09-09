import logging

logger = logging.getLogger(__name__)

def log_view_call(view_name):
    logger.info(f"{view_name} view called")
