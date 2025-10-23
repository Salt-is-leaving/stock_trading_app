"""Base REST API Extractor for making HTTP requests to APIs"""

import logging
from typing import Dict, Optional, Any
import requests
from requests.exceptions import RequestException, HTTPError, Timeout


class BaseAPIExtractor:
    """
    Base class for REST API extraction with common functionality.
    
    This class provides core methods for making HTTP requests to REST APIs
    with error handling, logging, and response parsing.
    """
    
    def __init__(self, base_url: str, api_key: Optional[str] = None):
        """
        Initialize the API Extractor.
        
        Args:
            base_url: The base URL for the API
            api_key: Optional API key for authentication
        """
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.logger = logging.getLogger(self.__class__.__name__)
        self.session = requests.Session()
        
        if api_key:
            self._configure_authentication()
    
    def _configure_authentication(self):
        """Configure authentication headers or parameters."""
        pass
    
    def _build_url(self, endpoint: str) -> str:
        """
        Build the complete URL from base URL and endpoint.
        
        Args:
            endpoint: API endpoint path
            
        Returns:
            Complete URL string
        """
        endpoint = endpoint.lstrip('/')
        return f"{self.base_url}/{endpoint}"
    
    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: int = 30
    ) -> Dict[str, Any]:
        """
        Make an HTTP request to the API.
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint
            params: Query parameters
            data: Request body data
            headers: Additional headers
            timeout: Request timeout in seconds
            
        Returns:
            Response data as dictionary
            
        Raises:
            RequestException: If request fails
        """
        url = self._build_url(endpoint)
        
        try:
            self.logger.info(f"Making {method} request to {url}")
            
            response = self.session.request(
                method=method,
                url=url,
                params=params,
                json=data,
                headers=headers,
                timeout=timeout
            )
            
            response.raise_for_status()
            
            return response.json() if response.content else {}
            
        except Timeout as e:
            self.logger.error(f"Request timeout for {url}: {e}")
            raise
        except HTTPError as e:
            self.logger.error(f"HTTP error for {url}: {e}")
            raise
        except RequestException as e:
            self.logger.error(f"Request failed for {url}: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Unexpected error for {url}: {e}")
            raise
    
    def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: int = 30
    ) -> Dict[str, Any]:
        """
        Make a GET request.
        
        Args:
            endpoint: API endpoint
            params: Query parameters
            headers: Additional headers
            timeout: Request timeout in seconds
            
        Returns:
            Response data as dictionary
        """
        return self._make_request('GET', endpoint, params=params, headers=headers, timeout=timeout)
    
    def post(
        self,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: int = 30
    ) -> Dict[str, Any]:
        """
        Make a POST request.
        
        Args:
            endpoint: API endpoint
            data: Request body data
            params: Query parameters
            headers: Additional headers
            timeout: Request timeout in seconds
            
        Returns:
            Response data as dictionary
        """
        return self._make_request('POST', endpoint, params=params, data=data, headers=headers, timeout=timeout)
    
    def close(self):
        """Close the session."""
        self.session.close()
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
