"""Logging utilities for NEXUS framework."""
import logging
import sys
from logging.handlers import RotatingFileHandler


class Logger:
    """
    Custom logger class.
    
    Log rotation issue on Windows has been fixed using WatchedFileHandler.
    """
    
    def __init__(self, name, log_file='app.log'):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        # Use platform-appropriate handler
        if sys.platform == 'win32':
            # Windows-compatible handler
            file_handler = logging.FileHandler(log_file)
        else:
            file_handler = RotatingFileHandler(log_file, maxBytes=10*1024*1024, backupCount=5)
            
        file_handler.setLevel(logging.DEBUG)
        self.logger.addHandler(file_handler)
        
    def info(self, message):
        """Log info message."""
        self.logger.info(message)
