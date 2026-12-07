# Polymarket Scraper - Live Prediction Market Odds and Volume

Scrape Polymarket prediction markets, live outcome probabilities, 24h and total volume, liquidity, bid-ask spread, price changes and event metadata. Search by keyword, category tag or direct Polymarket event/market URL. Pure JSON API, fast MCP-ready output, pay per market.

**[Run it on Apify Store](https://apify.com/kamerozkan/polymarket-scraper)**: no servers, no proxies to manage, results as JSON, CSV or Excel, or straight into your app through the API.

## Why use it

- Runs in the cloud on [Apify](https://apify.com/kamerozkan/polymarket-scraper); start it from the browser, the API, a schedule, or tools like Make, n8n and Zapier.
- Pay only for results. The current price and plan discounts are always on the [Store page](https://apify.com/kamerozkan/polymarket-scraper).
- Cap the cost of any run with the maximum cost per run setting.

## Quick start

1. Open the [Actor page](https://apify.com/kamerozkan/polymarket-scraper) and click **Try for free**.
2. Paste an input like the one below and click **Start**.
3. Download the dataset or read it over the API.

```json
{
  "mode": "trending",
  "status": "active",
  "sortBy": "volume24hr",
  "includeDescription": true,
  "maxMarkets": 20
}
```

## Use it from code

Python ([examples/python_example.py](examples/python_example.py)), Node.js ([examples/node_example.js](examples/node_example.js)) and cURL ([examples/curl.sh](examples/curl.sh)) examples are in the `examples` folder. All of them need an [Apify API token](https://console.apify.com/settings/integrations).

## Use in n8n & Make

- **n8n:** Import [integrations/n8n-workflow.json](integrations/n8n-workflow.json) directly into your n8n workspace, set your `APIFY_TOKEN` environment variable (or Bearer token header), and click **Execute Workflow**.
- **Make / Zapier:** Call the Apify **Run an Actor** module with Actor ID `kamerozkan/polymarket-scraper` and the JSON input above, or POST to `https://api.apify.com/v2/acts/kamerozkan~polymarket-scraper/run-sync-get-dataset-items`.

## Use with AI Agents (Apify MCP)

This Actor works with Claude Desktop, Cursor, Windsurf and any MCP-compatible AI agent through the official [Apify MCP Server](https://mcp.apify.com). Copy [integrations/mcp-config.json](integrations/mcp-config.json) into your MCP client configuration and replace `YOUR_APIFY_TOKEN` with your token.

## Sample output

Real rows from a recent run, with any contact details masked. Full sample: [sample-output.json](sample-output.json).

```json
[
  {
    "marketId": "2467206",
    "question": "Will Bitcoin reach $95,000 by December 31, 2026?",
    "slug": "will-bitcoin-reach-95000-by-december-31-2026-from-june-8",
    "url": "https://polymarket.com/event/what-price-will-bitcoin-hit-before-2027",
    "eventId": "89502",
    "eventTitle": "What price will Bitcoin hit in 2026?",
    "eventSlug": "what-price-will-bitcoin-hit-before-2027",
    "eventUrl": "https://polymarket.com/event/what-price-will-bitcoin-hit-before-2027",
    "conditionId": "0xacec7e5b90ccb1ac4c950e3aff18156d6ce1bb7b0c87c001a281279412dca784",
    "status": "active",
    "active": true,
    "closed": false,
    "outcomes": [
      "Yes",
      "No"
    ],
    "outcomePrices": {
      "Yes": 0.014,
      "No": 0.986
    },
    "yesProbability": 0.014,
    "noProbability": 0.986,
    "yesProbabilityPct": 1.4,
    "lastTradePrice": 0.013,
    "bestBid": 0.013,
    "bestAsk": 0.015,
    "spread": 0.002,
    "oneHourPriceChange": -0.0005,
    "oneDayPriceChange": 0.004,
    "oneWeekPriceChange": 0.0005,
    "oneMonthPriceChange": -0.111,
    "volumeUsd": 1951930.16,
    "volume24hUsd": 105637.23,
    "volume1wkUsd": 339882.9,
    "volume1moUsd": 778358.1,
    "liquidityUsd": 98926.34,
    "startDate": "2026-06-08T04:57:16.471Z",
    "endDate": "2027-01-01T05:00:00Z",
    "updatedAt": "2026-12-07T13:12:30.675633Z",
    "resolutionSource": "https://www.binance.com/en/trade/BTC_USDT",
    "tags": [
      "Bitcoin",
      "Yearly",
      "Hit Price",
      "Crypto Prices",
      "Crypto",
      "Earn 3.25%"
    ],
    "clobTokenIds": [
      "37011650970792437921328530439273985710481032638212715110420998355785945483754",
      "101492056351751833920629364005167338435431925816936377971961169353021340085257"
    ],
    "sourceQuery": "tag:crypto",
    "scrapedAt": "2026-12-07T13:14:32.765587+00:00",
    "description": "This market will resolve to \"Yes\" if any Binance 1 minute candle for Bitcoin (BTC/USDT) between the creation of this market through 11:59 PM ET on the last day of the year specified in the title has a final \"High\" price equal to or greater than the price specified in the title. Otherwise, this market will resolve to \"No”. Price action before this market's creation will not be considered. The resolution source for this market is Binance, specifically the BTC/USDT \"High\" prices available at https://www.binance.com/en/trade/BTC_USDT, with the chart settings on \"1m\" for one-minute candles selected on the top bar. Please note that the outcome of this market depends solely on the price data from the Binance BTC/USDT trading pair. Prices from other exchanges, different trading pairs, or spot markets will not be considered for the resolution of this market."
  }
]
```

## Support

Found a problem or need a field? Open an issue on the [Actor's Issues tab](https://apify.com/kamerozkan/polymarket-scraper/issues) and include your run link.

---
This repository holds usage examples and sample data. The Actor itself runs on Apify.
