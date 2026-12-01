"""Official Python client for the Scrapier ``realtor-search-listings`` endpoint.

Scrape Realtor.com listings with price history, schools and pet policy.

Walks the listings behind a Realtor.com search URL, around forty a page,
with far more per row than ``scrapier-realtor-property``: days on
market, the last price change and when, HOA and mortgage figures, nearby
schools, pet policy and move-in date.

The extra fields lean rental -- ``petPolicy``, ``moveInDate``,
``applicationUrl``, ``specials`` -- so this is the endpoint for rental
searches, and the better one for anything needing price history.

::

    from scrapier_realtor_search_listings import RealtorSearchListings

    client = RealtorSearchListings(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    url = "https://www.realtor.com/realestateandhomes-search/Austin_TX"
    for listing in client.iter_search_listings(url, max_items=120):
        if (listing["daysOnMarket"] or 0) > 60 and \
                listing["lastPriceChangeAmount"]:
            print(listing["price"], listing["daysOnMarket"],
                  listing["lastPriceChangeAmount"],
                  listing["permalink"])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncRealtorSearchListings` is the same surface, awaited.

One package per endpoint: this one wraps ``realtor-search-listings`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncRealtorSearchListings
from .client import RealtorSearchListings
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "RealtorSearchListings",
    "AsyncRealtorSearchListings",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]
