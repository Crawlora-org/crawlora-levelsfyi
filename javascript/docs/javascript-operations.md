# Crawlora Levels.fyi JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `19`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| levelsfyi | `levelsfyi.cities` | `levelsfyi-cities` | `GET /levelsfyi/cities` | `query` (query string required) | `ApiKeyAuth` | `LevelsfyiCitiesResponse` |  |
| levelsfyi | `levelsfyi.communities` | `levelsfyi-communities` | `GET /levelsfyi/communities` | none | `ApiKeyAuth` | `LevelsfyiCommunitiesResponse` |  |
| levelsfyi | `levelsfyi.communityComments` | `levelsfyi-community-comments` | `GET /levelsfyi/community-comments` | `thread_id` (query number required)<br>`order` (query "DESC" \| "ASC")<br>`limit` (query number) | `ApiKeyAuth` | `LevelsfyiCommunityCommentsResponse` |  |
| levelsfyi | `levelsfyi.communityFeed` | `levelsfyi-community-feed` | `GET /levelsfyi/community-feed` | `type` (query "trending" \| "new" \| "relevance" \| "topOfLastMonth" required)<br>`community_id` (query number)<br>`search` (query string)<br>`limit` (query number)<br>`skip_thread_ids` (query Array<number>) | `ApiKeyAuth` | `LevelsfyiCommunityFeedResponse` |  |
| levelsfyi | `levelsfyi.communityThread` | `levelsfyi-community-thread` | `GET /levelsfyi/community-thread` | `id` (query number required) | `ApiKeyAuth` | `LevelsfyiCommunityThreadResponse` |  |
| levelsfyi | `levelsfyi.companiesByLevel` | `levelsfyi-companies-by-level` | `GET /levelsfyi/companies-by-level` | `job_family_slug` (query string) | `ApiKeyAuth` | `LevelsfyiCompaniesByLevelResponse` |  |
| levelsfyi | `levelsfyi.company` | `levelsfyi-company` | `GET /levelsfyi/company` | `slug` (query string required) | `ApiKeyAuth` | `LevelsfyiCompanyResponse` |  |
| levelsfyi | `levelsfyi.companyDefaultCountry` | `levelsfyi-company-default-country` | `GET /levelsfyi/company-default-country` | `slug` (query string required) | `ApiKeyAuth` | `LevelsfyiCompanyDefaultCountryResponse` |  |
| levelsfyi | `levelsfyi.companySearch` | `levelsfyi-company-search` | `GET /levelsfyi/company-search` | `query` (query string required) | `ApiKeyAuth` | `LevelsfyiCompanySearchResponse` |  |
| levelsfyi | `levelsfyi.currencies` | `levelsfyi-currencies` | `GET /levelsfyi/currencies` | none | `ApiKeyAuth` | `LevelsfyiCurrenciesResponse` |  |
| levelsfyi | `levelsfyi.focusTags` | `levelsfyi-focus-tags` | `GET /levelsfyi/focus-tags` | none | `ApiKeyAuth` | `LevelsfyiFocusTagsResponse` |  |
| levelsfyi | `levelsfyi.histogram` | `levelsfyi-histogram` | `GET /levelsfyi/histogram` | `job_family_slug` (query string required)<br>`location_slug` (query string required) | `ApiKeyAuth` | `LevelsfyiHistogramResponse` |  |
| levelsfyi | `levelsfyi.jobFamilies` | `levelsfyi-job-families` | `GET /levelsfyi/job-families` | none | `ApiKeyAuth` | `LevelsfyiJobFamiliesResponse` |  |
| levelsfyi | `levelsfyi.jobTitles` | `levelsfyi-job-titles` | `GET /levelsfyi/job-titles` | none | `ApiKeyAuth` | `LevelsfyiJobTitlesResponse` |  |
| levelsfyi | `levelsfyi.locations` | `levelsfyi-locations` | `GET /levelsfyi/locations` | `slugs` (query string required) | `ApiKeyAuth` | `LevelsfyiLocationsResponse` |  |
| levelsfyi | `levelsfyi.newsStories` | `levelsfyi-news-stories` | `GET /levelsfyi/news-stories` | `limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `LevelsfyiNewsStoriesResponse` |  |
| levelsfyi | `levelsfyi.salaries` | `levelsfyi-salaries` | `GET /levelsfyi/salaries` | `job_family_slug` (query string required)<br>`country_ids` (query string)<br>`currency` (query string)<br>`company_slug` (query string)<br>`focus_tag_slug` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `LevelsfyiSalariesResponse` |  |
| levelsfyi | `levelsfyi.sitemap` | `levelsfyi-sitemap` | `GET /levelsfyi/sitemap` | `url` (query string) | `ApiKeyAuth` | `LevelsfyiSitemapResponse` |  |
| levelsfyi | `levelsfyi.topCompanies` | `levelsfyi-top-companies` | `GET /levelsfyi/top-companies` | `job_family_slug` (query string required)<br>`country_id` (query number required) | `ApiKeyAuth` | `LevelsfyiTopCompaniesResponse` |  |
