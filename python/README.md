# crawlora-levelsfyi — Levels.fyi API client for Python

Python client for Crawlora's hosted Levels.fyi API. It exposes 19 API endpoints covering salary benchmarks, company levels, job families, and public community threads. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-python-homepage); the package does not run a browser or scrape
Levels.fyi locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Levels.fyi or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-python-pricing)

## Install

```sh
python -m pip install crawlora-levelsfyi
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_levelsfyi import LevelsFyiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LevelsFyiClient(api_key=api_key) as client:
    result_1 = client.company_search(query='Google')
    print(result_1)
    result_2 = client.job_families()
    print(result_2)
```

The package also exports `Client` as an alias for `LevelsFyiClient`. Operation
methods are available directly in snake_case and through the `levelsfyi`
group. The async package client is `AsyncLevelsFyiClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-levelsfyi/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-levelsfyi/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_levelsfyi import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.company_search(query='Google')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-levelsfyi/blob/main/examples/python.py) for a complete usage example.

## Supported Levels.fyi API endpoints

This package exposes every route below through direct snake_case methods and the `levelsfyi` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-levelsfyi/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/levelsfyi/cities` | `levelsfyi-cities` | Look up Levels.fyi cities, regions and their market ids |
| `GET` | `/levelsfyi/communities` | `levelsfyi-communities` | List the public Levels.fyi communities |
| `GET` | `/levelsfyi/community-comments` | `levelsfyi-community-comments` | Read the full comment list of one Levels.fyi community thread |
| `GET` | `/levelsfyi/community-feed` | `levelsfyi-community-feed` | Read the Levels.fyi community discussion feed |
| `GET` | `/levelsfyi/community-thread` | `levelsfyi-community-thread` | Read one Levels.fyi community thread with its comments |
| `GET` | `/levelsfyi/companies-by-level` | `levelsfyi-companies-by-level` | List the companies Levels.fyi publishes level data for, per job family |
| `GET` | `/levelsfyi/company` | `levelsfyi-company` | Read one Levels.fyi company profile |
| `GET` | `/levelsfyi/company-default-country` | `levelsfyi-company-default-country` | Read the country and currency Levels.fyi defaults a company to |
| `GET` | `/levelsfyi/company-search` | `levelsfyi-company-search` | Search Levels.fyi companies by name |
| `GET` | `/levelsfyi/currencies` | `levelsfyi-currencies` | List Levels.fyi currencies and their USD conversion rates |
| `GET` | `/levelsfyi/focus-tags` | `levelsfyi-focus-tags` | List Levels.fyi focus tags |
| `GET` | `/levelsfyi/histogram` | `levelsfyi-histogram` | Read the Levels.fyi pay distribution for a job family and location |
| `GET` | `/levelsfyi/job-families` | `levelsfyi-job-families` | List Levels.fyi job families and their categories |
| `GET` | `/levelsfyi/job-titles` | `levelsfyi-job-titles` | List Levels.fyi job titles with their job family and focus tag |
| `GET` | `/levelsfyi/locations` | `levelsfyi-locations` | Resolve Levels.fyi location slugs to ids and currency |
| `GET` | `/levelsfyi/news-stories` | `levelsfyi-news-stories` | List the Levels.fyi editorial news stories |
| `GET` | `/levelsfyi/salaries` | `levelsfyi-salaries` | Read published Levels.fyi salary submissions |
| `GET` | `/levelsfyi/sitemap` | `levelsfyi-sitemap` | Discover Levels.fyi sitemap links and pages |
| `GET` | `/levelsfyi/top-companies` | `levelsfyi-top-companies` | Read the Levels.fyi top-paying companies for a job family |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
