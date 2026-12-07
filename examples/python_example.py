"""Run polymarket-scraper on Apify and print the results. pip install apify-client"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = {'mode': 'trending',
 'status': 'active',
 'sortBy': 'volume24hr',
 'includeDescription': True,
 'maxMarkets': 20}
run = client.actor("kamerozkan/polymarket-scraper").call(run_input=run_input)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
