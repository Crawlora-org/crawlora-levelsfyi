package net.crawlora.levelsfyi;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Levels.fyi endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 19;
    public static final List<String> OPERATION_IDS = List.of(
            "levelsfyi-cities",
            "levelsfyi-communities",
            "levelsfyi-community-comments",
            "levelsfyi-community-feed",
            "levelsfyi-community-thread",
            "levelsfyi-companies-by-level",
            "levelsfyi-company",
            "levelsfyi-company-default-country",
            "levelsfyi-company-search",
            "levelsfyi-currencies",
            "levelsfyi-focus-tags",
            "levelsfyi-histogram",
            "levelsfyi-job-families",
            "levelsfyi-job-titles",
            "levelsfyi-locations",
            "levelsfyi-news-stories",
            "levelsfyi-salaries",
            "levelsfyi-sitemap",
            "levelsfyi-top-companies"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("levelsfyi-cities", new Operation("levelsfyi-cities", "GET", "/levelsfyi/cities", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-communities", new Operation("levelsfyi-communities", "GET", "/levelsfyi/communities", Map.of(), List.of("application/json")));
        operations.put("levelsfyi-community-comments", new Operation("levelsfyi-community-comments", "GET", "/levelsfyi/community-comments", Map.ofEntries(Map.entry("thread_id", new Param("thread_id", "query", true, "integer", List.of(), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("DESC", "ASC"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-community-feed", new Operation("levelsfyi-community-feed", "GET", "/levelsfyi/community-feed", Map.ofEntries(Map.entry("type", new Param("type", "query", true, "string", List.of("trending", "new", "relevance", "topOfLastMonth"), "csv")), Map.entry("community_id", new Param("community_id", "query", false, "integer", List.of(), "csv")), Map.entry("search", new Param("search", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("skip_thread_ids", new Param("skip_thread_ids", "query", false, "array", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-community-thread", new Operation("levelsfyi-community-thread", "GET", "/levelsfyi/community-thread", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-companies-by-level", new Operation("levelsfyi-companies-by-level", "GET", "/levelsfyi/companies-by-level", Map.ofEntries(Map.entry("job_family_slug", new Param("job_family_slug", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-company", new Operation("levelsfyi-company", "GET", "/levelsfyi/company", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-company-default-country", new Operation("levelsfyi-company-default-country", "GET", "/levelsfyi/company-default-country", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-company-search", new Operation("levelsfyi-company-search", "GET", "/levelsfyi/company-search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-currencies", new Operation("levelsfyi-currencies", "GET", "/levelsfyi/currencies", Map.of(), List.of("application/json")));
        operations.put("levelsfyi-focus-tags", new Operation("levelsfyi-focus-tags", "GET", "/levelsfyi/focus-tags", Map.of(), List.of("application/json")));
        operations.put("levelsfyi-histogram", new Operation("levelsfyi-histogram", "GET", "/levelsfyi/histogram", Map.ofEntries(Map.entry("job_family_slug", new Param("job_family_slug", "query", true, "string", List.of(), "csv")), Map.entry("location_slug", new Param("location_slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-job-families", new Operation("levelsfyi-job-families", "GET", "/levelsfyi/job-families", Map.of(), List.of("application/json")));
        operations.put("levelsfyi-job-titles", new Operation("levelsfyi-job-titles", "GET", "/levelsfyi/job-titles", Map.of(), List.of("application/json")));
        operations.put("levelsfyi-locations", new Operation("levelsfyi-locations", "GET", "/levelsfyi/locations", Map.ofEntries(Map.entry("slugs", new Param("slugs", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-news-stories", new Operation("levelsfyi-news-stories", "GET", "/levelsfyi/news-stories", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-salaries", new Operation("levelsfyi-salaries", "GET", "/levelsfyi/salaries", Map.ofEntries(Map.entry("job_family_slug", new Param("job_family_slug", "query", true, "string", List.of(), "csv")), Map.entry("country_ids", new Param("country_ids", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv")), Map.entry("company_slug", new Param("company_slug", "query", false, "string", List.of(), "csv")), Map.entry("focus_tag_slug", new Param("focus_tag_slug", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-sitemap", new Operation("levelsfyi-sitemap", "GET", "/levelsfyi/sitemap", Map.ofEntries(Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("levelsfyi-top-companies", new Operation("levelsfyi-top-companies", "GET", "/levelsfyi/top-companies", Map.ofEntries(Map.entry("job_family_slug", new Param("job_family_slug", "query", true, "string", List.of(), "csv")), Map.entry("country_id", new Param("country_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Levels.fyi operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object cities(Map<String, ?> params) { return request("levelsfyi-cities", params); }
    public Object communities(Map<String, ?> params) { return request("levelsfyi-communities", params); }
    public Object communityComments(Map<String, ?> params) { return request("levelsfyi-community-comments", params); }
    public Object communityFeed(Map<String, ?> params) { return request("levelsfyi-community-feed", params); }
    public Object communityThread(Map<String, ?> params) { return request("levelsfyi-community-thread", params); }
    public Object companiesByLevel(Map<String, ?> params) { return request("levelsfyi-companies-by-level", params); }
    public Object company(Map<String, ?> params) { return request("levelsfyi-company", params); }
    public Object companyDefaultCountry(Map<String, ?> params) { return request("levelsfyi-company-default-country", params); }
    public Object companySearch(Map<String, ?> params) { return request("levelsfyi-company-search", params); }
    public Object currencies(Map<String, ?> params) { return request("levelsfyi-currencies", params); }
    public Object focusTags(Map<String, ?> params) { return request("levelsfyi-focus-tags", params); }
    public Object histogram(Map<String, ?> params) { return request("levelsfyi-histogram", params); }
    public Object jobFamilies(Map<String, ?> params) { return request("levelsfyi-job-families", params); }
    public Object jobTitles(Map<String, ?> params) { return request("levelsfyi-job-titles", params); }
    public Object locations(Map<String, ?> params) { return request("levelsfyi-locations", params); }
    public Object newsStories(Map<String, ?> params) { return request("levelsfyi-news-stories", params); }
    public Object salaries(Map<String, ?> params) { return request("levelsfyi-salaries", params); }
    public Object sitemap(Map<String, ?> params) { return request("levelsfyi-sitemap", params); }
    public Object topCompanies(Map<String, ?> params) { return request("levelsfyi-top-companies", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
