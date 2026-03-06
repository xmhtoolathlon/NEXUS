"""Logging utilities for NEXUS framework."""
import logging
from logging.handlers import RotatingFileHandler


class Logger:
    """
    Custom logger class.
    
    # FIXME: Log rotation not working on Windows
    # RotatingFileHandler has issues with file locks on Windows
    """
    
    def __init__(self, name, log_file='app.log'):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
    def info(self, message):
        """Log info message."""
        self.logger.info(message)
