package net.crawlora.boardgamegeek;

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

/** Client for the BoardGameGeek endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 20;
    public static final List<String> OPERATION_IDS = List.of(
            "boardgamegeek-blog",
            "boardgamegeek-blogpost",
            "boardgamegeek-blogposts",
            "boardgamegeek-blogs",
            "boardgamegeek-cardsets",
            "boardgamegeek-entity",
            "boardgamegeek-game",
            "boardgamegeek-geeklist",
            "boardgamegeek-geeklist-items",
            "boardgamegeek-geeklists",
            "boardgamegeek-hotness",
            "boardgamegeek-links",
            "boardgamegeek-media",
            "boardgamegeek-recommendations",
            "boardgamegeek-reviews",
            "boardgamegeek-taxonomy",
            "boardgamegeek-thread",
            "boardgamegeek-threads",
            "boardgamegeek-user",
            "boardgamegeek-users"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("boardgamegeek-blog", new Operation("boardgamegeek-blog", "GET", "/boardgamegeek/blog/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-blogpost", new Operation("boardgamegeek-blogpost", "GET", "/boardgamegeek/blogpost/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-blogposts", new Operation("boardgamegeek-blogposts", "GET", "/boardgamegeek/blogposts", Map.ofEntries(Map.entry("sort", new Param("sort", "query", false, "string", List.of("recent", "hot"), "csv")), Map.entry("bloggerid", new Param("bloggerid", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-blogs", new Operation("boardgamegeek-blogs", "GET", "/boardgamegeek/blogs", Map.ofEntries(Map.entry("sort", new Param("sort", "query", false, "string", List.of("active", "recent"), "csv")), Map.entry("pageid", new Param("pageid", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-cardsets", new Operation("boardgamegeek-cardsets", "GET", "/boardgamegeek/cardsets/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-entity", new Operation("boardgamegeek-entity", "GET", "/boardgamegeek/entity/{type}/{id}", Map.ofEntries(Map.entry("type", new Param("type", "path", true, "string", List.of("family", "person", "company", "property", "version"), "csv")), Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-game", new Operation("boardgamegeek-game", "GET", "/boardgamegeek/game/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-geeklist", new Operation("boardgamegeek-geeklist", "GET", "/boardgamegeek/geeklist/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-geeklist-items", new Operation("boardgamegeek-geeklist-items", "GET", "/boardgamegeek/geeklist/{id}/items", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-geeklists", new Operation("boardgamegeek-geeklists", "GET", "/boardgamegeek/geeklists", Map.ofEntries(Map.entry("objecttype", new Param("objecttype", "query", false, "string", List.of("thing", "family", "person", "company", "property", "version"), "csv")), Map.entry("objectid", new Param("objectid", "query", true, "integer", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("all", "trade", "general"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("hot", "recent"), "csv")), Map.entry("showcount", new Param("showcount", "query", false, "integer", List.of(), "csv")), Map.entry("pageid", new Param("pageid", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-hotness", new Operation("boardgamegeek-hotness", "GET", "/boardgamegeek/hotness", Map.ofEntries(Map.entry("objecttype", new Param("objecttype", "query", false, "string", List.of("thing", "person", "company"), "csv")), Map.entry("showcount", new Param("showcount", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-links", new Operation("boardgamegeek-links", "GET", "/boardgamegeek/links", Map.ofEntries(Map.entry("objecttype", new Param("objecttype", "query", true, "string", List.of("thing", "family", "person", "company", "property", "version"), "csv")), Map.entry("objectid", new Param("objectid", "query", true, "integer", List.of(), "csv")), Map.entry("linktype", new Param("linktype", "query", true, "string", List.of("boardgame", "boardgameaccessory", "boardgameaccessoryartist", "boardgameaccessorydesigner", "boardgameartist", "boardgamecategory", "boardgamedesigner", "boardgamedeveloper", "boardgameeditor", "boardgameexpansion", "boardgamefamily", "boardgamegraphicdesigner", "boardgamehonor", "boardgameinsertdesigner", "boardgameintegration", "boardgameissue", "boardgameissueartist", "boardgameissueauthor", "boardgamemechanic", "boardgamepublisher", "boardgamesculptor", "boardgamesolodesigner", "boardgamesubdomain", "boardgameversion", "boardgameversionartist", "boardgamewriter", "cardset", "containedin", "contains", "expandsboardgame", "expandsvideogame", "languages", "reimplementation", "reimplements", "rpgartist", "rpgdesigner", "rpghonor", "rpgissuearticleauthor", "rpgissueartist", "rpgissuedesigner", "rpgissueproducer", "rpgproducer", "videogamebg", "videogamedeveloper", "videogameexpansion", "videogamefranchise", "videogamegenre", "videogamemode", "videogameplatform", "videogamepublisher", "videogameseries", "videogametheme"), "csv")), Map.entry("showcount", new Param("showcount", "query", false, "integer", List.of(), "csv")), Map.entry("pageid", new Param("pageid", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-media", new Operation("boardgamegeek-media", "GET", "/boardgamegeek/media/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("image", "video", "file"), "csv")), Map.entry("showcount", new Param("showcount", "query", false, "integer", List.of(), "csv")), Map.entry("pageid", new Param("pageid", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("hot", "recent"), "csv")), Map.entry("interval", new Param("interval", "query", false, "string", List.of("alltime", "today", "twodays", "last7", "last30", "year"), "csv")), Map.entry("gallery", new Param("gallery", "query", false, "string", List.of("all", "game", "person", "creative", "review", "session", "instructional", "interview", "unboxing", "humor", "other"), "csv")), Map.entry("tag", new Param("tag", "query", false, "string", List.of("BoxFront", "BoxBack", "Components", "Customized", "Play", "Miscellaneous", "uncat"), "csv")), Map.entry("license", new Param("license", "query", false, "string", List.of("reuse", "commercial", "modify"), "csv")), Map.entry("languageid", new Param("languageid", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-recommendations", new Operation("boardgamegeek-recommendations", "GET", "/boardgamegeek/recommendations/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv")), Map.entry("showcount", new Param("showcount", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-reviews", new Operation("boardgamegeek-reviews", "GET", "/boardgamegeek/reviews/{type}/{id}", Map.ofEntries(Map.entry("type", new Param("type", "path", true, "string", List.of("thing", "family", "person", "company", "property", "version"), "csv")), Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-taxonomy", new Operation("boardgamegeek-taxonomy", "GET", "/boardgamegeek/taxonomy", Map.of(), List.of("application/json")));
        operations.put("boardgamegeek-thread", new Operation("boardgamegeek-thread", "GET", "/boardgamegeek/thread/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv")), Map.entry("pageid", new Param("pageid", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-threads", new Operation("boardgamegeek-threads", "GET", "/boardgamegeek/threads", Map.ofEntries(Map.entry("objecttype", new Param("objecttype", "query", false, "string", List.of("thing", "family", "person", "company", "property", "version"), "csv")), Map.entry("objectid", new Param("objectid", "query", true, "integer", List.of(), "csv")), Map.entry("forumid", new Param("forumid", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("hot", "recent", "active"), "csv")), Map.entry("showcount", new Param("showcount", "query", false, "integer", List.of(), "csv")), Map.entry("pageid", new Param("pageid", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-user", new Operation("boardgamegeek-user", "GET", "/boardgamegeek/user/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("boardgamegeek-users", new Operation("boardgamegeek-users", "GET", "/boardgamegeek/users", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown BoardGameGeek operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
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
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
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

    public Object blog(Map<String, ?> params) { return request("boardgamegeek-blog", params); }
    public Object blogpost(Map<String, ?> params) { return request("boardgamegeek-blogpost", params); }
    public Object blogposts(Map<String, ?> params) { return request("boardgamegeek-blogposts", params); }
    public Object blogs(Map<String, ?> params) { return request("boardgamegeek-blogs", params); }
    public Object cardsets(Map<String, ?> params) { return request("boardgamegeek-cardsets", params); }
    public Object entity(Map<String, ?> params) { return request("boardgamegeek-entity", params); }
    public Object game(Map<String, ?> params) { return request("boardgamegeek-game", params); }
    public Object geeklist(Map<String, ?> params) { return request("boardgamegeek-geeklist", params); }
    public Object geeklistItems(Map<String, ?> params) { return request("boardgamegeek-geeklist-items", params); }
    public Object geeklists(Map<String, ?> params) { return request("boardgamegeek-geeklists", params); }
    public Object hotness(Map<String, ?> params) { return request("boardgamegeek-hotness", params); }
    public Object links(Map<String, ?> params) { return request("boardgamegeek-links", params); }
    public Object media(Map<String, ?> params) { return request("boardgamegeek-media", params); }
    public Object recommendations(Map<String, ?> params) { return request("boardgamegeek-recommendations", params); }
    public Object reviews(Map<String, ?> params) { return request("boardgamegeek-reviews", params); }
    public Object taxonomy(Map<String, ?> params) { return request("boardgamegeek-taxonomy", params); }
    public Object thread(Map<String, ?> params) { return request("boardgamegeek-thread", params); }
    public Object threads(Map<String, ?> params) { return request("boardgamegeek-threads", params); }
    public Object user(Map<String, ?> params) { return request("boardgamegeek-user", params); }
    public Object users(Map<String, ?> params) { return request("boardgamegeek-users", params); }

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
