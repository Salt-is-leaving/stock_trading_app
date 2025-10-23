# Stock Trading App - REST API Extractor

Python stock trading app with a powerful REST API Extractor built for Polygon.io API.

## Features

- 🚀 **REST API Extractor**: Generic base class for making HTTP requests to any REST API
- 📈 **Polygon.io Integration**: Specialized client for extracting stock market data
- 🔒 **Error Handling**: Comprehensive error handling for network requests
- 📊 **Data Models**: Clean data models for stock quotes, ticker details, and aggregate bars
- ⚙️ **Configuration Management**: Easy API key management through environment variables
- 🧪 **Unit Tests**: Complete test coverage for all components
- 📝 **Logging**: Built-in logging for debugging and monitoring

## Project Structure

```
stock_trading_app/
├── src/
│   └── api_extractor/
│       ├── __init__.py
│       ├── base_extractor.py    # Generic REST API extractor base class
│       ├── polygon_client.py    # Polygon.io specific client
│       ├── models.py             # Data models for stock data
│       └── config.py             # Configuration management
├── tests/
│   ├── __init__.py
│   └── test_api_extractor.py   # Unit tests
├── example.py                   # Example usage script
├── requirements.txt             # Python dependencies
├── .env.example                 # Example environment variables
└── README.md                    # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Salt-is-leaving/stock_trading_app.git
cd stock_trading_app
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your Polygon.io API key:
```bash
cp .env.example .env
# Edit .env and add your API key
```

## Configuration

Create a `.env` file in the project root with your Polygon.io API key:

```
POLYGON_API_KEY=your_api_key_here
```

Get your free API key at [polygon.io](https://polygon.io)

## Usage

### Basic Example

```python
from src.api_extractor import PolygonAPIClient
from src.api_extractor.config import config

# Initialize client with API key
api_key = config.polygon_api_key
client = PolygonAPIClient(api_key)

# Get ticker details
ticker_data = client.get_ticker_details("AAPL")
print(ticker_data)

# Get previous day's close
prev_close = client.get_previous_close("AAPL")
print(prev_close)

# Get aggregate bars (historical data)
aggregates = client.get_aggregates(
    ticker="AAPL",
    multiplier=1,
    timespan="day",
    from_date="2023-01-01",
    to_date="2023-01-31"
)
print(aggregates)

# Close the client
client.close()
```

### Using Context Manager

```python
from src.api_extractor import PolygonAPIClient

with PolygonAPIClient(api_key) as client:
    ticker_data = client.get_ticker_details("AAPL")
    print(ticker_data)
# Client automatically closed
```

### Running the Example Script

```bash
python example.py
```

## API Extractor Methods

### PolygonAPIClient

- `get_ticker_details(ticker)` - Get details for a specific ticker
- `get_aggregates(ticker, multiplier, timespan, from_date, to_date, limit)` - Get aggregate bars
- `get_previous_close(ticker)` - Get previous day's OHLC
- `get_daily_open_close(ticker, date)` - Get daily OHLC for a specific date
- `get_grouped_daily(date, locale)` - Get daily data for all tickers
- `get_market_status()` - Get current market status
- `search_tickers(query, market, limit)` - Search for tickers

### BaseAPIExtractor

Generic base class that can be extended for other REST APIs:

```python
from src.api_extractor.base_extractor import BaseAPIExtractor

class MyAPIClient(BaseAPIExtractor):
    def __init__(self, api_key):
        super().__init__("https://api.example.com", api_key)
    
    def get_data(self, endpoint):
        return self.get(endpoint)
```

## Data Models

### StockQuote
- ticker
- price
- timestamp
- volume
- open, high, low, close

### TickerDetails
- ticker
- name
- market
- locale
- primary_exchange
- type
- currency_name

### AggregateBar
- ticker
- timestamp
- open, high, low, close
- volume

## Running Tests

```bash
python -m unittest discover tests
```

Or run specific tests:

```bash
python -m unittest tests.test_api_extractor
```

## Error Handling

The API extractor includes comprehensive error handling:

- **HTTPError**: HTTP errors (404, 500, etc.)
- **Timeout**: Request timeout errors
- **RequestException**: General request errors

All errors are logged with detailed information.

## Logging

The API extractor uses Python's built-in logging module. Configure logging in your application:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

See LICENSE file for details.

## Acknowledgments

- Built with [Polygon.io](https://polygon.io) API
- Powered by Python and requests library 
