"""Polygon.io REST API Client for stock market data extraction"""

from typing import Dict, Optional, Any, List
from datetime import datetime
from .base_extractor import BaseAPIExtractor


class PolygonAPIClient(BaseAPIExtractor):
    """
    Client for extracting stock market data from Polygon.io REST API.
    
    This class extends BaseAPIExtractor to provide specific methods
    for accessing Polygon.io stock market data endpoints.
    """
    
    DEFAULT_BASE_URL = "https://api.polygon.io"
    
    def __init__(self, api_key: str):
        """
        Initialize the Polygon API client.
        
        Args:
            api_key: Polygon.io API key
        """
        super().__init__(self.DEFAULT_BASE_URL, api_key)
    
    def _configure_authentication(self):
        """Configure API key authentication for Polygon.io."""
        # Polygon.io uses API key as query parameter
        pass
    
    def _add_api_key(self, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Add API key to request parameters.
        
        Args:
            params: Existing parameters
            
        Returns:
            Parameters with API key added
        """
        if params is None:
            params = {}
        params['apiKey'] = self.api_key
        return params
    
    def get_ticker_details(self, ticker: str) -> Dict[str, Any]:
        """
        Get details for a specific stock ticker.
        
        Args:
            ticker: Stock ticker symbol (e.g., 'AAPL')
            
        Returns:
            Ticker details including company info
        """
        endpoint = f"/v3/reference/tickers/{ticker}"
        params = self._add_api_key()
        return self.get(endpoint, params=params)
    
    def get_aggregates(
        self,
        ticker: str,
        multiplier: int = 1,
        timespan: str = "day",
        from_date: str = None,
        to_date: str = None,
        limit: int = 120
    ) -> Dict[str, Any]:
        """
        Get aggregate bars for a stock over a given date range.
        
        Args:
            ticker: Stock ticker symbol
            multiplier: Size of the timespan multiplier
            timespan: Size of the time window (minute, hour, day, week, month, quarter, year)
            from_date: Start date (YYYY-MM-DD)
            to_date: End date (YYYY-MM-DD)
            limit: Limit the number of results
            
        Returns:
            Aggregate bar data
        """
        if not from_date:
            from_date = "2023-01-01"
        if not to_date:
            to_date = datetime.now().strftime("%Y-%m-%d")
        
        endpoint = f"/v2/aggs/ticker/{ticker}/range/{multiplier}/{timespan}/{from_date}/{to_date}"
        params = self._add_api_key({'limit': limit})
        return self.get(endpoint, params=params)
    
    def get_previous_close(self, ticker: str) -> Dict[str, Any]:
        """
        Get the previous day's open, high, low, and close (OHLC) for a ticker.
        
        Args:
            ticker: Stock ticker symbol
            
        Returns:
            Previous day's OHLC data
        """
        endpoint = f"/v2/aggs/ticker/{ticker}/prev"
        params = self._add_api_key()
        return self.get(endpoint, params=params)
    
    def get_daily_open_close(self, ticker: str, date: str) -> Dict[str, Any]:
        """
        Get the open, high, low, close and volume for a ticker on a specific date.
        
        Args:
            ticker: Stock ticker symbol
            date: Date in YYYY-MM-DD format
            
        Returns:
            Daily OHLC data
        """
        endpoint = f"/v1/open-close/{ticker}/{date}"
        params = self._add_api_key()
        return self.get(endpoint, params=params)
    
    def get_grouped_daily(self, date: str, locale: str = "us") -> Dict[str, Any]:
        """
        Get the daily open, high, low, and close for all tickers.
        
        Args:
            date: Date in YYYY-MM-DD format
            locale: Market locale (us, global)
            
        Returns:
            Grouped daily data for all tickers
        """
        endpoint = f"/v2/aggs/grouped/locale/{locale}/market/stocks/{date}"
        params = self._add_api_key()
        return self.get(endpoint, params=params)
    
    def get_market_status(self) -> Dict[str, Any]:
        """
        Get the current trading status of the market.
        
        Returns:
            Market status information
        """
        endpoint = "/v1/marketstatus/now"
        params = self._add_api_key()
        return self.get(endpoint, params=params)
    
    def search_tickers(
        self,
        query: str,
        market: str = "stocks",
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        Search for tickers matching a query.
        
        Args:
            query: Search query
            market: Market type (stocks, crypto, fx)
            limit: Maximum results to return
            
        Returns:
            Search results
        """
        endpoint = "/v3/reference/tickers"
        params = self._add_api_key({
            'search': query,
            'market': market,
            'limit': limit
        })
        return self.get(endpoint, params=params)
