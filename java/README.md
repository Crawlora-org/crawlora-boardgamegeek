# Crawlora BoardGameGeek API client for Java

The official Java client for Crawlora's hosted BoardGameGeek API. It exposes 20 endpoints covering public game, geeklist, review, thread, and taxonomy data. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-boardgamegeek</artifactId>
  <version>0.3.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-java-console) to get an API key.

```java
import net.crawlora.boardgamegeek.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.blog(Map.ofEntries(Map.entry("id", "sample")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported BoardGameGeek API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-boardgamegeek/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/boardgamegeek/blog/{id}` | `boardgamegeek-blog` | Get a BoardGameGeek blog's detail |
| `GET` | `/boardgamegeek/blogpost/{id}` | `boardgamegeek-blogpost` | Get a BoardGameGeek blog post |
| `GET` | `/boardgamegeek/blogposts` | `boardgamegeek-blogposts` | List recent BoardGameGeek blog posts |
| `GET` | `/boardgamegeek/blogs` | `boardgamegeek-blogs` | List BoardGameGeek blogs |
| `GET` | `/boardgamegeek/cardsets/{id}` | `boardgamegeek-cardsets` | List a BoardGameGeek game's card sets |
| `GET` | `/boardgamegeek/entity/{type}/{id}` | `boardgamegeek-entity` | Get a BoardGameGeek family, person, company, property or version |
| `GET` | `/boardgamegeek/game/{id}` | `boardgamegeek-game` | Get a BoardGameGeek game's detail, ratings and links |
| `GET` | `/boardgamegeek/geeklist/{id}` | `boardgamegeek-geeklist` | Get a BoardGameGeek geeklist's detail |
| `GET` | `/boardgamegeek/geeklist/{id}/items` | `boardgamegeek-geeklist-items` | List a BoardGameGeek geeklist's entries |
| `GET` | `/boardgamegeek/geeklists` | `boardgamegeek-geeklists` | List geeklists that link a BoardGameGeek object |
| `GET` | `/boardgamegeek/hotness` | `boardgamegeek-hotness` | Get BoardGameGeek's current hotness list |
| `GET` | `/boardgamegeek/links` | `boardgamegeek-links` | List a BoardGameGeek object's typed links |
| `GET` | `/boardgamegeek/media/{id}` | `boardgamegeek-media` | List a BoardGameGeek item's images, videos or files |
| `GET` | `/boardgamegeek/recommendations/{id}` | `boardgamegeek-recommendations` | Get BoardGameGeek recommendations for a game |
| `GET` | `/boardgamegeek/reviews/{type}/{id}` | `boardgamegeek-reviews` | List a BoardGameGeek object's reviews |
| `GET` | `/boardgamegeek/taxonomy` | `boardgamegeek-taxonomy` | List BoardGameGeek's object-type, subtype and link-type enums |
| `GET` | `/boardgamegeek/thread/{id}` | `boardgamegeek-thread` | Get a BoardGameGeek thread and one page of its articles |
| `GET` | `/boardgamegeek/threads` | `boardgamegeek-threads` | List a BoardGameGeek object's forum threads |
| `GET` | `/boardgamegeek/user/{id}` | `boardgamegeek-user` | Get a BoardGameGeek member profile |
| `GET` | `/boardgamegeek/users` | `boardgamegeek-users` | Find a BoardGameGeek member by username |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-boardgamegeek)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-java-api-docs)
