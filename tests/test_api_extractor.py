"""Unit tests for the API Extractor"""

import unittest
from unittest.mock import Mock, patch, MagicMock
from src.api_extractor.base_extractor import BaseAPIExtractor
from src.api_extractor.polygon_client import PolygonAPIClient
from src.api_extractor.models import StockQuote, TickerDetails, AggregateBar
from requests.exceptions import HTTPError, Timeout


class TestBaseAPIExtractor(unittest.TestCase):
    """Test cases for BaseAPIExtractor"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.base_url = "https://api.test.com"
        self.api_key = "test_key"
        self.extractor = BaseAPIExtractor(self.base_url, self.api_key)
    
    def tearDown(self):
        """Clean up after tests"""
        self.extractor.close()
    
    def test_initialization(self):
        """Test extractor initialization"""
        self.assertEqual(self.extractor.base_url, self.base_url)
        self.assertEqual(self.extractor.api_key, self.api_key)
        self.assertIsNotNone(self.extractor.session)
    
    def test_build_url(self):
        """Test URL building"""
        endpoint = "/v1/test"
        expected_url = f"{self.base_url}/v1/test"
        self.assertEqual(self.extractor._build_url(endpoint), expected_url)
        
        # Test with leading slash
        endpoint = "v1/test"
        self.assertEqual(self.extractor._build_url(endpoint), expected_url)
    
    @patch('src.api_extractor.base_extractor.requests.Session.request')
    def test_successful_get_request(self, mock_request):
        """Test successful GET request"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"data": "test"}
        mock_response.content = b'{"data": "test"}'
        mock_request.return_value = mock_response
        
        result = self.extractor.get("/test")
        
        self.assertEqual(result, {"data": "test"})
        mock_request.assert_called_once()
    
    @patch('src.api_extractor.base_extractor.requests.Session.request')
    def test_http_error_handling(self, mock_request):
        """Test HTTP error handling"""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = HTTPError("Not Found")
        mock_request.return_value = mock_response
        
        with self.assertRaises(HTTPError):
            self.extractor.get("/test")
    
    @patch('src.api_extractor.base_extractor.requests.Session.request')
    def test_timeout_handling(self, mock_request):
        """Test timeout handling"""
        mock_request.side_effect = Timeout("Request timeout")
        
        with self.assertRaises(Timeout):
            self.extractor.get("/test")
    
    def test_context_manager(self):
        """Test context manager usage"""
        with BaseAPIExtractor(self.base_url, self.api_key) as extractor:
            self.assertIsNotNone(extractor.session)


class TestPolygonAPIClient(unittest.TestCase):
    """Test cases for PolygonAPIClient"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.api_key = "test_polygon_key"
        self.client = PolygonAPIClient(self.api_key)
    
    def tearDown(self):
        """Clean up after tests"""
        self.client.close()
    
    def test_initialization(self):
        """Test client initialization"""
        self.assertEqual(self.client.api_key, self.api_key)
        self.assertEqual(self.client.base_url, PolygonAPIClient.DEFAULT_BASE_URL)
    
    def test_add_api_key(self):
        """Test API key addition to parameters"""
        params = self.client._add_api_key()
        self.assertEqual(params['apiKey'], self.api_key)
        
        # Test with existing parameters
        existing_params = {'limit': 10}
        params = self.client._add_api_key(existing_params)
        self.assertEqual(params['apiKey'], self.api_key)
        self.assertEqual(params['limit'], 10)
    
    @patch('src.api_extractor.base_extractor.requests.Session.request')
    def test_get_ticker_details(self, mock_request):
        """Test getting ticker details"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "status": "OK",
            "results": {
                "ticker": "AAPL",
                "name": "Apple Inc.",
                "market": "stocks",
                "locale": "us"
            }
        }
        mock_response.content = b'{"status": "OK"}'
        mock_request.return_value = mock_response
        
        result = self.client.get_ticker_details("AAPL")
        
        self.assertEqual(result["status"], "OK")
        self.assertEqual(result["results"]["ticker"], "AAPL")
    
    @patch('src.api_extractor.base_extractor.requests.Session.request')
    def test_get_aggregates(self, mock_request):
        """Test getting aggregate bars"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "ticker": "AAPL",
            "status": "OK",
            "results": [
                {
                    "t": 1609459200000,
                    "o": 100.0,
                    "h": 105.0,
                    "l": 99.0,
                    "c": 103.0,
                    "v": 1000000
                }
            ]
        }
        mock_response.content = b'{"status": "OK"}'
        mock_request.return_value = mock_response
        
        result = self.client.get_aggregates("AAPL", from_date="2021-01-01", to_date="2021-01-02")
        
        self.assertEqual(result["status"], "OK")
        self.assertEqual(result["ticker"], "AAPL")
        self.assertIn("results", result)


class TestModels(unittest.TestCase):
    """Test cases for data models"""
    
    def test_ticker_details_from_response(self):
        """Test creating TickerDetails from API response"""
        response_data = {
            "status": "OK",
            "results": {
                "ticker": "AAPL",
                "name": "Apple Inc.",
                "market": "stocks",
                "locale": "us",
                "primary_exchange": "NASDAQ"
            }
        }
        
        ticker_details = TickerDetails.from_polygon_response(response_data)
        
        self.assertEqual(ticker_details.ticker, "AAPL")
        self.assertEqual(ticker_details.name, "Apple Inc.")
        self.assertEqual(ticker_details.market, "stocks")
        self.assertEqual(ticker_details.locale, "us")
    
    def test_aggregate_bar_from_response(self):
        """Test creating AggregateBars from API response"""
        response_data = {
            "ticker": "AAPL",
            "status": "OK",
            "results": [
                {
                    "t": 1609459200000,
                    "o": 100.0,
                    "h": 105.0,
                    "l": 99.0,
                    "c": 103.0,
                    "v": 1000000
                }
            ]
        }
        
        bars = AggregateBar.from_polygon_response(response_data)
        
        self.assertEqual(len(bars), 1)
        self.assertEqual(bars[0].ticker, "AAPL")
        self.assertEqual(bars[0].open, 100.0)
        self.assertEqual(bars[0].high, 105.0)
        self.assertEqual(bars[0].low, 99.0)
        self.assertEqual(bars[0].close, 103.0)
        self.assertEqual(bars[0].volume, 1000000)
    
    def test_stock_quote_from_response(self):
        """Test creating StockQuote from API response"""
        response_data = {
            "ticker": "AAPL",
            "status": "OK",
            "results": [
                {
                    "t": 1609459200000,
                    "o": 100.0,
                    "h": 105.0,
                    "l": 99.0,
                    "c": 103.0,
                    "v": 1000000
                }
            ]
        }
        
        quote = StockQuote.from_polygon_response(response_data)
        
        self.assertEqual(quote.ticker, "AAPL")
        self.assertEqual(quote.price, 103.0)
        self.assertEqual(quote.volume, 1000000)


if __name__ == '__main__':
    unittest.main()
