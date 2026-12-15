# Levels.fyi API endpoint reference and client usage

This reference lists all 19 public Levels.fyi API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/levelsfyi`, `crawlora-levelsfyi`, and `crawlora-levelsfyi` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Levels.fyi locally; Crawlora is independent from and not endorsed by Levels.fyi or its owners.

The package tracks the public API contract revision `sha256:40759ab1ee2438ca2aabdbabc0f14596a1e4f25794220340135ae42130f1ab87` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `levelsfyi`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `cities` | `cities` | `levelsfyi.cities` | `GET /levelsfyi/cities` | `query` (query, required) | Look up Levels.fyi cities, regions and their market ids |
| `communities` | `communities` | `levelsfyi.communities` | `GET /levelsfyi/communities` | — | List the public Levels.fyi communities |
| `communityComments` | `community_comments` | `levelsfyi.community_comments` | `GET /levelsfyi/community-comments` | `thread_id` (query, required), `order` (query, optional; values: `DESC`, `ASC`), `limit` (query, optional) | Read the full comment list of one Levels.fyi community thread |
| `communityFeed` | `community_feed` | `levelsfyi.community_feed` | `GET /levelsfyi/community-feed` | `type` (query, required; values: `trending`, `new`, `relevance`, `topOfLastMonth`), `community_id` (query, optional), `search` (query, optional), `limit` (query, optional), `skip_thread_ids` (query, optional) | Read the Levels.fyi community discussion feed |
| `communityThread` | `community_thread` | `levelsfyi.community_thread` | `GET /levelsfyi/community-thread` | `id` (query, required) | Read one Levels.fyi community thread with its comments |
| `companiesByLevel` | `companies_by_level` | `levelsfyi.companies_by_level` | `GET /levelsfyi/companies-by-level` | `job_family_slug` (query, optional) | List the companies Levels.fyi publishes level data for, per job family |
| `company` | `company` | `levelsfyi.company` | `GET /levelsfyi/company` | `slug` (query, required) | Read one Levels.fyi company profile |
| `companyDefaultCountry` | `company_default_country` | `levelsfyi.company_default_country` | `GET /levelsfyi/company-default-country` | `slug` (query, required) | Read the country and currency Levels.fyi defaults a company to |
| `companySearch` | `company_search` | `levelsfyi.company_search` | `GET /levelsfyi/company-search` | `query` (query, required) | Search Levels.fyi companies by name |
| `currencies` | `currencies` | `levelsfyi.currencies` | `GET /levelsfyi/currencies` | — | List Levels.fyi currencies and their USD conversion rates |
| `focusTags` | `focus_tags` | `levelsfyi.focus_tags` | `GET /levelsfyi/focus-tags` | — | List Levels.fyi focus tags |
| `histogram` | `histogram` | `levelsfyi.histogram` | `GET /levelsfyi/histogram` | `job_family_slug` (query, required), `location_slug` (query, required) | Read the Levels.fyi pay distribution for a job family and location |
| `jobFamilies` | `job_families` | `levelsfyi.job_families` | `GET /levelsfyi/job-families` | — | List Levels.fyi job families and their categories |
| `jobTitles` | `job_titles` | `levelsfyi.job_titles` | `GET /levelsfyi/job-titles` | — | List Levels.fyi job titles with their job family and focus tag |
| `locations` | `locations` | `levelsfyi.locations` | `GET /levelsfyi/locations` | `slugs` (query, required) | Resolve Levels.fyi location slugs to ids and currency |
| `newsStories` | `news_stories` | `levelsfyi.news_stories` | `GET /levelsfyi/news-stories` | `limit` (query, optional), `offset` (query, optional) | List the Levels.fyi editorial news stories |
| `salaries` | `salaries` | `levelsfyi.salaries` | `GET /levelsfyi/salaries` | `job_family_slug` (query, required), `country_ids` (query, optional), `currency` (query, optional), `company_slug` (query, optional), `focus_tag_slug` (query, optional), `limit` (query, optional) | Read published Levels.fyi salary submissions |
| `sitemap` | `sitemap` | `levelsfyi.sitemap` | `GET /levelsfyi/sitemap` | `url` (query, optional) | Discover Levels.fyi sitemap links and pages |
| `topCompanies` | `top_companies` | `levelsfyi.top_companies` | `GET /levelsfyi/top-companies` | `job_family_slug` (query, required), `country_id` (query, required) | Read the Levels.fyi top-paying companies for a job family |

## Client forms

- JavaScript: import `LevelsFyiClient` (also exported as `Client`) from `@crawlora-org/levelsfyi`; use `new LevelsFyiClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `LevelsFyiClient` (also exported as `Client`) from `crawlora_levelsfyi`; use `with LevelsFyiClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncLevelsFyiClient`, used with `async with` and `await`.
- Rust: add `crawlora-levelsfyi` with Cargo; import `Client` and the generated operation parameter struct, then call `client.levelsfyi.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-levelsfyi/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
