import requests
import argparse

def fetch_coingecko_news(coin_id):
    """Fetch news articles for a specific cryptocurrency from CoinGecko"""
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/news"
    response = requests.get(url)
    return response.json()

def fetch_coinmarketcap_data(coin_id, api_key):
    """Fetch market data for a specific cryptocurrency from CoinMarketCap"""
    url = f"https://pro-api.coinmarketcap.com/v1/cryptocurrencies/{coin_id}"
    headers = {
        "X-CMC_PRO_API_KEY": api_key  # Replace with actual API key
    }
    response = requests.get(url, headers=headers)
    return response.json()

def main():
    parser = argparse.ArgumentParser(description="Cryptocurrency Data Aggregator")
    parser.add_argument("--coins", nargs="+", default=["bitcoin", "ethereum"], 
                        help="List of coin IDs (e.g. bitcoin, ethereum)")
    parser.add_argument("--cmc-key", required=True, 
                        help="Your CoinMarketCap API key (get one at https://pro.coinmarketcap.com)")
    args = parser.parse_args()
    
    for coin_id in args.coins:
        print(f"\n=== {coin_id.upper()} ===")
        
        # Fetch and display news
        news = fetch_coingecko_news(coin_id)
        if news:
            print("\nLatest News:")
            for article in news[:3]:  # Show first 3 articles
                print(f"- {article['title']}")
                print(f"  {article['url']}")
        else:
            print("No news found")
        
        # Fetch and display market data
        market_data = fetch_coinmarketcap_data(coin_id, args.cmc_key)
        if market_data.get('error'):
            print("Error fetching market data")
        else:
            print("\nMarket Data:")
            print(f"Rank: {market_data['rank']}")
            print(f"Price: ${market_data['quote']['USD']['price']:.2f}")
            print(f"Market Cap: ${market_data['quote']['USD']['market_cap']:.2f}")
            print(f"24h Volume: ${market_data['quote']['USD']['volume_24h']:.2f}")

if __name__ == "__main__":
    main()
