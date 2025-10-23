"""Example usage of the REST API Extractor for stock trading"""

import logging
import sys
from datetime import datetime, timedelta
from src.api_extractor import PolygonAPIClient
from src.api_extractor.config import config
from src.api_extractor.models import AggregateBar, TickerDetails

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main function to demonstrate API extractor usage"""
    
    # Get API key from configuration
    api_key = config.polygon_api_key
    
    if not api_key:
        logger.error("POLYGON_API_KEY not found in environment variables")
        logger.info("Please set POLYGON_API_KEY in your environment or .env file")
        sys.exit(1)
    
    # Initialize the Polygon API client
    with PolygonAPIClient(api_key) as client:
        logger.info("Starting API Extractor Example")
        
        # Example 1: Get ticker details
        try:
            logger.info("\n=== Example 1: Get Ticker Details ===")
            ticker = "AAPL"
            details_data = client.get_ticker_details(ticker)
            logger.info(f"Ticker Details for {ticker}:")
            logger.info(f"Response: {details_data}")
            
            # Parse into model
            if details_data.get('status') == 'OK':
                ticker_details = TickerDetails.from_polygon_response(details_data)
                logger.info(f"Ticker: {ticker_details.ticker}")
                logger.info(f"Name: {ticker_details.name}")
                logger.info(f"Market: {ticker_details.market}")
        except Exception as e:
            logger.error(f"Error getting ticker details: {e}")
        
        # Example 2: Get previous day's close
        try:
            logger.info("\n=== Example 2: Get Previous Close ===")
            ticker = "AAPL"
            prev_close_data = client.get_previous_close(ticker)
            logger.info(f"Previous Close for {ticker}:")
            logger.info(f"Response: {prev_close_data}")
        except Exception as e:
            logger.error(f"Error getting previous close: {e}")
        
        # Example 3: Get aggregate bars (historical data)
        try:
            logger.info("\n=== Example 3: Get Aggregate Bars ===")
            ticker = "AAPL"
            to_date = datetime.now().strftime("%Y-%m-%d")
            from_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
            
            agg_data = client.get_aggregates(
                ticker=ticker,
                multiplier=1,
                timespan="day",
                from_date=from_date,
                to_date=to_date,
                limit=10
            )
            logger.info(f"Aggregate Bars for {ticker} from {from_date} to {to_date}:")
            logger.info(f"Response status: {agg_data.get('status')}")
            logger.info(f"Results count: {agg_data.get('resultsCount', 0)}")
            
            # Parse into models
            if agg_data.get('results'):
                bars = AggregateBar.from_polygon_response(agg_data)
                logger.info(f"First bar: {bars[0] if bars else 'No data'}")
        except Exception as e:
            logger.error(f"Error getting aggregates: {e}")
        
        # Example 4: Search for tickers
        try:
            logger.info("\n=== Example 4: Search Tickers ===")
            search_query = "Apple"
            search_results = client.search_tickers(search_query, limit=5)
            logger.info(f"Search results for '{search_query}':")
            logger.info(f"Response: {search_results}")
        except Exception as e:
            logger.error(f"Error searching tickers: {e}")
        
        # Example 5: Get market status
        try:
            logger.info("\n=== Example 5: Get Market Status ===")
            market_status = client.get_market_status()
            logger.info(f"Market Status:")
            logger.info(f"Response: {market_status}")
        except Exception as e:
            logger.error(f"Error getting market status: {e}")
        
        logger.info("\n=== API Extractor Example Complete ===")


if __name__ == "__main__":
    main()
