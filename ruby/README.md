# Crawlora Levels.fyi API client for Ruby (`crawlora-levelsfyi`)

This Ruby gem calls Crawlora's hosted Levels.fyi API at `https://api.crawlora.net/api/v1`. It exposes 19 endpoints covering salary benchmarks, company levels, job families, and public community threads; it does not call or scrape Levels.fyi directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-ruby-pricing)

## Install

```ruby
gem "crawlora-levelsfyi"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/levelsfyi"

client = Crawlora::Levelsfyi::Client.new
result = client.request("levelsfyi-company-search", JSON.parse("{\"query\": \"Google\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 19 API operations.

```ruby
client = Crawlora::Levelsfyi::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Levels.fyi API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-levelsfyi/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-levelsfyi) for account setup, the API operation reference, and release history.
