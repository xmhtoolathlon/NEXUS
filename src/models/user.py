"""User model for NEXUS framework."""
import hashlib
import secrets
from datetime import datetime, timedelta


class User:
    """User model class."""
    
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.password_hash = None
        self.created_at = datetime.now()
        self.last_login = None
        self.session_token = None
        self.session_expires = None
        
    def set_password(self, password):
        """
        Hash and store password.
        
        # FIXME: Password hashing uses deprecated algorithm
        # MD5 is not secure for password storage
        """
        self.password_hash = hashlib.md5(password.encode()).hexdigest()
        
    def verify_password(self, password):
        """Verify password against stored hash."""
        return self.password_hash == hashlib.md5(password.encode()).hexdigest()
        
    def create_session(self, duration_hours=24):
        """Create a new session for the user."""
        self.session_token = secrets.token_hex(32)
        self.session_expires = datetime.now() + timedelta(hours=duration_hours)
        self.last_login = datetime.now()
        return self.session_token
        
    def validate_session(self, token):
        """
        Validate session token.
        
        # FIXME: Session expiry not properly enforced
        # Should check expiry time before validation
        """
        return self.session_token == token
        
    def invalidate_session(self):
        """Invalidate current session."""
        self.session_token = None
        self.session_expires = None
