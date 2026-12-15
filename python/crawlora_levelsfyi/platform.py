"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class LevelsFyiClient(CrawloraClient):
    """Synchronous Levels.fyi API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-levelsfyi-python/0.1.0')
        super().__init__(*args, **kwargs)

    def cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    def communities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-communities', params, response_type=response_type, timeout=timeout, headers=headers)

    def community_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-community-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    def community_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-community-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def community_thread(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-community-thread', params, response_type=response_type, timeout=timeout, headers=headers)

    def companies_by_level(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-companies-by-level', params, response_type=response_type, timeout=timeout, headers=headers)

    def company(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-company', params, response_type=response_type, timeout=timeout, headers=headers)

    def company_default_country(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-company-default-country', params, response_type=response_type, timeout=timeout, headers=headers)

    def company_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-company-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def currencies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-currencies', params, response_type=response_type, timeout=timeout, headers=headers)

    def focus_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-focus-tags', params, response_type=response_type, timeout=timeout, headers=headers)

    def histogram(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-histogram', params, response_type=response_type, timeout=timeout, headers=headers)

    def job_families(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-job-families', params, response_type=response_type, timeout=timeout, headers=headers)

    def job_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-job-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    def locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    def news_stories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-news-stories', params, response_type=response_type, timeout=timeout, headers=headers)

    def salaries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-salaries', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemap(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-sitemap', params, response_type=response_type, timeout=timeout, headers=headers)

    def top_companies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('levelsfyi-top-companies', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncLevelsFyiClient(AsyncCrawloraClient):
    """Asynchronous Levels.fyi API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-levelsfyi-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def communities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-communities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def community_comments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-community-comments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def community_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-community-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def community_thread(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-community-thread', params, response_type=response_type, timeout=timeout, headers=headers)

    async def companies_by_level(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-companies-by-level', params, response_type=response_type, timeout=timeout, headers=headers)

    async def company(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-company', params, response_type=response_type, timeout=timeout, headers=headers)

    async def company_default_country(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-company-default-country', params, response_type=response_type, timeout=timeout, headers=headers)

    async def company_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-company-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def currencies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-currencies', params, response_type=response_type, timeout=timeout, headers=headers)

    async def focus_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-focus-tags', params, response_type=response_type, timeout=timeout, headers=headers)

    async def histogram(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-histogram', params, response_type=response_type, timeout=timeout, headers=headers)

    async def job_families(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-job-families', params, response_type=response_type, timeout=timeout, headers=headers)

    async def job_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-job-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    async def locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-locations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news_stories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-news-stories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def salaries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-salaries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemap(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-sitemap', params, response_type=response_type, timeout=timeout, headers=headers)

    async def top_companies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('levelsfyi-top-companies', params, response_type=response_type, timeout=timeout, headers=headers)
