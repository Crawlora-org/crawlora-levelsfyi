<?php

declare(strict_types=1);

namespace Crawlora\Levelsfyi;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'levelsfyi';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 19;
    public const OPERATION_IDS = ["levelsfyi-cities", "levelsfyi-communities", "levelsfyi-community-comments", "levelsfyi-community-feed", "levelsfyi-community-thread", "levelsfyi-companies-by-level", "levelsfyi-company", "levelsfyi-company-default-country", "levelsfyi-company-search", "levelsfyi-currencies", "levelsfyi-focus-tags", "levelsfyi-histogram", "levelsfyi-job-families", "levelsfyi-job-titles", "levelsfyi-locations", "levelsfyi-news-stories", "levelsfyi-salaries", "levelsfyi-sitemap", "levelsfyi-top-companies"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"levelsfyi-cities": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-cities", "method": "GET", "params": [{"description": "City name or prefix, 1 to 80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "seattle"}], "path": "/levelsfyi/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-communities": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-communities", "method": "GET", "params": [], "path": "/levelsfyi/communities", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-community-comments": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-community-comments", "method": "GET", "params": [{"description": "Thread id from levelsfyi-community-feed", "in": "query", "name": "thread_id", "required": true, "type": "integer", "x-example": 12477}, {"description": "Comment ranking by reaction count", "enum": ["DESC", "ASC"], "in": "query", "name": "order", "type": "string", "x-example": "DESC"}, {"description": "Top-level comments to return, 1 to 100; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}], "path": "/levelsfyi/community-comments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "thread_id", "required": true, "type": "integer"}, {"enum": ["DESC", "ASC"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "levelsfyi-community-feed": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-community-feed", "method": "GET", "params": [{"description": "Feed ordering", "enum": ["trending", "new", "relevance", "topOfLastMonth"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "trending"}, {"description": "Community id from levelsfyi-communities", "in": "query", "name": "community_id", "type": "integer", "x-example": 5419}, {"description": "Text search, 1 to 100 characters; required when type is relevance", "in": "query", "name": "search", "type": "string", "x-example": "amazon"}, {"description": "Threads to return, 1 to 10; defaults to 10", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"collectionFormat": "csv", "description": "Thread ids already read, comma-separated, at most 300; the source removes them from its result set and total", "in": "query", "items": {"type": "integer"}, "name": "skip_thread_ids", "type": "array", "x-example": 12605}], "path": "/levelsfyi/community-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["trending", "new", "relevance", "topOfLastMonth"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "community_id", "type": "integer"}, {"in": "query", "name": "search", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"collectionFormat": "csv", "in": "query", "name": "skip_thread_ids", "type": "array"}], "security": ["ApiKeyAuth"]}, "levelsfyi-community-thread": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-community-thread", "method": "GET", "params": [{"description": "Thread id from levelsfyi-community-feed", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 12597}], "path": "/levelsfyi/community-thread", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "levelsfyi-companies-by-level": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-companies-by-level", "method": "GET", "params": [{"description": "Job family slug from levelsfyi-job-families; omit for every family", "in": "query", "name": "job_family_slug", "type": "string", "x-example": "software-engineer"}], "path": "/levelsfyi/companies-by-level", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "job_family_slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-company": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-company", "method": "GET", "params": [{"description": "Company slug, for example google", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "google"}], "path": "/levelsfyi/company", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-company-default-country": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-company-default-country", "method": "GET", "params": [{"description": "Company slug from levelsfyi-company-search", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "google"}], "path": "/levelsfyi/company-default-country", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-company-search": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-company-search", "method": "GET", "params": [{"description": "Company name or prefix, 1 to 80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "goog"}], "path": "/levelsfyi/company-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-currencies": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-currencies", "method": "GET", "params": [], "path": "/levelsfyi/currencies", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-focus-tags": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-focus-tags", "method": "GET", "params": [], "path": "/levelsfyi/focus-tags", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-histogram": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-histogram", "method": "GET", "params": [{"description": "Job family slug from levelsfyi-job-families", "in": "query", "name": "job_family_slug", "required": true, "type": "string", "x-example": "software-engineer"}, {"description": "Location slug from levelsfyi-locations", "in": "query", "name": "location_slug", "required": true, "type": "string", "x-example": "united-states"}], "path": "/levelsfyi/histogram", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "job_family_slug", "required": true, "type": "string"}, {"in": "query", "name": "location_slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-job-families": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-job-families", "method": "GET", "params": [], "path": "/levelsfyi/job-families", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-job-titles": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-job-titles", "method": "GET", "params": [], "path": "/levelsfyi/job-titles", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-locations": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-locations", "method": "GET", "params": [{"description": "Comma-separated location slugs, up to 20, for example united-states", "in": "query", "name": "slugs", "required": true, "type": "string", "x-example": "united-states"}], "path": "/levelsfyi/locations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slugs", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-news-stories": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-news-stories", "method": "GET", "params": [{"description": "Stories to return, 1 to 100; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Stories to skip from the start of the list; defaults to 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/levelsfyi/news-stories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "levelsfyi-salaries": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-salaries", "method": "GET", "params": [{"description": "Job family slug from levelsfyi-job-families", "in": "query", "name": "job_family_slug", "required": true, "type": "string", "x-example": "software-engineer"}, {"description": "Comma-separated country ids from levelsfyi-locations; omit for no country filter", "in": "query", "name": "country_ids", "type": "string", "x-example": "254"}, {"description": "ISO-4217 currency code from levelsfyi-currencies; defaults to USD", "in": "query", "name": "currency", "type": "string", "x-example": "USD"}, {"description": "Restrict to one company slug from levelsfyi-company-search", "in": "query", "name": "company_slug", "type": "string", "x-example": "google"}, {"description": "Restrict to one focus tag slug from levelsfyi-focus-tags", "in": "query", "name": "focus_tag_slug", "type": "string", "x-example": "ic-packaging"}, {"description": "Rows to return, 1 to 20; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/levelsfyi/salaries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "job_family_slug", "required": true, "type": "string"}, {"in": "query", "name": "country_ids", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}, {"in": "query", "name": "company_slug", "type": "string"}, {"in": "query", "name": "focus_tag_slug", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "levelsfyi-sitemap": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-sitemap", "method": "GET", "params": [{"description": "Exact Levels.fyi sitemap link from a prior response; defaults to the root index", "in": "query", "name": "url", "type": "string", "x-example": "https://www.levels.fyi/sitemaps/companies-sitemap.xml"}], "path": "/levelsfyi/sitemap", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-top-companies": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-top-companies", "method": "GET", "params": [{"description": "Job family slug from levelsfyi-job-families", "in": "query", "name": "job_family_slug", "required": true, "type": "string", "x-example": "software-engineer"}, {"description": "Country id from levelsfyi-locations, for example 254 for United States", "in": "query", "name": "country_id", "required": true, "type": "integer", "x-example": 254}], "path": "/levelsfyi/top-companies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "job_family_slug", "required": true, "type": "string"}, {"in": "query", "name": "country_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-levelsfyi-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function cities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-cities", $params, $responseType);
    }
    public function communities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-communities", $params, $responseType);
    }
    public function community_comments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-community-comments", $params, $responseType);
    }
    public function community_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-community-feed", $params, $responseType);
    }
    public function community_thread(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-community-thread", $params, $responseType);
    }
    public function companies_by_level(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-companies-by-level", $params, $responseType);
    }
    public function company(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-company", $params, $responseType);
    }
    public function company_default_country(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-company-default-country", $params, $responseType);
    }
    public function company_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-company-search", $params, $responseType);
    }
    public function currencies(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-currencies", $params, $responseType);
    }
    public function focus_tags(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-focus-tags", $params, $responseType);
    }
    public function histogram(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-histogram", $params, $responseType);
    }
    public function job_families(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-job-families", $params, $responseType);
    }
    public function job_titles(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-job-titles", $params, $responseType);
    }
    public function locations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-locations", $params, $responseType);
    }
    public function news_stories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-news-stories", $params, $responseType);
    }
    public function salaries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-salaries", $params, $responseType);
    }
    public function sitemap(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-sitemap", $params, $responseType);
    }
    public function top_companies(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("levelsfyi-top-companies", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
