# BoardGameGeek API endpoint reference and client usage

This reference lists all 20 public BoardGameGeek API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/boardgamegeek`, `crawlora-boardgamegeek`, and `crawlora-boardgamegeek` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape BoardGameGeek locally; Crawlora is independent from and not endorsed by BoardGameGeek or its owners.

The package tracks the public API contract revision `sha256:eea1a0fe8d8ec5085ce7c7fed91cdab59afc3bf2113f780ff33f2831037ec25c` bundled with release `0.3.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `boardgamegeek`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `blog` | `blog` | `boardgamegeek.blog` | `GET /boardgamegeek/blog/{id}` | `id` (path, required) | Get a BoardGameGeek blog's detail |
| `blogpost` | `blogpost` | `boardgamegeek.blogpost` | `GET /boardgamegeek/blogpost/{id}` | `id` (path, required) | Get a BoardGameGeek blog post |
| `blogposts` | `blogposts` | `boardgamegeek.blogposts` | `GET /boardgamegeek/blogposts` | `sort` (query, optional; values: `recent`, `hot`), `bloggerid` (query, optional) | List recent BoardGameGeek blog posts |
| `blogs` | `blogs` | `boardgamegeek.blogs` | `GET /boardgamegeek/blogs` | `sort` (query, optional; values: `active`, `recent`), `pageid` (query, optional) | List BoardGameGeek blogs |
| `cardsets` | `cardsets` | `boardgamegeek.cardsets` | `GET /boardgamegeek/cardsets/{id}` | `id` (path, required) | List a BoardGameGeek game's card sets |
| `entity` | `entity` | `boardgamegeek.entity` | `GET /boardgamegeek/entity/{type}/{id}` | `type` (path, required; values: `family`, `person`, `company`, `property`, `version`), `id` (path, required) | Get a BoardGameGeek family, person, company, property or version |
| `game` | `game` | `boardgamegeek.game` | `GET /boardgamegeek/game/{id}` | `id` (path, required) | Get a BoardGameGeek game's detail, ratings and links |
| `geeklist` | `geeklist` | `boardgamegeek.geeklist` | `GET /boardgamegeek/geeklist/{id}` | `id` (path, required) | Get a BoardGameGeek geeklist's detail |
| `geeklistItems` | `geeklist_items` | `boardgamegeek.geeklist_items` | `GET /boardgamegeek/geeklist/{id}/items` | `id` (path, required), `page` (query, optional) | List a BoardGameGeek geeklist's entries |
| `geeklists` | `geeklists` | `boardgamegeek.geeklists` | `GET /boardgamegeek/geeklists` | `objecttype` (query, optional; values: `thing`, `family`, `person`, `company`, `property`, `version`), `objectid` (query, required), `category` (query, optional; values: `all`, `trade`, `general`), `sort` (query, optional; values: `hot`, `recent`), `showcount` (query, optional), `pageid` (query, optional) | List geeklists that link a BoardGameGeek object |
| `hotness` | `hotness` | `boardgamegeek.hotness` | `GET /boardgamegeek/hotness` | `objecttype` (query, optional; values: `thing`, `person`, `company`), `showcount` (query, optional) | Get BoardGameGeek's current hotness list |
| `links` | `links` | `boardgamegeek.links` | `GET /boardgamegeek/links` | `objecttype` (query, required; values: `thing`, `family`, `person`, `company`, `property`, `version`), `objectid` (query, required), `linktype` (query, required; values: `boardgame`, `boardgameaccessory`, `boardgameaccessoryartist`, `boardgameaccessorydesigner`, `boardgameartist`, `boardgamecategory`, `boardgamedesigner`, `boardgamedeveloper`, `boardgameeditor`, `boardgameexpansion`, `boardgamefamily`, `boardgamegraphicdesigner`, `boardgamehonor`, `boardgameinsertdesigner`, `boardgameintegration`, `boardgameissue`, `boardgameissueartist`, `boardgameissueauthor`, `boardgamemechanic`, `boardgamepublisher`, `boardgamesculptor`, `boardgamesolodesigner`, `boardgamesubdomain`, `boardgameversion`, `boardgameversionartist`, `boardgamewriter`, `cardset`, `containedin`, `contains`, `expandsboardgame`, `expandsvideogame`, `languages`, `reimplementation`, `reimplements`, `rpgartist`, `rpgdesigner`, `rpghonor`, `rpgissuearticleauthor`, `rpgissueartist`, `rpgissuedesigner`, `rpgissueproducer`, `rpgproducer`, `videogamebg`, `videogamedeveloper`, `videogameexpansion`, `videogamefranchise`, `videogamegenre`, `videogamemode`, `videogameplatform`, `videogamepublisher`, `videogameseries`, `videogametheme`), `showcount` (query, optional), `pageid` (query, optional) | List a BoardGameGeek object's typed links |
| `media` | `media` | `boardgamegeek.media` | `GET /boardgamegeek/media/{id}` | `id` (path, required), `type` (query, optional; values: `image`, `video`, `file`), `showcount` (query, optional), `pageid` (query, optional), `sort` (query, optional; values: `hot`, `recent`), `interval` (query, optional; values: `alltime`, `today`, `twodays`, `last7`, `last30`, `year`), `gallery` (query, optional; values: `all`, `game`, `person`, `creative`, `review`, `session`, `instructional`, `interview`, `unboxing`, `humor`, `other`), `tag` (query, optional; values: `BoxFront`, `BoxBack`, `Components`, `Customized`, `Play`, `Miscellaneous`, `uncat`), `license` (query, optional; values: `reuse`, `commercial`, `modify`), `languageid` (query, optional) | List a BoardGameGeek item's images, videos or files |
| `recommendations` | `recommendations` | `boardgamegeek.recommendations` | `GET /boardgamegeek/recommendations/{id}` | `id` (path, required), `showcount` (query, optional) | Get BoardGameGeek recommendations for a game |
| `reviews` | `reviews` | `boardgamegeek.reviews` | `GET /boardgamegeek/reviews/{type}/{id}` | `type` (path, required; values: `thing`, `family`, `person`, `company`, `property`, `version`), `id` (path, required) | List a BoardGameGeek object's reviews |
| `taxonomy` | `taxonomy` | `boardgamegeek.taxonomy` | `GET /boardgamegeek/taxonomy` | — | List BoardGameGeek's object-type, subtype and link-type enums |
| `thread` | `thread` | `boardgamegeek.thread` | `GET /boardgamegeek/thread/{id}` | `id` (path, required), `pageid` (query, optional) | Get a BoardGameGeek thread and one page of its articles |
| `threads` | `threads` | `boardgamegeek.threads` | `GET /boardgamegeek/threads` | `objecttype` (query, optional; values: `thing`, `family`, `person`, `company`, `property`, `version`), `objectid` (query, required), `forumid` (query, optional), `sort` (query, optional; values: `hot`, `recent`, `active`), `showcount` (query, optional), `pageid` (query, optional) | List a BoardGameGeek object's forum threads |
| `user` | `user` | `boardgamegeek.user` | `GET /boardgamegeek/user/{id}` | `id` (path, required) | Get a BoardGameGeek member profile |
| `users` | `users` | `boardgamegeek.users` | `GET /boardgamegeek/users` | `username` (query, required) | Find a BoardGameGeek member by username |

## Client forms

- JavaScript: import `BoardGameGeekClient` (also exported as `Client`) from `@crawlora-org/boardgamegeek`; use `new BoardGameGeekClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `BoardGameGeekClient` (also exported as `Client`) from `crawlora_boardgamegeek`; use `with BoardGameGeekClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncBoardGameGeekClient`, used with `async with` and `await`.
- Rust: add `crawlora-boardgamegeek` with Cargo; import `Client` and the generated operation parameter struct, then call `client.boardgamegeek.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-boardgamegeek/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
