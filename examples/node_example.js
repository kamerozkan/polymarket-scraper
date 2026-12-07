// Run polymarket-scraper on Apify and print the results. npm install apify-client
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const input = {
  "mode": "trending",
  "status": "active",
  "sortBy": "volume24hr",
  "includeDescription": true,
  "maxMarkets": 20
};
const run = await client.actor('kamerozkan/polymarket-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
