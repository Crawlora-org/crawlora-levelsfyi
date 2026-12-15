# Crawlora Levels.fyi API client for Java

The official Java client for Crawlora's hosted Levels.fyi API. It exposes 19 endpoints covering salary benchmarks, company levels, job families, and public community threads. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-levelsfyi</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-java-console) to get an API key.

```java
import net.crawlora.levelsfyi.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.companySearch(Map.ofEntries(Map.entry("query", "Google")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Levels.fyi API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-levelsfyi/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-levelsfyi)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-java-api-docs)
