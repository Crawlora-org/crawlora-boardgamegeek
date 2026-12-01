# Crawlora BoardGameGeek API client for PHP (`crawlora/boardgamegeek`)

This PHP package calls Crawlora's hosted BoardGameGeek API at `https://api.crawlora.net/api/v1`. It exposes 20 endpoints covering public game, geeklist, review, thread, and taxonomy data. It does not call or scrape BoardGameGeek directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-php-pricing)

## Install

```sh
composer require crawlora/boardgamegeek
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Boardgamegeek\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("boardgamegeek-blog", ['id' => 'sample-id']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 20 API operations.

## Supported BoardGameGeek API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-boardgamegeek/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-boardgamegeek). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-boardgamegeek/blob/main/docs/usage.md).
