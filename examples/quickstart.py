"""Realtor Listings Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_realtor_search_listings import RealtorSearchListings

client = RealtorSearchListings()  # reads SCRAPIER_API_KEY

url = "https://www.realtor.com/realestateandhomes-search/Austin_TX"
for listing in client.iter_search_listings(url, max_items=120):
    if (listing["daysOnMarket"] or 0) > 60 and \
            listing["lastPriceChangeAmount"]:
        print(listing["price"], listing["daysOnMarket"],
              listing["lastPriceChangeAmount"],
              listing["permalink"])
