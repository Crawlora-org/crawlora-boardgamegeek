<?php

declare(strict_types=1);

namespace Crawlora\Boardgamegeek;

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

    public const PLATFORM = 'boardgamegeek';
    public const VERSION = '0.3.0';
    public const OPERATION_COUNT = 20;
    public const OPERATION_IDS = ["boardgamegeek-blog", "boardgamegeek-blogpost", "boardgamegeek-blogposts", "boardgamegeek-blogs", "boardgamegeek-cardsets", "boardgamegeek-entity", "boardgamegeek-game", "boardgamegeek-geeklist", "boardgamegeek-geeklist-items", "boardgamegeek-geeklists", "boardgamegeek-hotness", "boardgamegeek-links", "boardgamegeek-media", "boardgamegeek-recommendations", "boardgamegeek-reviews", "boardgamegeek-taxonomy", "boardgamegeek-thread", "boardgamegeek-threads", "boardgamegeek-user", "boardgamegeek-users"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"boardgamegeek-blog": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-blog", "method": "GET", "params": [{"description": "BoardGameGeek blog id, positive integer; the BoardGameGeek Blog is 1", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "1"}], "path": "/boardgamegeek/blog/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-blogpost": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-blogpost", "method": "GET", "params": [{"description": "BoardGameGeek blog post id, positive integer from boardgamegeek_blogposts", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "194175"}], "path": "/boardgamegeek/blogpost/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-blogposts": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-blogposts", "method": "GET", "params": [{"description": "Post sort: recent (default) or hot", "enum": ["recent", "hot"], "in": "query", "name": "sort", "type": "string"}, {"description": "Optional blogger id (a post creator id), positive integer; lists only that blogger's recent posts", "in": "query", "name": "bloggerid", "type": "integer", "x-example": 20607}], "path": "/boardgamegeek/blogposts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["recent", "hot"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "bloggerid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-blogs": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-blogs", "method": "GET", "params": [{"description": "Directory sort: active (recently updated, default) or recent (newly created)", "enum": ["active", "recent"], "in": "query", "name": "sort", "type": "string"}, {"description": "Page number, 1-1000; the source pages 25 blogs at a time and has about 248 pages", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/blogs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["active", "recent"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-cardsets": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-cardsets", "method": "GET", "params": [{"description": "BoardGameGeek game id, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}], "path": "/boardgamegeek/cardsets/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-entity": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-entity", "method": "GET", "params": [{"description": "Entity object type", "enum": ["family", "person", "company", "property", "version"], "in": "path", "name": "type", "required": true, "type": "string"}, {"description": "BoardGameGeek entity id, positive integer; the Catan family is 3", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "3"}], "path": "/boardgamegeek/entity/{type}/{id}", "pathParams": ["type", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-game": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-game", "method": "GET", "params": [{"description": "BoardGameGeek game (thing) id, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}], "path": "/boardgamegeek/game/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-geeklist": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-geeklist", "method": "GET", "params": [{"description": "BoardGameGeek geeklist id, positive integer", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "387123"}], "path": "/boardgamegeek/geeklist/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-geeklist-items": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-geeklist-items", "method": "GET", "params": [{"description": "BoardGameGeek geeklist id, positive integer", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "387123"}, {"description": "Entry page number, 1-1000; the source pages entries 25 at a time", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/geeklist/{id}/items", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-geeklists": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-geeklists", "method": "GET", "params": [{"description": "Object type: thing, family, person, company, property or version. Defaults to thing.", "enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "type": "string", "x-example": "thing"}, {"description": "Object identifier, positive integer; Catan is 13", "in": "query", "name": "objectid", "required": true, "type": "integer", "x-example": 13}, {"description": "Category filter: all, trade or general. Defaults to general.", "enum": ["all", "trade", "general"], "in": "query", "name": "category", "type": "string", "x-example": "general"}, {"description": "Sort: hot or recent. Defaults to hot.", "enum": ["hot", "recent"], "in": "query", "name": "sort", "type": "string", "x-example": "hot"}, {"description": "Page size, 1-50", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}, {"description": "Page number, 1-1000", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/geeklists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "type": "string"}, {"in": "query", "name": "objectid", "required": true, "type": "integer"}, {"enum": ["all", "trade", "general"], "in": "query", "name": "category", "type": "string"}, {"enum": ["hot", "recent"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}, {"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-hotness": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-hotness", "method": "GET", "params": [{"description": "Object type; one of thing (games), person or company", "enum": ["thing", "person", "company"], "in": "query", "name": "objecttype", "type": "string", "x-example": "thing"}, {"description": "Requested list length, 1-50; the source caps the list at 50", "in": "query", "name": "showcount", "type": "integer", "x-example": 50}], "path": "/boardgamegeek/hotness", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["thing", "person", "company"], "in": "query", "name": "objecttype", "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-links": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-links", "method": "GET", "params": [{"description": "Canonical object type that owns the links", "enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "required": true, "type": "string", "x-example": "thing"}, {"description": "Object identifier, positive integer; Catan is 13", "in": "query", "name": "objectid", "required": true, "type": "integer", "x-example": 13}, {"description": "Link type; must be one of the values verified for the object type (see boardgamegeek-taxonomy)", "enum": ["boardgame", "boardgameaccessory", "boardgameaccessoryartist", "boardgameaccessorydesigner", "boardgameartist", "boardgamecategory", "boardgamedesigner", "boardgamedeveloper", "boardgameeditor", "boardgameexpansion", "boardgamefamily", "boardgamegraphicdesigner", "boardgamehonor", "boardgameinsertdesigner", "boardgameintegration", "boardgameissue", "boardgameissueartist", "boardgameissueauthor", "boardgamemechanic", "boardgamepublisher", "boardgamesculptor", "boardgamesolodesigner", "boardgamesubdomain", "boardgameversion", "boardgameversionartist", "boardgamewriter", "cardset", "containedin", "contains", "expandsboardgame", "expandsvideogame", "languages", "reimplementation", "reimplements", "rpgartist", "rpgdesigner", "rpghonor", "rpgissuearticleauthor", "rpgissueartist", "rpgissuedesigner", "rpgissueproducer", "rpgproducer", "videogamebg", "videogamedeveloper", "videogameexpansion", "videogamefranchise", "videogamegenre", "videogamemode", "videogameplatform", "videogamepublisher", "videogameseries", "videogametheme"], "in": "query", "name": "linktype", "required": true, "type": "string", "x-example": "boardgamemechanic"}, {"description": "Page size, 1-50", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}, {"description": "Page number, 1-1000", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/links", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "required": true, "type": "string"}, {"in": "query", "name": "objectid", "required": true, "type": "integer"}, {"enum": ["boardgame", "boardgameaccessory", "boardgameaccessoryartist", "boardgameaccessorydesigner", "boardgameartist", "boardgamecategory", "boardgamedesigner", "boardgamedeveloper", "boardgameeditor", "boardgameexpansion", "boardgamefamily", "boardgamegraphicdesigner", "boardgamehonor", "boardgameinsertdesigner", "boardgameintegration", "boardgameissue", "boardgameissueartist", "boardgameissueauthor", "boardgamemechanic", "boardgamepublisher", "boardgamesculptor", "boardgamesolodesigner", "boardgamesubdomain", "boardgameversion", "boardgameversionartist", "boardgamewriter", "cardset", "containedin", "contains", "expandsboardgame", "expandsvideogame", "languages", "reimplementation", "reimplements", "rpgartist", "rpgdesigner", "rpghonor", "rpgissuearticleauthor", "rpgissueartist", "rpgissuedesigner", "rpgissueproducer", "rpgproducer", "videogamebg", "videogamedeveloper", "videogameexpansion", "videogamefranchise", "videogamegenre", "videogamemode", "videogameplatform", "videogamepublisher", "videogameseries", "videogametheme"], "in": "query", "name": "linktype", "required": true, "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}, {"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-media": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-media", "method": "GET", "params": [{"description": "BoardGameGeek item (thing) id, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}, {"description": "Media kind; defaults to image", "enum": ["image", "video", "file"], "in": "query", "name": "type", "type": "string", "x-example": "image"}, {"description": "Page size, 1-50", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}, {"description": "Page number, 1-1000", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}, {"description": "Sort order; applies to images, videos and files", "enum": ["hot", "recent"], "in": "query", "name": "sort", "type": "string", "x-example": "hot"}, {"description": "Image date interval; image only", "enum": ["alltime", "today", "twodays", "last7", "last30", "year"], "in": "query", "name": "interval", "type": "string", "x-example": "alltime"}, {"description": "Gallery filter. Images: all, game, person, creative. Videos: all, review, session, instructional, interview, unboxing, humor, other. Not valid for files.", "enum": ["all", "game", "person", "creative", "review", "session", "instructional", "interview", "unboxing", "humor", "other"], "in": "query", "name": "gallery", "type": "string", "x-example": "all"}, {"description": "Image category; image only", "enum": ["BoxFront", "BoxBack", "Components", "Customized", "Play", "Miscellaneous", "uncat"], "in": "query", "name": "tag", "type": "string"}, {"description": "Image license filter; image only", "enum": ["reuse", "commercial", "modify"], "in": "query", "name": "license", "type": "string", "x-example": "commercial"}, {"description": "Media language id from boardgamegeek_taxonomy media_video_languages/media_file_languages; video and file only", "in": "query", "name": "languageid", "type": "string", "x-example": "2184"}], "path": "/boardgamegeek/media/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["image", "video", "file"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}, {"in": "query", "name": "pageid", "type": "integer"}, {"enum": ["hot", "recent"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["alltime", "today", "twodays", "last7", "last30", "year"], "in": "query", "name": "interval", "type": "string"}, {"enum": ["all", "game", "person", "creative", "review", "session", "instructional", "interview", "unboxing", "humor", "other"], "in": "query", "name": "gallery", "type": "string"}, {"enum": ["BoxFront", "BoxBack", "Components", "Customized", "Play", "Miscellaneous", "uncat"], "in": "query", "name": "tag", "type": "string"}, {"enum": ["reuse", "commercial", "modify"], "in": "query", "name": "license", "type": "string"}, {"in": "query", "name": "languageid", "type": "string"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-recommendations", "method": "GET", "params": [{"description": "BoardGameGeek game id, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}, {"description": "Maximum number of recommendations, 1-50", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}], "path": "/boardgamegeek/recommendations/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "showcount", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-reviews": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-reviews", "method": "GET", "params": [{"description": "Object type", "enum": ["thing", "family", "person", "company", "property", "version"], "in": "path", "name": "type", "required": true, "type": "string"}, {"description": "Object identifier, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}], "path": "/boardgamegeek/reviews/{type}/{id}", "pathParams": ["type", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-taxonomy": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-taxonomy", "method": "GET", "params": [], "path": "/boardgamegeek/taxonomy", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-thread": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-thread", "method": "GET", "params": [{"description": "BoardGameGeek thread id, positive integer", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "3782789"}, {"description": "Article page number, 1-1000; the source pages articles 25 at a time", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/thread/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-threads": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-threads", "method": "GET", "params": [{"description": "Object type: thing, family, person, company, property or version. Defaults to thing.", "enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "type": "string", "x-example": "thing"}, {"description": "Object identifier, positive integer; Catan is 13", "in": "query", "name": "objectid", "required": true, "type": "integer", "x-example": 13}, {"description": "Forum id from this route's forums list; unknown ids are ignored upstream, so use a listed id", "in": "query", "name": "forumid", "type": "integer", "x-example": 65}, {"description": "Thread sort: hot, recent or active. Defaults to recent.", "enum": ["hot", "recent", "active"], "in": "query", "name": "sort", "type": "string", "x-example": "recent"}, {"description": "Page size, 1-100; the source caps it at 100", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}, {"description": "Page number, 1-1000", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/threads", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "type": "string"}, {"in": "query", "name": "objectid", "required": true, "type": "integer"}, {"in": "query", "name": "forumid", "type": "integer"}, {"enum": ["hot", "recent", "active"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}, {"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-user": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-user", "method": "GET", "params": [{"description": "BoardGameGeek numeric user id, positive integer; for example 20607", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "20607"}], "path": "/boardgamegeek/user/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-users": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-users", "method": "GET", "params": [{"description": "Exact BoardGameGeek username, case-insensitive, at most 64 characters", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "cney"}], "path": "/boardgamegeek/users", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-boardgamegeek-php/0.3.0',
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

    public function blog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-blog", $params, $responseType);
    }
    public function blogpost(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-blogpost", $params, $responseType);
    }
    public function blogposts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-blogposts", $params, $responseType);
    }
    public function blogs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-blogs", $params, $responseType);
    }
    public function cardsets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-cardsets", $params, $responseType);
    }
    public function entity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-entity", $params, $responseType);
    }
    public function game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-game", $params, $responseType);
    }
    public function geeklist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-geeklist", $params, $responseType);
    }
    public function geeklist_items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-geeklist-items", $params, $responseType);
    }
    public function geeklists(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-geeklists", $params, $responseType);
    }
    public function hotness(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-hotness", $params, $responseType);
    }
    public function links(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-links", $params, $responseType);
    }
    public function media(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-media", $params, $responseType);
    }
    public function recommendations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-recommendations", $params, $responseType);
    }
    public function reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-reviews", $params, $responseType);
    }
    public function taxonomy(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-taxonomy", $params, $responseType);
    }
    public function thread(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-thread", $params, $responseType);
    }
    public function threads(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-threads", $params, $responseType);
    }
    public function user(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-user", $params, $responseType);
    }
    public function users(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boardgamegeek-users", $params, $responseType);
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
