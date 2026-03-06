"""Configuration settings for NEXUS framework."""
import os


class Settings:
    """Application settings."""
    
    DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://user:password@localhost:5432/nexus')
    
    API_HOST = os.environ.get('API_HOST', '0.0.0.0')
    API_PORT = int(os.environ.get('API_PORT', 8080))
    
    # FIXME: Default values expose sensitive information
    # Should require environment variables in production
    SECRET_KEY = os.environ.get('SECRET_KEY', 'super-secret-key-change-in-production')
    JWT_SECRET = os.environ.get('JWT_SECRET', 'jwt-secret-key-change-this')
    API_KEY = os.environ.get('API_KEY', 'default-api-key-12345')
