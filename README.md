# BoardGameGeek clients for Crawlora

Official Crawlora client packages for the hosted BoardGameGeek API. Access 20 API endpoints covering public game, geeklist, review, thread, and taxonomy data from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape BoardGameGeek locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by BoardGameGeek or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/boardgamegeek`](javascript/README.md)
- Python: [`crawlora-boardgamegeek`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-boardgamegeek`](go.mod)
- Ruby: [`crawlora-boardgamegeek`](ruby/README.md)
- Java: [`net.crawlora:crawlora-boardgamegeek:0.3.0`](java/README.md)
- PHP: [`crawlora/boardgamegeek`](php/README.md)
- Rust: [`crawlora-boardgamegeek`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 20 selected public BoardGameGeek API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
