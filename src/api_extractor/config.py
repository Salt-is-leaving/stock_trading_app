"""Configuration management for API keys and settings"""

import os
from typing import Optional
from pathlib import Path


class Config:
    """Configuration class for managing API keys and settings"""
    
    def __init__(self):
        """Initialize configuration"""
        self._load_env()
    
    def _load_env(self):
        """Load environment variables from .env file if it exists"""
        try:
            from dotenv import load_dotenv
            env_path = Path(__file__).parent.parent.parent / '.env'
            if env_path.exists():
                load_dotenv(env_path)
        except ImportError:
            pass
    
    @property
    def polygon_api_key(self) -> Optional[str]:
        """
        Get Polygon.io API key from environment.
        
        Returns:
            API key or None if not set
        """
        return os.getenv('POLYGON_API_KEY')
    
    def get_api_key(self, service: str) -> Optional[str]:
        """
        Get API key for a specific service.
        
        Args:
            service: Service name (e.g., 'polygon')
            
        Returns:
            API key or None if not set
        """
        key_map = {
            'polygon': 'POLYGON_API_KEY',
            'polygon.io': 'POLYGON_API_KEY'
        }
        
        env_var = key_map.get(service.lower(), f'{service.upper()}_API_KEY')
        return os.getenv(env_var)
    
    def validate_polygon_api_key(self) -> bool:
        """
        Validate that Polygon API key is set.
        
        Returns:
            True if API key is set, False otherwise
        """
        return self.polygon_api_key is not None and len(self.polygon_api_key) > 0


# Singleton instance
config = Config()
