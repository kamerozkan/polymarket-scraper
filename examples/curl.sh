#!/usr/bin/env bash
# Run polymarket-scraper synchronously and get the dataset items back. Needs APIFY_TOKEN.
curl -s -X POST "https://api.apify.com/v2/acts/kamerozkan~polymarket-scraper/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"mode": "trending", "status": "active", "sortBy": "volume24hr", "includeDescription": true, "maxMarkets": 20}'
