# Changelog

All notable changes to `scrapier-realtor-search-listings` are recorded
here. This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `realtor-search-listings` endpoint.

### Added

- `RealtorSearchListings` and `AsyncRealtorSearchListings`, with identical surfaces.
- `search_listings`, `iter_search_listings` and `search_listings_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-realtor-search-listings` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `url` for the wire's `urls`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **``daysOnMarket`` with ``lastPriceChangeAmount`` is the reason to use
this endpoint.** A listing that has sat for ninety days and cut its
price twice is a different proposition from a fresh one at the same
number, and ``scrapier-realtor-property`` cannot tell you which you are
looking at.

- **The price field is ``price``**, not ``listPrice`` as on
``scrapier-realtor-property``. The two endpoints disagree on this and on
casing generally -- rows here are camelCase.

- **``description`` is a nested block, not text.** It holds the beds,
baths and size. The listing's prose is not in it, which catches people
out.

- **The rental fields are empty on for-sale listings.** ``petPolicy``,
``moveInDate`` and ``applicationUrl`` only populate for rentals, so
their absence tells you what kind of search URL you passed.

- ``__typename`` is Realtor.com's own GraphQL artefact, passed through
untouched. Harmless, and a useful hint about which upstream shape a row
came from.

[0.1.0]: https://github.com/devscraper-007/scrapier-realtor-search-listings/releases/tag/v0.1.0
