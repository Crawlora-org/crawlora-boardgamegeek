# Crawlora BoardGameGeek API client for Ruby (`crawlora-boardgamegeek`)

This Ruby gem calls Crawlora's hosted BoardGameGeek API at `https://api.crawlora.net/api/v1`. It exposes 20 endpoints covering public game, geeklist, review, thread, and taxonomy data; it does not call or scrape BoardGameGeek directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-ruby-pricing)

## Install

```ruby
gem "crawlora-boardgamegeek"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/boardgamegeek"

client = Crawlora::Boardgamegeek::Client.new
result = client.request("boardgamegeek-blog", JSON.parse("{\"id\": \"sample-id\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 20 API operations.

```ruby
client = Crawlora::Boardgamegeek::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported BoardGameGeek API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-boardgamegeek/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-boardgamegeek) for account setup, the API operation reference, and release history.
