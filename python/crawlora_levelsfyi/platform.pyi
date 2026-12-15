from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiTopCompaniesResponseDoc = TypedDict('ModelLevelsfyiTopCompaniesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiTopCompaniesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiTopCompaniesResponse = TypedDict('ModelLevelsfyiTopCompaniesResponse', {
    'companies': NotRequired[list[ModelLevelsfyiTopCompany]],
    'count': NotRequired[int],
    'country_id': NotRequired[int],
    'job_family_slug': NotRequired[str],
}, total=False)

ModelLevelsfyiTopCompany = TypedDict('ModelLevelsfyiTopCompany', {
    'icon': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'total_compensation': NotRequired[float],
}, total=False)

ModelLevelsfyiSitemapResponseDoc = TypedDict('ModelLevelsfyiSitemapResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiSitemapResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiSitemapResponse = TypedDict('ModelLevelsfyiSitemapResponse', {
    'entries': NotRequired[list[ModelLevelsfyiSitemapEntry]],
    'kind': NotRequired[Literal['sitemapindex', 'urlset']],
    'source_url': NotRequired[str],
}, total=False)

ModelLevelsfyiSitemapEntry = TypedDict('ModelLevelsfyiSitemapEntry', {
    'alternate_links': NotRequired[list[ModelLevelsfyiSitemapLink]],
    'change_frequency': NotRequired[str],
    'last_modified': NotRequired[str],
    'priority': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLevelsfyiSitemapLink = TypedDict('ModelLevelsfyiSitemapLink', {
    'href': NotRequired[str],
    'hreflang': NotRequired[str],
    'rel': NotRequired[str],
}, total=False)

ModelLevelsfyiSalarySearchResponseDoc = TypedDict('ModelLevelsfyiSalarySearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiSalarySearchResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiSalarySearchResponse = TypedDict('ModelLevelsfyiSalarySearchResponse', {
    'count': NotRequired[int],
    'hidden': NotRequired[int],
    'rows': NotRequired[list[ModelLevelsfyiSalaryRow]],
    'total': NotRequired[int],
}, total=False)

ModelLevelsfyiSalaryRow = TypedDict('ModelLevelsfyiSalaryRow', {
    'anonymise': NotRequired[bool],
    'base_salary': NotRequired[float],
    'base_salary_currency': NotRequired[str],
    'city_id': NotRequired[int],
    'comp_perspective': NotRequired[Literal['employee', 'offer']],
    'company': NotRequired[str],
    'company_icon': NotRequired[str],
    'company_size': NotRequired[str],
    'company_slug': NotRequired[str],
    'country_id': NotRequired[int],
    'created_at': NotRequired[str],
    'dma_id': NotRequired[int],
    'employment_type': NotRequired[Literal['full_time', 'contract']],
    'focus_tag': NotRequired[str],
    'funding_stage': NotRequired[Literal['pre_seed', 'seed', 'series_a', 'series_b', 'series_c', 'series_d', 'series_e_plus', 'post_ipo']],
    'hidden': NotRequired[bool],
    'is_redacted': NotRequired[bool],
    'job_family': NotRequired[str],
    'job_family_slug': NotRequired[str],
    'level': NotRequired[str],
    'location': NotRequired[str],
    'offer_date': NotRequired[str],
    'offer_date_raw': NotRequired[str],
    'salary_format': NotRequired[Literal['gross']],
    'title': NotRequired[str],
    'total_compensation': NotRequired[float],
    'user_currency': NotRequired[str],
    'user_exchange_rate': NotRequired[float],
    'uuid': NotRequired[str],
    'work_arrangement': NotRequired[Literal['office', 'hybrid', 'remote']],
    'years_at_company': NotRequired[ModelLevelsfyiFlexibleInt],
    'years_at_level': NotRequired[ModelLevelsfyiFlexibleInt],
    'years_of_experience': NotRequired[ModelLevelsfyiFlexibleInt],
}, total=False)

ModelLevelsfyiFlexibleInt = TypedDict('ModelLevelsfyiFlexibleInt', {
    'number': NotRequired[float],
    'text': NotRequired[str],
}, total=False)

ModelLevelsfyiNewsStoriesResponseDoc = TypedDict('ModelLevelsfyiNewsStoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiNewsStoriesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiNewsStoriesResponse = TypedDict('ModelLevelsfyiNewsStoriesResponse', {
    'count': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'page': NotRequired[int],
    'page_count': NotRequired[int],
    'stories': NotRequired[list[ModelLevelsfyiNewsStory]],
    'total': NotRequired[int],
}, total=False)

ModelLevelsfyiNewsStory = TypedDict('ModelLevelsfyiNewsStory', {
    'alias': NotRequired[str],
    'comments_and_replies_count': NotRequired[int],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'hash': NotRequired[str],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'link_preview': NotRequired[dict[str, Any]],
    'post_url': NotRequired[str],
    'posted_at': NotRequired[str],
    'reactions': NotRequired[dict[str, Any]],
    'reactions_total': NotRequired[int],
    'thread': NotRequired[dict[str, Any]],
    'thread_id': NotRequired[int],
    'title': NotRequired[str],
}, total=False)

ModelLevelsfyiLocationsResponseDoc = TypedDict('ModelLevelsfyiLocationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiLocationsResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiLocationsResponse = TypedDict('ModelLevelsfyiLocationsResponse', {
    'count': NotRequired[int],
    'locations': NotRequired[list[ModelLevelsfyiLocation]],
}, total=False)

ModelLevelsfyiLocation = TypedDict('ModelLevelsfyiLocation', {
    'country_code_iso2': NotRequired[str],
    'country_name': NotRequired[str],
    'currency': NotRequired[str],
    'default_salary_interval': NotRequired[str],
    'display_name': NotRequired[str],
    'id': NotRequired[int],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'state': NotRequired[str],
    'state_code': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelLevelsfyiJobTitlesResponseDoc = TypedDict('ModelLevelsfyiJobTitlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiJobTitlesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiJobTitlesResponse = TypedDict('ModelLevelsfyiJobTitlesResponse', {
    'count': NotRequired[int],
    'job_titles': NotRequired[list[ModelLevelsfyiJobTitle]],
}, total=False)

ModelLevelsfyiJobTitle = TypedDict('ModelLevelsfyiJobTitle', {
    'aliases': NotRequired[list[str]],
    'description': NotRequired[str],
    'focus_tag_id': NotRequired[int],
    'id': NotRequired[int],
    'job_family_id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelLevelsfyiJobFamiliesResponseDoc = TypedDict('ModelLevelsfyiJobFamiliesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiJobFamiliesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiJobFamiliesResponse = TypedDict('ModelLevelsfyiJobFamiliesResponse', {
    'count': NotRequired[int],
    'job_families': NotRequired[list[ModelLevelsfyiJobFamily]],
}, total=False)

ModelLevelsfyiJobFamily = TypedDict('ModelLevelsfyiJobFamily', {
    'aliases': NotRequired[list[str]],
    'category': NotRequired[str],
    'description': NotRequired[str],
    'icon': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelLevelsfyiHistogramResponseDoc = TypedDict('ModelLevelsfyiHistogramResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiHistogramResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiHistogramResponse = TypedDict('ModelLevelsfyiHistogramResponse', {
    'base_salary': NotRequired[ModelLevelsfyiHistogramBand],
    'bonus': NotRequired[ModelLevelsfyiHistogramBand],
    'bucket_counts': NotRequired[list[int]],
    'count': NotRequired[int],
    'job_family': NotRequired[str],
    'location_slug': NotRequired[str],
    'stock_grant': NotRequired[ModelLevelsfyiHistogramBand],
    'total_compensation': NotRequired[ModelLevelsfyiHistogramBand],
}, total=False)

ModelLevelsfyiHistogramBand = TypedDict('ModelLevelsfyiHistogramBand', {
    'p1': NotRequired[float],
    'p10': NotRequired[float],
    'p25': NotRequired[float],
    'p50': NotRequired[float],
    'p75': NotRequired[float],
    'p90': NotRequired[float],
    'p95': NotRequired[float],
    'p99': NotRequired[float],
}, total=False)

ModelLevelsfyiFocusTagsResponseDoc = TypedDict('ModelLevelsfyiFocusTagsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiFocusTagsResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiFocusTagsResponse = TypedDict('ModelLevelsfyiFocusTagsResponse', {
    'count': NotRequired[int],
    'focus_tags': NotRequired[list[ModelLevelsfyiFocusTag]],
}, total=False)

ModelLevelsfyiFocusTag = TypedDict('ModelLevelsfyiFocusTag', {
    'aliases': NotRequired[list[str]],
    'description': NotRequired[str],
    'display_value': NotRequired[str],
    'id': NotRequired[int],
    'job_family': NotRequired[str],
    'job_role_id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelLevelsfyiCurrenciesResponseDoc = TypedDict('ModelLevelsfyiCurrenciesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCurrenciesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCurrenciesResponse = TypedDict('ModelLevelsfyiCurrenciesResponse', {
    'count': NotRequired[int],
    'currencies': NotRequired[list[ModelLevelsfyiCurrency]],
}, total=False)

ModelLevelsfyiCurrency = TypedDict('ModelLevelsfyiCurrency', {
    'code': NotRequired[str],
    'country_slugs': NotRequired[list[str]],
    'iso': NotRequired[int],
    'name': NotRequired[str],
    'rate': NotRequired[float],
    'symbol': NotRequired[str],
}, total=False)

ModelLevelsfyiCompanySearchResponseDoc = TypedDict('ModelLevelsfyiCompanySearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCompanySearchResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCompanySearchResponse = TypedDict('ModelLevelsfyiCompanySearchResponse', {
    'companies': NotRequired[list[ModelLevelsfyiCompanyMatch]],
    'count': NotRequired[int],
    'query': NotRequired[str],
}, total=False)

ModelLevelsfyiCompanyMatch = TypedDict('ModelLevelsfyiCompanyMatch', {
    'icon': NotRequired[str],
    'name': NotRequired[str],
    'order': NotRequired[int],
    'parent': NotRequired[str],
    'slug': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelLevelsfyiCompanyDefaultCountryResponseDoc = TypedDict('ModelLevelsfyiCompanyDefaultCountryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCompanyDefaultCountry],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCompanyDefaultCountry = TypedDict('ModelLevelsfyiCompanyDefaultCountry', {
    'company_slug': NotRequired[str],
    'country_id': NotRequired[int],
    'country_name': NotRequired[str],
    'country_slug': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

ModelLevelsfyiCompanyResponseDoc = TypedDict('ModelLevelsfyiCompanyResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCompanyProfile],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCompanyProfile = TypedDict('ModelLevelsfyiCompanyProfile', {
    'aliases': NotRequired[str],
    'benefits_page': NotRequired[str],
    'career_page': NotRequired[str],
    'color': NotRequired[ModelLevelsfyiColor],
    'company_type': NotRequired[Literal['public', 'private', 'government']],
    'cover_image': NotRequired[str],
    'crunchbase': NotRequired[str],
    'description': NotRequired[str],
    'employee_count': NotRequired[int],
    'employee_count_range': NotRequired[str],
    'estimated_annual_revenue': NotRequired[str],
    'estimated_valuation': NotRequired[str],
    'front_loaded_vesting': NotRequired[bool],
    'funding_stage': NotRequired[Literal['pre_seed', 'seed', 'series_a', 'series_b', 'series_c', 'series_d', 'series_e_plus', 'post_ipo']],
    'general_levels': NotRequired[str],
    'headquarters_address': NotRequired[str],
    'headquarters_city': NotRequired[str],
    'headquarters_latitude': NotRequired[float],
    'headquarters_longitude': NotRequired[float],
    'headquarters_state': NotRequired[str],
    'headquarters_state_code': NotRequired[str],
    'icon': NotRequired[str],
    'icon_large': NotRequired[str],
    'id': NotRequired[int],
    'industry': NotRequired[str],
    'linkedin': NotRequired[str],
    'name': NotRequired[str],
    'parent_id': NotRequired[int],
    'pay_schedule': NotRequired[Literal['Weekly', 'Bi-Weekly', 'Semi-monthly', 'Monthly']],
    'related_companies': NotRequired[list[ModelLevelsfyiRelatedCompany]],
    'slug': NotRequired[str],
    'tags': NotRequired[list[str]],
    'ticker': NotRequired[str],
    'twitter': NotRequired[str],
    'vesting_detail': NotRequired[str],
    'vesting_schedule': NotRequired[str],
    'vesting_type': NotRequired[Literal['RSU', 'Options']],
    'website': NotRequired[str],
    'year_founded': NotRequired[int],
}, total=False)

ModelLevelsfyiRelatedCompany = TypedDict('ModelLevelsfyiRelatedCompany', {
    'icon': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelLevelsfyiColor = TypedDict('ModelLevelsfyiColor', {
    'blue': NotRequired[int],
    'green': NotRequired[int],
    'red': NotRequired[int],
}, total=False)

ModelLevelsfyiCompaniesByLevelResponseDoc = TypedDict('ModelLevelsfyiCompaniesByLevelResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCompaniesByLevelResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCompaniesByLevelResponse = TypedDict('ModelLevelsfyiCompaniesByLevelResponse', {
    'count': NotRequired[int],
    'job_families': NotRequired[list[ModelLevelsfyiCompaniesByLevelFamily]],
    'job_family_slug': NotRequired[str],
}, total=False)

ModelLevelsfyiCompaniesByLevelFamily = TypedDict('ModelLevelsfyiCompaniesByLevelFamily', {
    'companies': NotRequired[list[str]],
    'count': NotRequired[int],
    'job_family': NotRequired[str],
}, total=False)

ModelLevelsfyiCommunityThreadResponseDoc = TypedDict('ModelLevelsfyiCommunityThreadResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCommunityThread],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCommunityThread = TypedDict('ModelLevelsfyiCommunityThread', {
    'alias': NotRequired[str],
    'body': NotRequired[str],
    'by_admin': NotRequired[bool],
    'by_mentor': NotRequired[bool],
    'comments': NotRequired[list[ModelLevelsfyiCommunityComment]],
    'comments_and_replies_count': NotRequired[int],
    'comments_count': NotRequired[int],
    'community': NotRequired[ModelLevelsfyiCommunity],
    'community_pin_end_date': NotRequired[str],
    'complaint': NotRequired[bool],
    'created_at': NotRequired[str],
    'files': NotRequired[dict[str, Any]],
    'hash': NotRequired[str],
    'hash_tags': NotRequired[dict[str, Any]],
    'hidden': NotRequired[bool],
    'id': NotRequired[int],
    'identity': NotRequired[ModelLevelsfyiCommunityIdentity],
    'is_my': NotRequired[bool],
    'link_preview': NotRequired[dict[str, Any]],
    'news_story': NotRequired[dict[str, Any]],
    'offers': NotRequired[dict[str, Any]],
    'pin_end_date': NotRequired[str],
    'poll': NotRequired[dict[str, Any]],
    'publish_at': NotRequired[str],
    'reaction': NotRequired[dict[str, Any]],
    'reactions': NotRequired[dict[str, Any]],
    'reactions_total': NotRequired[int],
    'salary_id': NotRequired[dict[str, Any]],
    'scores': NotRequired[ModelLevelsfyiCommunityScores],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[Literal['post', 'offerReview']],
    'views': NotRequired[int],
}, total=False)

ModelLevelsfyiCommunityScores = TypedDict('ModelLevelsfyiCommunityScores', {
    'post_score': NotRequired[float],
    'time_decay': NotRequired[float],
    'total_score': NotRequired[float],
}, total=False)

ModelLevelsfyiCommunityIdentity = TypedDict('ModelLevelsfyiCommunityIdentity', {
    'company': NotRequired[str],
    'company_icon_url': NotRequired[str],
    'is_verified': NotRequired[bool],
    'job_family': NotRequired[str],
    'major': NotRequired[str],
    'name': NotRequired[str],
    'university': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLevelsfyiCommunity = TypedDict('ModelLevelsfyiCommunity', {
    'alias': NotRequired[str],
    'background_image_id': NotRequired[int],
    'company': NotRequired[dict[str, Any]],
    'company_id': NotRequired[int],
    'description': NotRequired[str],
    'hash': NotRequired[str],
    'id': NotRequired[int],
    'image_id': NotRequired[int],
    'is_default': NotRequired[bool],
    'is_private': NotRequired[bool],
    'members_total': NotRequired[int],
    'name': NotRequired[str],
    'parent_community_id': NotRequired[int],
    'type': NotRequired[Literal['general', 'role']],
}, total=False)

ModelLevelsfyiCommunityComment = TypedDict('ModelLevelsfyiCommunityComment', {
    'body': NotRequired[str],
    'by_admin': NotRequired[bool],
    'by_mentor': NotRequired[bool],
    'can_edit': NotRequired[bool],
    'comments': NotRequired[list[ModelLevelsfyiCommunityComment]],
    'complaint': NotRequired[bool],
    'complaints': NotRequired[dict[str, Any]],
    'created_at': NotRequired[str],
    'edited_at': NotRequired[str],
    'id': NotRequired[int],
    'identity': NotRequired[ModelLevelsfyiCommunityIdentity],
    'is_author': NotRequired[bool],
    'is_deleted': NotRequired[bool],
    'is_my': NotRequired[bool],
    'parent_comment_id': NotRequired[int],
    'reaction': NotRequired[dict[str, Any]],
    'reactions': NotRequired[int],
    'reactions_items': NotRequired[dict[str, Any]],
    'replies_count': NotRequired[int],
    'user_id': NotRequired[int],
}, total=False)

ModelLevelsfyiCommunityFeedResponseDoc = TypedDict('ModelLevelsfyiCommunityFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCommunityFeedResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCommunityFeedResponse = TypedDict('ModelLevelsfyiCommunityFeedResponse', {
    'community_id': NotRequired[int],
    'count': NotRequired[int],
    'page': NotRequired[int],
    'page_count': NotRequired[int],
    'search': NotRequired[str],
    'skip_thread_ids': NotRequired[list[int]],
    'threads': NotRequired[list[ModelLevelsfyiCommunityThread]],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelLevelsfyiCommunityCommentsResponseDoc = TypedDict('ModelLevelsfyiCommunityCommentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCommunityCommentsResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCommunityCommentsResponse = TypedDict('ModelLevelsfyiCommunityCommentsResponse', {
    'comments': NotRequired[list[ModelLevelsfyiCommunityComment]],
    'comments_count': NotRequired[int],
    'count': NotRequired[int],
    'limit': NotRequired[int],
    'order': NotRequired[Literal['DESC', 'ASC']],
    'thread_id': NotRequired[int],
}, total=False)

ModelLevelsfyiCommunitiesResponseDoc = TypedDict('ModelLevelsfyiCommunitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCommunitiesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCommunitiesResponse = TypedDict('ModelLevelsfyiCommunitiesResponse', {
    'communities': NotRequired[list[ModelLevelsfyiCommunity]],
    'count': NotRequired[int],
}, total=False)

ModelLevelsfyiCitiesResponseDoc = TypedDict('ModelLevelsfyiCitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLevelsfyiCitiesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelLevelsfyiCitiesResponse = TypedDict('ModelLevelsfyiCitiesResponse', {
    'cities': NotRequired[list[ModelLevelsfyiCity]],
    'count': NotRequired[int],
    'query': NotRequired[str],
}, total=False)

ModelLevelsfyiCity = TypedDict('ModelLevelsfyiCity', {
    'country_flag': NotRequired[str],
    'country_id': NotRequired[str],
    'dma_id': NotRequired[str],
    'dma_name': NotRequired[str],
    'id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
}, total=False)

LevelsfyiCitiesResponse = ModelLevelsfyiCitiesResponseDoc
LevelsfyiCitiesParams = TypedDict('LevelsfyiCitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

LevelsfyiCommunitiesResponse = ModelLevelsfyiCommunitiesResponseDoc
LevelsfyiCommunitiesParams = TypedDict('LevelsfyiCommunitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LevelsfyiCommunityCommentsResponse = ModelLevelsfyiCommunityCommentsResponseDoc
LevelsfyiCommunityCommentsParams = TypedDict('LevelsfyiCommunityCommentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'thread_id': Required[int],
    'order': NotRequired[Literal['DESC', 'ASC']],
    'limit': NotRequired[int],
}, total=False)

LevelsfyiCommunityFeedResponse = ModelLevelsfyiCommunityFeedResponseDoc
LevelsfyiCommunityFeedParams = TypedDict('LevelsfyiCommunityFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['trending', 'new', 'relevance', 'topOfLastMonth']],
    'community_id': NotRequired[int],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'skip_thread_ids': NotRequired[list[int]],
}, total=False)

LevelsfyiCommunityThreadResponse = ModelLevelsfyiCommunityThreadResponseDoc
LevelsfyiCommunityThreadParams = TypedDict('LevelsfyiCommunityThreadParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

LevelsfyiCompaniesByLevelResponse = ModelLevelsfyiCompaniesByLevelResponseDoc
LevelsfyiCompaniesByLevelParams = TypedDict('LevelsfyiCompaniesByLevelParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'job_family_slug': NotRequired[str],
}, total=False)

LevelsfyiCompanyResponse = ModelLevelsfyiCompanyResponseDoc
LevelsfyiCompanyParams = TypedDict('LevelsfyiCompanyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

LevelsfyiCompanyDefaultCountryResponse = ModelLevelsfyiCompanyDefaultCountryResponseDoc
LevelsfyiCompanyDefaultCountryParams = TypedDict('LevelsfyiCompanyDefaultCountryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

LevelsfyiCompanySearchResponse = ModelLevelsfyiCompanySearchResponseDoc
LevelsfyiCompanySearchParams = TypedDict('LevelsfyiCompanySearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

LevelsfyiCurrenciesResponse = ModelLevelsfyiCurrenciesResponseDoc
LevelsfyiCurrenciesParams = TypedDict('LevelsfyiCurrenciesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LevelsfyiFocusTagsResponse = ModelLevelsfyiFocusTagsResponseDoc
LevelsfyiFocusTagsParams = TypedDict('LevelsfyiFocusTagsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LevelsfyiHistogramResponse = ModelLevelsfyiHistogramResponseDoc
LevelsfyiHistogramParams = TypedDict('LevelsfyiHistogramParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'job_family_slug': Required[str],
    'location_slug': Required[str],
}, total=False)

LevelsfyiJobFamiliesResponse = ModelLevelsfyiJobFamiliesResponseDoc
LevelsfyiJobFamiliesParams = TypedDict('LevelsfyiJobFamiliesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LevelsfyiJobTitlesResponse = ModelLevelsfyiJobTitlesResponseDoc
LevelsfyiJobTitlesParams = TypedDict('LevelsfyiJobTitlesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LevelsfyiLocationsResponse = ModelLevelsfyiLocationsResponseDoc
LevelsfyiLocationsParams = TypedDict('LevelsfyiLocationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slugs': Required[str],
}, total=False)

LevelsfyiNewsStoriesResponse = ModelLevelsfyiNewsStoriesResponseDoc
LevelsfyiNewsStoriesParams = TypedDict('LevelsfyiNewsStoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

LevelsfyiSalariesResponse = ModelLevelsfyiSalarySearchResponseDoc
LevelsfyiSalariesParams = TypedDict('LevelsfyiSalariesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'job_family_slug': Required[str],
    'country_ids': NotRequired[str],
    'currency': NotRequired[str],
    'company_slug': NotRequired[str],
    'focus_tag_slug': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LevelsfyiSitemapResponse = ModelLevelsfyiSitemapResponseDoc
LevelsfyiSitemapParams = TypedDict('LevelsfyiSitemapParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': NotRequired[str],
}, total=False)

LevelsfyiTopCompaniesResponse = ModelLevelsfyiTopCompaniesResponseDoc
LevelsfyiTopCompaniesParams = TypedDict('LevelsfyiTopCompaniesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'job_family_slug': Required[str],
    'country_id': Required[int],
}, total=False)

class LevelsfyiGroup:
    @overload
    def cities(self, **params: Unpack[LevelsfyiCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[LevelsfyiCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[LevelsfyiCitiesDefaultParams]) -> LevelsfyiCitiesResponse: ...
    @overload
    def communities(self, **params: Unpack[LevelsfyiCommunitiesStreamParams]) -> BinaryIO: ...
    @overload
    def communities(self, **params: Unpack[LevelsfyiCommunitiesTextResponseParams]) -> str: ...
    @overload
    def communities(self, **params: Unpack[LevelsfyiCommunitiesDefaultParams]) -> LevelsfyiCommunitiesResponse: ...
    @overload
    def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsTextResponseParams]) -> str: ...
    @overload
    def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsDefaultParams]) -> LevelsfyiCommunityCommentsResponse: ...
    @overload
    def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedStreamParams]) -> BinaryIO: ...
    @overload
    def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedTextResponseParams]) -> str: ...
    @overload
    def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedDefaultParams]) -> LevelsfyiCommunityFeedResponse: ...
    @overload
    def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadStreamParams]) -> BinaryIO: ...
    @overload
    def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadTextResponseParams]) -> str: ...
    @overload
    def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadDefaultParams]) -> LevelsfyiCommunityThreadResponse: ...
    @overload
    def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelStreamParams]) -> BinaryIO: ...
    @overload
    def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelTextResponseParams]) -> str: ...
    @overload
    def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelDefaultParams]) -> LevelsfyiCompaniesByLevelResponse: ...
    @overload
    def company(self, **params: Unpack[LevelsfyiCompanyStreamParams]) -> BinaryIO: ...
    @overload
    def company(self, **params: Unpack[LevelsfyiCompanyTextResponseParams]) -> str: ...
    @overload
    def company(self, **params: Unpack[LevelsfyiCompanyDefaultParams]) -> LevelsfyiCompanyResponse: ...
    @overload
    def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryStreamParams]) -> BinaryIO: ...
    @overload
    def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryTextResponseParams]) -> str: ...
    @overload
    def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryDefaultParams]) -> LevelsfyiCompanyDefaultCountryResponse: ...
    @overload
    def company_search(self, **params: Unpack[LevelsfyiCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    def company_search(self, **params: Unpack[LevelsfyiCompanySearchTextResponseParams]) -> str: ...
    @overload
    def company_search(self, **params: Unpack[LevelsfyiCompanySearchDefaultParams]) -> LevelsfyiCompanySearchResponse: ...
    @overload
    def currencies(self, **params: Unpack[LevelsfyiCurrenciesStreamParams]) -> BinaryIO: ...
    @overload
    def currencies(self, **params: Unpack[LevelsfyiCurrenciesTextResponseParams]) -> str: ...
    @overload
    def currencies(self, **params: Unpack[LevelsfyiCurrenciesDefaultParams]) -> LevelsfyiCurrenciesResponse: ...
    @overload
    def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsStreamParams]) -> BinaryIO: ...
    @overload
    def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsTextResponseParams]) -> str: ...
    @overload
    def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsDefaultParams]) -> LevelsfyiFocusTagsResponse: ...
    @overload
    def histogram(self, **params: Unpack[LevelsfyiHistogramStreamParams]) -> BinaryIO: ...
    @overload
    def histogram(self, **params: Unpack[LevelsfyiHistogramTextResponseParams]) -> str: ...
    @overload
    def histogram(self, **params: Unpack[LevelsfyiHistogramDefaultParams]) -> LevelsfyiHistogramResponse: ...
    @overload
    def job_families(self, **params: Unpack[LevelsfyiJobFamiliesStreamParams]) -> BinaryIO: ...
    @overload
    def job_families(self, **params: Unpack[LevelsfyiJobFamiliesTextResponseParams]) -> str: ...
    @overload
    def job_families(self, **params: Unpack[LevelsfyiJobFamiliesDefaultParams]) -> LevelsfyiJobFamiliesResponse: ...
    @overload
    def job_titles(self, **params: Unpack[LevelsfyiJobTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def job_titles(self, **params: Unpack[LevelsfyiJobTitlesTextResponseParams]) -> str: ...
    @overload
    def job_titles(self, **params: Unpack[LevelsfyiJobTitlesDefaultParams]) -> LevelsfyiJobTitlesResponse: ...
    @overload
    def locations(self, **params: Unpack[LevelsfyiLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def locations(self, **params: Unpack[LevelsfyiLocationsTextResponseParams]) -> str: ...
    @overload
    def locations(self, **params: Unpack[LevelsfyiLocationsDefaultParams]) -> LevelsfyiLocationsResponse: ...
    @overload
    def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesStreamParams]) -> BinaryIO: ...
    @overload
    def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesTextResponseParams]) -> str: ...
    @overload
    def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesDefaultParams]) -> LevelsfyiNewsStoriesResponse: ...
    @overload
    def salaries(self, **params: Unpack[LevelsfyiSalariesStreamParams]) -> BinaryIO: ...
    @overload
    def salaries(self, **params: Unpack[LevelsfyiSalariesTextResponseParams]) -> str: ...
    @overload
    def salaries(self, **params: Unpack[LevelsfyiSalariesDefaultParams]) -> LevelsfyiSalariesResponse: ...
    @overload
    def sitemap(self, **params: Unpack[LevelsfyiSitemapStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap(self, **params: Unpack[LevelsfyiSitemapTextResponseParams]) -> str: ...
    @overload
    def sitemap(self, **params: Unpack[LevelsfyiSitemapDefaultParams]) -> LevelsfyiSitemapResponse: ...
    @overload
    def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesStreamParams]) -> BinaryIO: ...
    @overload
    def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesTextResponseParams]) -> str: ...
    @overload
    def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesDefaultParams]) -> LevelsfyiTopCompaniesResponse: ...

OperationId = Literal[
    'levelsfyi-cities',
    'levelsfyi-communities',
    'levelsfyi-community-comments',
    'levelsfyi-community-feed',
    'levelsfyi-community-thread',
    'levelsfyi-companies-by-level',
    'levelsfyi-company',
    'levelsfyi-company-default-country',
    'levelsfyi-company-search',
    'levelsfyi-currencies',
    'levelsfyi-focus-tags',
    'levelsfyi-histogram',
    'levelsfyi-job-families',
    'levelsfyi-job-titles',
    'levelsfyi-locations',
    'levelsfyi-news-stories',
    'levelsfyi-salaries',
    'levelsfyi-sitemap',
    'levelsfyi-top-companies',
]

class CrawloraClient:
    levelsfyi: LevelsfyiGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-cities'],
        params: LevelsfyiCitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-communities'],
        params: LevelsfyiCommunitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCommunitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-community-comments'],
        params: LevelsfyiCommunityCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCommunityCommentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-community-feed'],
        params: LevelsfyiCommunityFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCommunityFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-community-thread'],
        params: LevelsfyiCommunityThreadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCommunityThreadResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-companies-by-level'],
        params: LevelsfyiCompaniesByLevelParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCompaniesByLevelResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-company'],
        params: LevelsfyiCompanyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCompanyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-company-default-country'],
        params: LevelsfyiCompanyDefaultCountryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCompanyDefaultCountryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-company-search'],
        params: LevelsfyiCompanySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCompanySearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-currencies'],
        params: LevelsfyiCurrenciesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCurrenciesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-focus-tags'],
        params: LevelsfyiFocusTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiFocusTagsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-histogram'],
        params: LevelsfyiHistogramParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiHistogramResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-job-families'],
        params: LevelsfyiJobFamiliesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiJobFamiliesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-job-titles'],
        params: LevelsfyiJobTitlesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiJobTitlesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-locations'],
        params: LevelsfyiLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiLocationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-news-stories'],
        params: LevelsfyiNewsStoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiNewsStoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-salaries'],
        params: LevelsfyiSalariesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiSalariesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-sitemap'],
        params: LevelsfyiSitemapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiSitemapResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['levelsfyi-top-companies'],
        params: LevelsfyiTopCompaniesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiTopCompaniesResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-cities'],
        params: LevelsfyiCitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-communities'],
        params: LevelsfyiCommunitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCommunitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-community-comments'],
        params: LevelsfyiCommunityCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCommunityCommentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-community-feed'],
        params: LevelsfyiCommunityFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCommunityFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-community-thread'],
        params: LevelsfyiCommunityThreadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCommunityThreadResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-companies-by-level'],
        params: LevelsfyiCompaniesByLevelParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCompaniesByLevelResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-company'],
        params: LevelsfyiCompanyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCompanyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-company-default-country'],
        params: LevelsfyiCompanyDefaultCountryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCompanyDefaultCountryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-company-search'],
        params: LevelsfyiCompanySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCompanySearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-currencies'],
        params: LevelsfyiCurrenciesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiCurrenciesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-focus-tags'],
        params: LevelsfyiFocusTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiFocusTagsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-histogram'],
        params: LevelsfyiHistogramParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiHistogramResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-job-families'],
        params: LevelsfyiJobFamiliesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiJobFamiliesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-job-titles'],
        params: LevelsfyiJobTitlesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiJobTitlesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-locations'],
        params: LevelsfyiLocationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiLocationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-news-stories'],
        params: LevelsfyiNewsStoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiNewsStoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-salaries'],
        params: LevelsfyiSalariesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiSalariesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-sitemap'],
        params: LevelsfyiSitemapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiSitemapResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['levelsfyi-top-companies'],
        params: LevelsfyiTopCompaniesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LevelsfyiTopCompaniesResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class LevelsFyiClient(CrawloraClient):
    def __enter__(self) -> LevelsFyiClient: ...
    @overload
    def cities(self, **params: Unpack[LevelsfyiCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[LevelsfyiCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[LevelsfyiCitiesDefaultParams]) -> LevelsfyiCitiesResponse: ...
    @overload
    def communities(self, **params: Unpack[LevelsfyiCommunitiesStreamParams]) -> BinaryIO: ...
    @overload
    def communities(self, **params: Unpack[LevelsfyiCommunitiesTextResponseParams]) -> str: ...
    @overload
    def communities(self, **params: Unpack[LevelsfyiCommunitiesDefaultParams]) -> LevelsfyiCommunitiesResponse: ...
    @overload
    def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsTextResponseParams]) -> str: ...
    @overload
    def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsDefaultParams]) -> LevelsfyiCommunityCommentsResponse: ...
    @overload
    def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedStreamParams]) -> BinaryIO: ...
    @overload
    def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedTextResponseParams]) -> str: ...
    @overload
    def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedDefaultParams]) -> LevelsfyiCommunityFeedResponse: ...
    @overload
    def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadStreamParams]) -> BinaryIO: ...
    @overload
    def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadTextResponseParams]) -> str: ...
    @overload
    def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadDefaultParams]) -> LevelsfyiCommunityThreadResponse: ...
    @overload
    def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelStreamParams]) -> BinaryIO: ...
    @overload
    def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelTextResponseParams]) -> str: ...
    @overload
    def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelDefaultParams]) -> LevelsfyiCompaniesByLevelResponse: ...
    @overload
    def company(self, **params: Unpack[LevelsfyiCompanyStreamParams]) -> BinaryIO: ...
    @overload
    def company(self, **params: Unpack[LevelsfyiCompanyTextResponseParams]) -> str: ...
    @overload
    def company(self, **params: Unpack[LevelsfyiCompanyDefaultParams]) -> LevelsfyiCompanyResponse: ...
    @overload
    def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryStreamParams]) -> BinaryIO: ...
    @overload
    def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryTextResponseParams]) -> str: ...
    @overload
    def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryDefaultParams]) -> LevelsfyiCompanyDefaultCountryResponse: ...
    @overload
    def company_search(self, **params: Unpack[LevelsfyiCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    def company_search(self, **params: Unpack[LevelsfyiCompanySearchTextResponseParams]) -> str: ...
    @overload
    def company_search(self, **params: Unpack[LevelsfyiCompanySearchDefaultParams]) -> LevelsfyiCompanySearchResponse: ...
    @overload
    def currencies(self, **params: Unpack[LevelsfyiCurrenciesStreamParams]) -> BinaryIO: ...
    @overload
    def currencies(self, **params: Unpack[LevelsfyiCurrenciesTextResponseParams]) -> str: ...
    @overload
    def currencies(self, **params: Unpack[LevelsfyiCurrenciesDefaultParams]) -> LevelsfyiCurrenciesResponse: ...
    @overload
    def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsStreamParams]) -> BinaryIO: ...
    @overload
    def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsTextResponseParams]) -> str: ...
    @overload
    def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsDefaultParams]) -> LevelsfyiFocusTagsResponse: ...
    @overload
    def histogram(self, **params: Unpack[LevelsfyiHistogramStreamParams]) -> BinaryIO: ...
    @overload
    def histogram(self, **params: Unpack[LevelsfyiHistogramTextResponseParams]) -> str: ...
    @overload
    def histogram(self, **params: Unpack[LevelsfyiHistogramDefaultParams]) -> LevelsfyiHistogramResponse: ...
    @overload
    def job_families(self, **params: Unpack[LevelsfyiJobFamiliesStreamParams]) -> BinaryIO: ...
    @overload
    def job_families(self, **params: Unpack[LevelsfyiJobFamiliesTextResponseParams]) -> str: ...
    @overload
    def job_families(self, **params: Unpack[LevelsfyiJobFamiliesDefaultParams]) -> LevelsfyiJobFamiliesResponse: ...
    @overload
    def job_titles(self, **params: Unpack[LevelsfyiJobTitlesStreamParams]) -> BinaryIO: ...
    @overload
    def job_titles(self, **params: Unpack[LevelsfyiJobTitlesTextResponseParams]) -> str: ...
    @overload
    def job_titles(self, **params: Unpack[LevelsfyiJobTitlesDefaultParams]) -> LevelsfyiJobTitlesResponse: ...
    @overload
    def locations(self, **params: Unpack[LevelsfyiLocationsStreamParams]) -> BinaryIO: ...
    @overload
    def locations(self, **params: Unpack[LevelsfyiLocationsTextResponseParams]) -> str: ...
    @overload
    def locations(self, **params: Unpack[LevelsfyiLocationsDefaultParams]) -> LevelsfyiLocationsResponse: ...
    @overload
    def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesStreamParams]) -> BinaryIO: ...
    @overload
    def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesTextResponseParams]) -> str: ...
    @overload
    def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesDefaultParams]) -> LevelsfyiNewsStoriesResponse: ...
    @overload
    def salaries(self, **params: Unpack[LevelsfyiSalariesStreamParams]) -> BinaryIO: ...
    @overload
    def salaries(self, **params: Unpack[LevelsfyiSalariesTextResponseParams]) -> str: ...
    @overload
    def salaries(self, **params: Unpack[LevelsfyiSalariesDefaultParams]) -> LevelsfyiSalariesResponse: ...
    @overload
    def sitemap(self, **params: Unpack[LevelsfyiSitemapStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap(self, **params: Unpack[LevelsfyiSitemapTextResponseParams]) -> str: ...
    @overload
    def sitemap(self, **params: Unpack[LevelsfyiSitemapDefaultParams]) -> LevelsfyiSitemapResponse: ...
    @overload
    def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesStreamParams]) -> BinaryIO: ...
    @overload
    def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesTextResponseParams]) -> str: ...
    @overload
    def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesDefaultParams]) -> LevelsfyiTopCompaniesResponse: ...

class AsyncLevelsFyiClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncLevelsFyiClient: ...
    levelsfyi: _AsyncLevelsfyiGroup
    @overload
    async def cities(self, **params: Unpack[LevelsfyiCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[LevelsfyiCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[LevelsfyiCitiesDefaultParams]) -> LevelsfyiCitiesResponse: ...
    @overload
    async def communities(self, **params: Unpack[LevelsfyiCommunitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def communities(self, **params: Unpack[LevelsfyiCommunitiesTextResponseParams]) -> str: ...
    @overload
    async def communities(self, **params: Unpack[LevelsfyiCommunitiesDefaultParams]) -> LevelsfyiCommunitiesResponse: ...
    @overload
    async def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsTextResponseParams]) -> str: ...
    @overload
    async def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsDefaultParams]) -> LevelsfyiCommunityCommentsResponse: ...
    @overload
    async def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedTextResponseParams]) -> str: ...
    @overload
    async def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedDefaultParams]) -> LevelsfyiCommunityFeedResponse: ...
    @overload
    async def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadStreamParams]) -> BinaryIO: ...
    @overload
    async def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadTextResponseParams]) -> str: ...
    @overload
    async def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadDefaultParams]) -> LevelsfyiCommunityThreadResponse: ...
    @overload
    async def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelStreamParams]) -> BinaryIO: ...
    @overload
    async def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelTextResponseParams]) -> str: ...
    @overload
    async def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelDefaultParams]) -> LevelsfyiCompaniesByLevelResponse: ...
    @overload
    async def company(self, **params: Unpack[LevelsfyiCompanyStreamParams]) -> BinaryIO: ...
    @overload
    async def company(self, **params: Unpack[LevelsfyiCompanyTextResponseParams]) -> str: ...
    @overload
    async def company(self, **params: Unpack[LevelsfyiCompanyDefaultParams]) -> LevelsfyiCompanyResponse: ...
    @overload
    async def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryStreamParams]) -> BinaryIO: ...
    @overload
    async def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryTextResponseParams]) -> str: ...
    @overload
    async def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryDefaultParams]) -> LevelsfyiCompanyDefaultCountryResponse: ...
    @overload
    async def company_search(self, **params: Unpack[LevelsfyiCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def company_search(self, **params: Unpack[LevelsfyiCompanySearchTextResponseParams]) -> str: ...
    @overload
    async def company_search(self, **params: Unpack[LevelsfyiCompanySearchDefaultParams]) -> LevelsfyiCompanySearchResponse: ...
    @overload
    async def currencies(self, **params: Unpack[LevelsfyiCurrenciesStreamParams]) -> BinaryIO: ...
    @overload
    async def currencies(self, **params: Unpack[LevelsfyiCurrenciesTextResponseParams]) -> str: ...
    @overload
    async def currencies(self, **params: Unpack[LevelsfyiCurrenciesDefaultParams]) -> LevelsfyiCurrenciesResponse: ...
    @overload
    async def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsTextResponseParams]) -> str: ...
    @overload
    async def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsDefaultParams]) -> LevelsfyiFocusTagsResponse: ...
    @overload
    async def histogram(self, **params: Unpack[LevelsfyiHistogramStreamParams]) -> BinaryIO: ...
    @overload
    async def histogram(self, **params: Unpack[LevelsfyiHistogramTextResponseParams]) -> str: ...
    @overload
    async def histogram(self, **params: Unpack[LevelsfyiHistogramDefaultParams]) -> LevelsfyiHistogramResponse: ...
    @overload
    async def job_families(self, **params: Unpack[LevelsfyiJobFamiliesStreamParams]) -> BinaryIO: ...
    @overload
    async def job_families(self, **params: Unpack[LevelsfyiJobFamiliesTextResponseParams]) -> str: ...
    @overload
    async def job_families(self, **params: Unpack[LevelsfyiJobFamiliesDefaultParams]) -> LevelsfyiJobFamiliesResponse: ...
    @overload
    async def job_titles(self, **params: Unpack[LevelsfyiJobTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def job_titles(self, **params: Unpack[LevelsfyiJobTitlesTextResponseParams]) -> str: ...
    @overload
    async def job_titles(self, **params: Unpack[LevelsfyiJobTitlesDefaultParams]) -> LevelsfyiJobTitlesResponse: ...
    @overload
    async def locations(self, **params: Unpack[LevelsfyiLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def locations(self, **params: Unpack[LevelsfyiLocationsTextResponseParams]) -> str: ...
    @overload
    async def locations(self, **params: Unpack[LevelsfyiLocationsDefaultParams]) -> LevelsfyiLocationsResponse: ...
    @overload
    async def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesTextResponseParams]) -> str: ...
    @overload
    async def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesDefaultParams]) -> LevelsfyiNewsStoriesResponse: ...
    @overload
    async def salaries(self, **params: Unpack[LevelsfyiSalariesStreamParams]) -> BinaryIO: ...
    @overload
    async def salaries(self, **params: Unpack[LevelsfyiSalariesTextResponseParams]) -> str: ...
    @overload
    async def salaries(self, **params: Unpack[LevelsfyiSalariesDefaultParams]) -> LevelsfyiSalariesResponse: ...
    @overload
    async def sitemap(self, **params: Unpack[LevelsfyiSitemapStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap(self, **params: Unpack[LevelsfyiSitemapTextResponseParams]) -> str: ...
    @overload
    async def sitemap(self, **params: Unpack[LevelsfyiSitemapDefaultParams]) -> LevelsfyiSitemapResponse: ...
    @overload
    async def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesStreamParams]) -> BinaryIO: ...
    @overload
    async def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesTextResponseParams]) -> str: ...
    @overload
    async def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesDefaultParams]) -> LevelsfyiTopCompaniesResponse: ...

class _AsyncLevelsfyiGroup:
    @overload
    async def cities(self, **params: Unpack[LevelsfyiCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[LevelsfyiCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[LevelsfyiCitiesDefaultParams]) -> LevelsfyiCitiesResponse: ...
    @overload
    async def communities(self, **params: Unpack[LevelsfyiCommunitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def communities(self, **params: Unpack[LevelsfyiCommunitiesTextResponseParams]) -> str: ...
    @overload
    async def communities(self, **params: Unpack[LevelsfyiCommunitiesDefaultParams]) -> LevelsfyiCommunitiesResponse: ...
    @overload
    async def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsTextResponseParams]) -> str: ...
    @overload
    async def community_comments(self, **params: Unpack[LevelsfyiCommunityCommentsDefaultParams]) -> LevelsfyiCommunityCommentsResponse: ...
    @overload
    async def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedTextResponseParams]) -> str: ...
    @overload
    async def community_feed(self, **params: Unpack[LevelsfyiCommunityFeedDefaultParams]) -> LevelsfyiCommunityFeedResponse: ...
    @overload
    async def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadStreamParams]) -> BinaryIO: ...
    @overload
    async def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadTextResponseParams]) -> str: ...
    @overload
    async def community_thread(self, **params: Unpack[LevelsfyiCommunityThreadDefaultParams]) -> LevelsfyiCommunityThreadResponse: ...
    @overload
    async def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelStreamParams]) -> BinaryIO: ...
    @overload
    async def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelTextResponseParams]) -> str: ...
    @overload
    async def companies_by_level(self, **params: Unpack[LevelsfyiCompaniesByLevelDefaultParams]) -> LevelsfyiCompaniesByLevelResponse: ...
    @overload
    async def company(self, **params: Unpack[LevelsfyiCompanyStreamParams]) -> BinaryIO: ...
    @overload
    async def company(self, **params: Unpack[LevelsfyiCompanyTextResponseParams]) -> str: ...
    @overload
    async def company(self, **params: Unpack[LevelsfyiCompanyDefaultParams]) -> LevelsfyiCompanyResponse: ...
    @overload
    async def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryStreamParams]) -> BinaryIO: ...
    @overload
    async def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryTextResponseParams]) -> str: ...
    @overload
    async def company_default_country(self, **params: Unpack[LevelsfyiCompanyDefaultCountryDefaultParams]) -> LevelsfyiCompanyDefaultCountryResponse: ...
    @overload
    async def company_search(self, **params: Unpack[LevelsfyiCompanySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def company_search(self, **params: Unpack[LevelsfyiCompanySearchTextResponseParams]) -> str: ...
    @overload
    async def company_search(self, **params: Unpack[LevelsfyiCompanySearchDefaultParams]) -> LevelsfyiCompanySearchResponse: ...
    @overload
    async def currencies(self, **params: Unpack[LevelsfyiCurrenciesStreamParams]) -> BinaryIO: ...
    @overload
    async def currencies(self, **params: Unpack[LevelsfyiCurrenciesTextResponseParams]) -> str: ...
    @overload
    async def currencies(self, **params: Unpack[LevelsfyiCurrenciesDefaultParams]) -> LevelsfyiCurrenciesResponse: ...
    @overload
    async def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsTextResponseParams]) -> str: ...
    @overload
    async def focus_tags(self, **params: Unpack[LevelsfyiFocusTagsDefaultParams]) -> LevelsfyiFocusTagsResponse: ...
    @overload
    async def histogram(self, **params: Unpack[LevelsfyiHistogramStreamParams]) -> BinaryIO: ...
    @overload
    async def histogram(self, **params: Unpack[LevelsfyiHistogramTextResponseParams]) -> str: ...
    @overload
    async def histogram(self, **params: Unpack[LevelsfyiHistogramDefaultParams]) -> LevelsfyiHistogramResponse: ...
    @overload
    async def job_families(self, **params: Unpack[LevelsfyiJobFamiliesStreamParams]) -> BinaryIO: ...
    @overload
    async def job_families(self, **params: Unpack[LevelsfyiJobFamiliesTextResponseParams]) -> str: ...
    @overload
    async def job_families(self, **params: Unpack[LevelsfyiJobFamiliesDefaultParams]) -> LevelsfyiJobFamiliesResponse: ...
    @overload
    async def job_titles(self, **params: Unpack[LevelsfyiJobTitlesStreamParams]) -> BinaryIO: ...
    @overload
    async def job_titles(self, **params: Unpack[LevelsfyiJobTitlesTextResponseParams]) -> str: ...
    @overload
    async def job_titles(self, **params: Unpack[LevelsfyiJobTitlesDefaultParams]) -> LevelsfyiJobTitlesResponse: ...
    @overload
    async def locations(self, **params: Unpack[LevelsfyiLocationsStreamParams]) -> BinaryIO: ...
    @overload
    async def locations(self, **params: Unpack[LevelsfyiLocationsTextResponseParams]) -> str: ...
    @overload
    async def locations(self, **params: Unpack[LevelsfyiLocationsDefaultParams]) -> LevelsfyiLocationsResponse: ...
    @overload
    async def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesTextResponseParams]) -> str: ...
    @overload
    async def news_stories(self, **params: Unpack[LevelsfyiNewsStoriesDefaultParams]) -> LevelsfyiNewsStoriesResponse: ...
    @overload
    async def salaries(self, **params: Unpack[LevelsfyiSalariesStreamParams]) -> BinaryIO: ...
    @overload
    async def salaries(self, **params: Unpack[LevelsfyiSalariesTextResponseParams]) -> str: ...
    @overload
    async def salaries(self, **params: Unpack[LevelsfyiSalariesDefaultParams]) -> LevelsfyiSalariesResponse: ...
    @overload
    async def sitemap(self, **params: Unpack[LevelsfyiSitemapStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap(self, **params: Unpack[LevelsfyiSitemapTextResponseParams]) -> str: ...
    @overload
    async def sitemap(self, **params: Unpack[LevelsfyiSitemapDefaultParams]) -> LevelsfyiSitemapResponse: ...
    @overload
    async def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesStreamParams]) -> BinaryIO: ...
    @overload
    async def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesTextResponseParams]) -> str: ...
    @overload
    async def top_companies(self, **params: Unpack[LevelsfyiTopCompaniesDefaultParams]) -> LevelsfyiTopCompaniesResponse: ...

LevelsfyiCitiesDefaultParams = TypedDict('LevelsfyiCitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

LevelsfyiCitiesTextResponseParams = TypedDict('LevelsfyiCitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

LevelsfyiCitiesStreamParams = TypedDict('LevelsfyiCitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)

LevelsfyiCommunitiesDefaultParams = TypedDict('LevelsfyiCommunitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LevelsfyiCommunitiesTextResponseParams = TypedDict('LevelsfyiCommunitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LevelsfyiCommunitiesStreamParams = TypedDict('LevelsfyiCommunitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LevelsfyiCommunityCommentsDefaultParams = TypedDict('LevelsfyiCommunityCommentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'thread_id': Required[int],
    'order': NotRequired[Literal['DESC', 'ASC']],
    'limit': NotRequired[int],
}, total=False)

LevelsfyiCommunityCommentsTextResponseParams = TypedDict('LevelsfyiCommunityCommentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'thread_id': Required[int],
    'order': NotRequired[Literal['DESC', 'ASC']],
    'limit': NotRequired[int],
}, total=False)

LevelsfyiCommunityCommentsStreamParams = TypedDict('LevelsfyiCommunityCommentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'thread_id': Required[int],
    'order': NotRequired[Literal['DESC', 'ASC']],
    'limit': NotRequired[int],
}, total=False)

LevelsfyiCommunityFeedDefaultParams = TypedDict('LevelsfyiCommunityFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['trending', 'new', 'relevance', 'topOfLastMonth']],
    'community_id': NotRequired[int],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'skip_thread_ids': NotRequired[list[int]],
}, total=False)

LevelsfyiCommunityFeedTextResponseParams = TypedDict('LevelsfyiCommunityFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['trending', 'new', 'relevance', 'topOfLastMonth']],
    'community_id': NotRequired[int],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'skip_thread_ids': NotRequired[list[int]],
}, total=False)

LevelsfyiCommunityFeedStreamParams = TypedDict('LevelsfyiCommunityFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['trending', 'new', 'relevance', 'topOfLastMonth']],
    'community_id': NotRequired[int],
    'search': NotRequired[str],
    'limit': NotRequired[int],
    'skip_thread_ids': NotRequired[list[int]],
}, total=False)

LevelsfyiCommunityThreadDefaultParams = TypedDict('LevelsfyiCommunityThreadDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

LevelsfyiCommunityThreadTextResponseParams = TypedDict('LevelsfyiCommunityThreadTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

LevelsfyiCommunityThreadStreamParams = TypedDict('LevelsfyiCommunityThreadStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

LevelsfyiCompaniesByLevelDefaultParams = TypedDict('LevelsfyiCompaniesByLevelDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'job_family_slug': NotRequired[str],
}, total=False)

LevelsfyiCompaniesByLevelTextResponseParams = TypedDict('LevelsfyiCompaniesByLevelTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'job_family_slug': NotRequired[str],
}, total=False)

LevelsfyiCompaniesByLevelStreamParams = TypedDict('LevelsfyiCompaniesByLevelStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'job_family_slug': NotRequired[str],
}, total=False)

LevelsfyiCompanyDefaultParams = TypedDict('LevelsfyiCompanyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

LevelsfyiCompanyTextResponseParams = TypedDict('LevelsfyiCompanyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

LevelsfyiCompanyStreamParams = TypedDict('LevelsfyiCompanyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

LevelsfyiCompanyDefaultCountryDefaultParams = TypedDict('LevelsfyiCompanyDefaultCountryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

LevelsfyiCompanyDefaultCountryTextResponseParams = TypedDict('LevelsfyiCompanyDefaultCountryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

LevelsfyiCompanyDefaultCountryStreamParams = TypedDict('LevelsfyiCompanyDefaultCountryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

LevelsfyiCompanySearchDefaultParams = TypedDict('LevelsfyiCompanySearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

LevelsfyiCompanySearchTextResponseParams = TypedDict('LevelsfyiCompanySearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

LevelsfyiCompanySearchStreamParams = TypedDict('LevelsfyiCompanySearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)

LevelsfyiCurrenciesDefaultParams = TypedDict('LevelsfyiCurrenciesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LevelsfyiCurrenciesTextResponseParams = TypedDict('LevelsfyiCurrenciesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LevelsfyiCurrenciesStreamParams = TypedDict('LevelsfyiCurrenciesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LevelsfyiFocusTagsDefaultParams = TypedDict('LevelsfyiFocusTagsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LevelsfyiFocusTagsTextResponseParams = TypedDict('LevelsfyiFocusTagsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LevelsfyiFocusTagsStreamParams = TypedDict('LevelsfyiFocusTagsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LevelsfyiHistogramDefaultParams = TypedDict('LevelsfyiHistogramDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'job_family_slug': Required[str],
    'location_slug': Required[str],
}, total=False)

LevelsfyiHistogramTextResponseParams = TypedDict('LevelsfyiHistogramTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'job_family_slug': Required[str],
    'location_slug': Required[str],
}, total=False)

LevelsfyiHistogramStreamParams = TypedDict('LevelsfyiHistogramStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'job_family_slug': Required[str],
    'location_slug': Required[str],
}, total=False)

LevelsfyiJobFamiliesDefaultParams = TypedDict('LevelsfyiJobFamiliesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LevelsfyiJobFamiliesTextResponseParams = TypedDict('LevelsfyiJobFamiliesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LevelsfyiJobFamiliesStreamParams = TypedDict('LevelsfyiJobFamiliesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LevelsfyiJobTitlesDefaultParams = TypedDict('LevelsfyiJobTitlesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LevelsfyiJobTitlesTextResponseParams = TypedDict('LevelsfyiJobTitlesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LevelsfyiJobTitlesStreamParams = TypedDict('LevelsfyiJobTitlesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LevelsfyiLocationsDefaultParams = TypedDict('LevelsfyiLocationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slugs': Required[str],
}, total=False)

LevelsfyiLocationsTextResponseParams = TypedDict('LevelsfyiLocationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slugs': Required[str],
}, total=False)

LevelsfyiLocationsStreamParams = TypedDict('LevelsfyiLocationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slugs': Required[str],
}, total=False)

LevelsfyiNewsStoriesDefaultParams = TypedDict('LevelsfyiNewsStoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

LevelsfyiNewsStoriesTextResponseParams = TypedDict('LevelsfyiNewsStoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

LevelsfyiNewsStoriesStreamParams = TypedDict('LevelsfyiNewsStoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

LevelsfyiSalariesDefaultParams = TypedDict('LevelsfyiSalariesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'job_family_slug': Required[str],
    'country_ids': NotRequired[str],
    'currency': NotRequired[str],
    'company_slug': NotRequired[str],
    'focus_tag_slug': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LevelsfyiSalariesTextResponseParams = TypedDict('LevelsfyiSalariesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'job_family_slug': Required[str],
    'country_ids': NotRequired[str],
    'currency': NotRequired[str],
    'company_slug': NotRequired[str],
    'focus_tag_slug': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LevelsfyiSalariesStreamParams = TypedDict('LevelsfyiSalariesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'job_family_slug': Required[str],
    'country_ids': NotRequired[str],
    'currency': NotRequired[str],
    'company_slug': NotRequired[str],
    'focus_tag_slug': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

LevelsfyiSitemapDefaultParams = TypedDict('LevelsfyiSitemapDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': NotRequired[str],
}, total=False)

LevelsfyiSitemapTextResponseParams = TypedDict('LevelsfyiSitemapTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': NotRequired[str],
}, total=False)

LevelsfyiSitemapStreamParams = TypedDict('LevelsfyiSitemapStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': NotRequired[str],
}, total=False)

LevelsfyiTopCompaniesDefaultParams = TypedDict('LevelsfyiTopCompaniesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'job_family_slug': Required[str],
    'country_id': Required[int],
}, total=False)

LevelsfyiTopCompaniesTextResponseParams = TypedDict('LevelsfyiTopCompaniesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'job_family_slug': Required[str],
    'country_id': Required[int],
}, total=False)

LevelsfyiTopCompaniesStreamParams = TypedDict('LevelsfyiTopCompaniesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'job_family_slug': Required[str],
    'country_id': Required[int],
}, total=False)
