"""Deployment script for NEXUS application."""
import subprocess
import sys


class Deployer:
    """Handle application deployment."""
    
    def __init__(self, environment='staging'):
        self.environment = environment
        self.config_path = f'config/{environment}.yml'
        
    def deploy(self):
        """
        Deploy the application.
        
        # FIXME: Deployment script doesn't handle rollbacks
        # Need to save previous state before deploying
        """
        print(f"Deploying to {self.environment}...")
        self._build()
        self._push()
        print("Deployment complete!")
        
    def _build(self):
        """Build the application."""
        subprocess.run(['pip', 'install', '-r', 'requirements.txt'], check=True)
        
    def _push(self):
        """Push to deployment target."""
        if self.environment == 'production':
            subprocess.run(['kubectl', 'apply', '-f', 'k8s/production/'], check=True)
        else:
            subprocess.run(['kubectl', 'apply', '-f', 'k8s/staging/'], check=True)
