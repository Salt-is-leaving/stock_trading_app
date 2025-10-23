"""Data models for stock trading data"""

from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime


@dataclass
class StockQuote:
    """Stock quote data model"""
    ticker: str
    price: float
    timestamp: datetime
    volume: Optional[int] = None
    open: Optional[float] = None
    high: Optional[float] = None
    low: Optional[float] = None
    close: Optional[float] = None
    
    @classmethod
    def from_polygon_response(cls, data: dict) -> 'StockQuote':
        """
        Create StockQuote from Polygon API response.
        
        Args:
            data: Response data from Polygon API
            
        Returns:
            StockQuote instance
        """
        results = data.get('results', [{}])[0] if data.get('results') else {}
        
        return cls(
            ticker=data.get('ticker', ''),
            price=results.get('c', 0.0),
            timestamp=datetime.fromtimestamp(results.get('t', 0) / 1000),
            volume=results.get('v'),
            open=results.get('o'),
            high=results.get('h'),
            low=results.get('l'),
            close=results.get('c')
        )


@dataclass
class TickerDetails:
    """Ticker details data model"""
    ticker: str
    name: str
    market: str
    locale: str
    primary_exchange: Optional[str] = None
    type: Optional[str] = None
    currency_name: Optional[str] = None
    
    @classmethod
    def from_polygon_response(cls, data: dict) -> 'TickerDetails':
        """
        Create TickerDetails from Polygon API response.
        
        Args:
            data: Response data from Polygon API
            
        Returns:
            TickerDetails instance
        """
        results = data.get('results', {})
        
        return cls(
            ticker=results.get('ticker', ''),
            name=results.get('name', ''),
            market=results.get('market', ''),
            locale=results.get('locale', ''),
            primary_exchange=results.get('primary_exchange'),
            type=results.get('type'),
            currency_name=results.get('currency_name')
        )


@dataclass
class AggregateBar:
    """Aggregate bar data model (OHLCV)"""
    ticker: str
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: int
    
    @classmethod
    def from_polygon_bar(cls, ticker: str, bar: dict) -> 'AggregateBar':
        """
        Create AggregateBar from Polygon bar data.
        
        Args:
            ticker: Stock ticker symbol
            bar: Bar data from Polygon API
            
        Returns:
            AggregateBar instance
        """
        return cls(
            ticker=ticker,
            timestamp=datetime.fromtimestamp(bar.get('t', 0) / 1000),
            open=bar.get('o', 0.0),
            high=bar.get('h', 0.0),
            low=bar.get('l', 0.0),
            close=bar.get('c', 0.0),
            volume=bar.get('v', 0)
        )
    
    @classmethod
    def from_polygon_response(cls, data: dict) -> List['AggregateBar']:
        """
        Create list of AggregateBars from Polygon API response.
        
        Args:
            data: Response data from Polygon API
            
        Returns:
            List of AggregateBar instances
        """
        ticker = data.get('ticker', '')
        results = data.get('results', [])
        
        return [cls.from_polygon_bar(ticker, bar) for bar in results]
