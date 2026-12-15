# Crawlora Levels.fyi Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `19`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| levelsfyi | `levelsfyi.cities` | `levelsfyi-cities` | `GET /levelsfyi/cities` | `query` (query String required) | `ApiKeyAuth` | `LevelsfyiCitiesResponse` |  |
| levelsfyi | `levelsfyi.communities` | `levelsfyi-communities` | `GET /levelsfyi/communities` | none | `ApiKeyAuth` | `LevelsfyiCommunitiesResponse` |  |
| levelsfyi | `levelsfyi.community_comments` | `levelsfyi-community-comments` | `GET /levelsfyi/community-comments` | `thread_id` (query i64 required)<br>`order` (query String enum{DESC, ASC})<br>`limit` (query i64) | `ApiKeyAuth` | `LevelsfyiCommunityCommentsResponse` |  |
| levelsfyi | `levelsfyi.community_feed` | `levelsfyi-community-feed` | `GET /levelsfyi/community-feed` | `type` (query String enum{trending, new, relevance, topOfLastMonth} required)<br>`community_id` (query i64)<br>`search` (query String)<br>`limit` (query i64)<br>`skip_thread_ids` (query Vec<i64>) | `ApiKeyAuth` | `LevelsfyiCommunityFeedResponse` |  |
| levelsfyi | `levelsfyi.community_thread` | `levelsfyi-community-thread` | `GET /levelsfyi/community-thread` | `id` (query i64 required) | `ApiKeyAuth` | `LevelsfyiCommunityThreadResponse` |  |
| levelsfyi | `levelsfyi.companies_by_level` | `levelsfyi-companies-by-level` | `GET /levelsfyi/companies-by-level` | `job_family_slug` (query String) | `ApiKeyAuth` | `LevelsfyiCompaniesByLevelResponse` |  |
| levelsfyi | `levelsfyi.company` | `levelsfyi-company` | `GET /levelsfyi/company` | `slug` (query String required) | `ApiKeyAuth` | `LevelsfyiCompanyResponse` |  |
| levelsfyi | `levelsfyi.company_default_country` | `levelsfyi-company-default-country` | `GET /levelsfyi/company-default-country` | `slug` (query String required) | `ApiKeyAuth` | `LevelsfyiCompanyDefaultCountryResponse` |  |
| levelsfyi | `levelsfyi.company_search` | `levelsfyi-company-search` | `GET /levelsfyi/company-search` | `query` (query String required) | `ApiKeyAuth` | `LevelsfyiCompanySearchResponse` |  |
| levelsfyi | `levelsfyi.currencies` | `levelsfyi-currencies` | `GET /levelsfyi/currencies` | none | `ApiKeyAuth` | `LevelsfyiCurrenciesResponse` |  |
| levelsfyi | `levelsfyi.focus_tags` | `levelsfyi-focus-tags` | `GET /levelsfyi/focus-tags` | none | `ApiKeyAuth` | `LevelsfyiFocusTagsResponse` |  |
| levelsfyi | `levelsfyi.histogram` | `levelsfyi-histogram` | `GET /levelsfyi/histogram` | `job_family_slug` (query String required)<br>`location_slug` (query String required) | `ApiKeyAuth` | `LevelsfyiHistogramResponse` |  |
| levelsfyi | `levelsfyi.job_families` | `levelsfyi-job-families` | `GET /levelsfyi/job-families` | none | `ApiKeyAuth` | `LevelsfyiJobFamiliesResponse` |  |
| levelsfyi | `levelsfyi.job_titles` | `levelsfyi-job-titles` | `GET /levelsfyi/job-titles` | none | `ApiKeyAuth` | `LevelsfyiJobTitlesResponse` |  |
| levelsfyi | `levelsfyi.locations` | `levelsfyi-locations` | `GET /levelsfyi/locations` | `slugs` (query String required) | `ApiKeyAuth` | `LevelsfyiLocationsResponse` |  |
| levelsfyi | `levelsfyi.news_stories` | `levelsfyi-news-stories` | `GET /levelsfyi/news-stories` | `limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `LevelsfyiNewsStoriesResponse` |  |
| levelsfyi | `levelsfyi.salaries` | `levelsfyi-salaries` | `GET /levelsfyi/salaries` | `job_family_slug` (query String required)<br>`country_ids` (query String)<br>`currency` (query String)<br>`company_slug` (query String)<br>`focus_tag_slug` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `LevelsfyiSalariesResponse` |  |
| levelsfyi | `levelsfyi.sitemap` | `levelsfyi-sitemap` | `GET /levelsfyi/sitemap` | `url` (query String) | `ApiKeyAuth` | `LevelsfyiSitemapResponse` |  |
| levelsfyi | `levelsfyi.top_companies` | `levelsfyi-top-companies` | `GET /levelsfyi/top-companies` | `job_family_slug` (query String required)<br>`country_id` (query i64 required) | `ApiKeyAuth` | `LevelsfyiTopCompaniesResponse` |  |
