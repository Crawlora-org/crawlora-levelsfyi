# Levels.fyi clients for Crawlora

Official Crawlora client packages for the hosted Levels.fyi API. Access 19 API endpoints covering salary benchmarks, company levels, job families, and public community threads from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Levels.fyi locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Levels.fyi or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/levelsfyi`](javascript/README.md)
- Python: [`crawlora-levelsfyi`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-levelsfyi`](go.mod)
- Ruby: [`crawlora-levelsfyi`](ruby/README.md)
- Java: [`net.crawlora:crawlora-levelsfyi:0.1.0`](java/README.md)
- PHP: [`crawlora/levelsfyi`](php/README.md)
- Rust: [`crawlora-levelsfyi`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 19 selected public Levels.fyi API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
