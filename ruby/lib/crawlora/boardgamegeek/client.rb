require "json"
require "net/http"
require "uri"

module Crawlora
  module Boardgamegeek
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"boardgamegeek-blog": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-blog", "method": "GET", "params": [{"description": "BoardGameGeek blog id, positive integer; the BoardGameGeek Blog is 1", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "1"}], "path": "/boardgamegeek/blog/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-blogpost": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-blogpost", "method": "GET", "params": [{"description": "BoardGameGeek blog post id, positive integer from boardgamegeek_blogposts", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "194175"}], "path": "/boardgamegeek/blogpost/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-blogposts": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-blogposts", "method": "GET", "params": [{"description": "Post sort: recent (default) or hot", "enum": ["recent", "hot"], "in": "query", "name": "sort", "type": "string"}, {"description": "Optional blogger id (a post creator id), positive integer; lists only that blogger's recent posts", "in": "query", "name": "bloggerid", "type": "integer", "x-example": 20607}], "path": "/boardgamegeek/blogposts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["recent", "hot"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "bloggerid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-blogs": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-blogs", "method": "GET", "params": [{"description": "Directory sort: active (recently updated, default) or recent (newly created)", "enum": ["active", "recent"], "in": "query", "name": "sort", "type": "string"}, {"description": "Page number, 1-1000; the source pages 25 blogs at a time and has about 248 pages", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/blogs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["active", "recent"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-cardsets": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-cardsets", "method": "GET", "params": [{"description": "BoardGameGeek game id, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}], "path": "/boardgamegeek/cardsets/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-entity": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-entity", "method": "GET", "params": [{"description": "Entity object type", "enum": ["family", "person", "company", "property", "version"], "in": "path", "name": "type", "required": true, "type": "string"}, {"description": "BoardGameGeek entity id, positive integer; the Catan family is 3", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "3"}], "path": "/boardgamegeek/entity/{type}/{id}", "pathParams": ["type", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-game": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-game", "method": "GET", "params": [{"description": "BoardGameGeek game (thing) id, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}], "path": "/boardgamegeek/game/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-geeklist": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-geeklist", "method": "GET", "params": [{"description": "BoardGameGeek geeklist id, positive integer", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "387123"}], "path": "/boardgamegeek/geeklist/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-geeklist-items": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-geeklist-items", "method": "GET", "params": [{"description": "BoardGameGeek geeklist id, positive integer", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "387123"}, {"description": "Entry page number, 1-1000; the source pages entries 25 at a time", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/geeklist/{id}/items", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-geeklists": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-geeklists", "method": "GET", "params": [{"description": "Object type: thing, family, person, company, property or version. Defaults to thing.", "enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "type": "string", "x-example": "thing"}, {"description": "Object identifier, positive integer; Catan is 13", "in": "query", "name": "objectid", "required": true, "type": "integer", "x-example": 13}, {"description": "Category filter: all, trade or general. Defaults to general.", "enum": ["all", "trade", "general"], "in": "query", "name": "category", "type": "string", "x-example": "general"}, {"description": "Sort: hot or recent. Defaults to hot.", "enum": ["hot", "recent"], "in": "query", "name": "sort", "type": "string", "x-example": "hot"}, {"description": "Page size, 1-50", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}, {"description": "Page number, 1-1000", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/geeklists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "type": "string"}, {"in": "query", "name": "objectid", "required": true, "type": "integer"}, {"enum": ["all", "trade", "general"], "in": "query", "name": "category", "type": "string"}, {"enum": ["hot", "recent"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}, {"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-hotness": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-hotness", "method": "GET", "params": [{"description": "Object type; one of thing (games), person or company", "enum": ["thing", "person", "company"], "in": "query", "name": "objecttype", "type": "string", "x-example": "thing"}, {"description": "Requested list length, 1-50; the source caps the list at 50", "in": "query", "name": "showcount", "type": "integer", "x-example": 50}], "path": "/boardgamegeek/hotness", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["thing", "person", "company"], "in": "query", "name": "objecttype", "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-links": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-links", "method": "GET", "params": [{"description": "Canonical object type that owns the links", "enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "required": true, "type": "string", "x-example": "thing"}, {"description": "Object identifier, positive integer; Catan is 13", "in": "query", "name": "objectid", "required": true, "type": "integer", "x-example": 13}, {"description": "Link type; must be one of the values verified for the object type (see boardgamegeek-taxonomy)", "enum": ["boardgame", "boardgameaccessory", "boardgameaccessoryartist", "boardgameaccessorydesigner", "boardgameartist", "boardgamecategory", "boardgamedesigner", "boardgamedeveloper", "boardgameeditor", "boardgameexpansion", "boardgamefamily", "boardgamegraphicdesigner", "boardgamehonor", "boardgameinsertdesigner", "boardgameintegration", "boardgameissue", "boardgameissueartist", "boardgameissueauthor", "boardgamemechanic", "boardgamepublisher", "boardgamesculptor", "boardgamesolodesigner", "boardgamesubdomain", "boardgameversion", "boardgameversionartist", "boardgamewriter", "cardset", "containedin", "contains", "expandsboardgame", "expandsvideogame", "languages", "reimplementation", "reimplements", "rpgartist", "rpgdesigner", "rpghonor", "rpgissuearticleauthor", "rpgissueartist", "rpgissuedesigner", "rpgissueproducer", "rpgproducer", "videogamebg", "videogamedeveloper", "videogameexpansion", "videogamefranchise", "videogamegenre", "videogamemode", "videogameplatform", "videogamepublisher", "videogameseries", "videogametheme"], "in": "query", "name": "linktype", "required": true, "type": "string", "x-example": "boardgamemechanic"}, {"description": "Page size, 1-50", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}, {"description": "Page number, 1-1000", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/links", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "required": true, "type": "string"}, {"in": "query", "name": "objectid", "required": true, "type": "integer"}, {"enum": ["boardgame", "boardgameaccessory", "boardgameaccessoryartist", "boardgameaccessorydesigner", "boardgameartist", "boardgamecategory", "boardgamedesigner", "boardgamedeveloper", "boardgameeditor", "boardgameexpansion", "boardgamefamily", "boardgamegraphicdesigner", "boardgamehonor", "boardgameinsertdesigner", "boardgameintegration", "boardgameissue", "boardgameissueartist", "boardgameissueauthor", "boardgamemechanic", "boardgamepublisher", "boardgamesculptor", "boardgamesolodesigner", "boardgamesubdomain", "boardgameversion", "boardgameversionartist", "boardgamewriter", "cardset", "containedin", "contains", "expandsboardgame", "expandsvideogame", "languages", "reimplementation", "reimplements", "rpgartist", "rpgdesigner", "rpghonor", "rpgissuearticleauthor", "rpgissueartist", "rpgissuedesigner", "rpgissueproducer", "rpgproducer", "videogamebg", "videogamedeveloper", "videogameexpansion", "videogamefranchise", "videogamegenre", "videogamemode", "videogameplatform", "videogamepublisher", "videogameseries", "videogametheme"], "in": "query", "name": "linktype", "required": true, "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}, {"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-media": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-media", "method": "GET", "params": [{"description": "BoardGameGeek item (thing) id, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}, {"description": "Media kind; defaults to image", "enum": ["image", "video", "file"], "in": "query", "name": "type", "type": "string", "x-example": "image"}, {"description": "Page size, 1-50", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}, {"description": "Page number, 1-1000", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}, {"description": "Sort order; applies to images, videos and files", "enum": ["hot", "recent"], "in": "query", "name": "sort", "type": "string", "x-example": "hot"}, {"description": "Image date interval; image only", "enum": ["alltime", "today", "twodays", "last7", "last30", "year"], "in": "query", "name": "interval", "type": "string", "x-example": "alltime"}, {"description": "Gallery filter. Images: all, game, person, creative. Videos: all, review, session, instructional, interview, unboxing, humor, other. Not valid for files.", "enum": ["all", "game", "person", "creative", "review", "session", "instructional", "interview", "unboxing", "humor", "other"], "in": "query", "name": "gallery", "type": "string", "x-example": "all"}, {"description": "Image category; image only", "enum": ["BoxFront", "BoxBack", "Components", "Customized", "Play", "Miscellaneous", "uncat"], "in": "query", "name": "tag", "type": "string"}, {"description": "Image license filter; image only", "enum": ["reuse", "commercial", "modify"], "in": "query", "name": "license", "type": "string", "x-example": "commercial"}, {"description": "Media language id from boardgamegeek_taxonomy media_video_languages/media_file_languages; video and file only", "in": "query", "name": "languageid", "type": "string", "x-example": "2184"}], "path": "/boardgamegeek/media/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["image", "video", "file"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}, {"in": "query", "name": "pageid", "type": "integer"}, {"enum": ["hot", "recent"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["alltime", "today", "twodays", "last7", "last30", "year"], "in": "query", "name": "interval", "type": "string"}, {"enum": ["all", "game", "person", "creative", "review", "session", "instructional", "interview", "unboxing", "humor", "other"], "in": "query", "name": "gallery", "type": "string"}, {"enum": ["BoxFront", "BoxBack", "Components", "Customized", "Play", "Miscellaneous", "uncat"], "in": "query", "name": "tag", "type": "string"}, {"enum": ["reuse", "commercial", "modify"], "in": "query", "name": "license", "type": "string"}, {"in": "query", "name": "languageid", "type": "string"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-recommendations", "method": "GET", "params": [{"description": "BoardGameGeek game id, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}, {"description": "Maximum number of recommendations, 1-50", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}], "path": "/boardgamegeek/recommendations/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "showcount", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-reviews": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-reviews", "method": "GET", "params": [{"description": "Object type", "enum": ["thing", "family", "person", "company", "property", "version"], "in": "path", "name": "type", "required": true, "type": "string"}, {"description": "Object identifier, positive integer; Catan is 13", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "13"}], "path": "/boardgamegeek/reviews/{type}/{id}", "pathParams": ["type", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-taxonomy": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-taxonomy", "method": "GET", "params": [], "path": "/boardgamegeek/taxonomy", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-thread": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-thread", "method": "GET", "params": [{"description": "BoardGameGeek thread id, positive integer", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "3782789"}, {"description": "Article page number, 1-1000; the source pages articles 25 at a time", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/thread/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-threads": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-threads", "method": "GET", "params": [{"description": "Object type: thing, family, person, company, property or version. Defaults to thing.", "enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "type": "string", "x-example": "thing"}, {"description": "Object identifier, positive integer; Catan is 13", "in": "query", "name": "objectid", "required": true, "type": "integer", "x-example": 13}, {"description": "Forum id from this route's forums list; unknown ids are ignored upstream, so use a listed id", "in": "query", "name": "forumid", "type": "integer", "x-example": 65}, {"description": "Thread sort: hot, recent or active. Defaults to recent.", "enum": ["hot", "recent", "active"], "in": "query", "name": "sort", "type": "string", "x-example": "recent"}, {"description": "Page size, 1-100; the source caps it at 100", "in": "query", "name": "showcount", "type": "integer", "x-example": 25}, {"description": "Page number, 1-1000", "in": "query", "name": "pageid", "type": "integer", "x-example": 1}], "path": "/boardgamegeek/threads", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["thing", "family", "person", "company", "property", "version"], "in": "query", "name": "objecttype", "type": "string"}, {"in": "query", "name": "objectid", "required": true, "type": "integer"}, {"in": "query", "name": "forumid", "type": "integer"}, {"enum": ["hot", "recent", "active"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "showcount", "type": "integer"}, {"in": "query", "name": "pageid", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boardgamegeek-user": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-user", "method": "GET", "params": [{"description": "BoardGameGeek numeric user id, positive integer; for example 20607", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "20607"}], "path": "/boardgamegeek/user/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boardgamegeek-users": {"bodyParam": null, "bodyRequired": false, "id": "boardgamegeek-users", "method": "GET", "params": [{"description": "Exact BoardGameGeek username, case-insensitive, at most 64 characters", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "cney"}], "path": "/boardgamegeek/users", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["boardgamegeek-blog", "boardgamegeek-blogpost", "boardgamegeek-blogposts", "boardgamegeek-blogs", "boardgamegeek-cardsets", "boardgamegeek-entity", "boardgamegeek-game", "boardgamegeek-geeklist", "boardgamegeek-geeklist-items", "boardgamegeek-geeklists", "boardgamegeek-hotness", "boardgamegeek-links", "boardgamegeek-media", "boardgamegeek-recommendations", "boardgamegeek-reviews", "boardgamegeek-taxonomy", "boardgamegeek-thread", "boardgamegeek-threads", "boardgamegeek-user", "boardgamegeek-users"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-boardgamegeek-ruby/0.3.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('blog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-blog', params, response_type: response_type)
      end
      define_method('blogpost') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-blogpost', params, response_type: response_type)
      end
      define_method('blogposts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-blogposts', params, response_type: response_type)
      end
      define_method('blogs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-blogs', params, response_type: response_type)
      end
      define_method('cardsets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-cardsets', params, response_type: response_type)
      end
      define_method('entity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-entity', params, response_type: response_type)
      end
      define_method('game') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-game', params, response_type: response_type)
      end
      define_method('geeklist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-geeklist', params, response_type: response_type)
      end
      define_method('geeklist_items') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-geeklist-items', params, response_type: response_type)
      end
      define_method('geeklists') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-geeklists', params, response_type: response_type)
      end
      define_method('hotness') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-hotness', params, response_type: response_type)
      end
      define_method('links') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-links', params, response_type: response_type)
      end
      define_method('media') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-media', params, response_type: response_type)
      end
      define_method('recommendations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-recommendations', params, response_type: response_type)
      end
      define_method('reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-reviews', params, response_type: response_type)
      end
      define_method('taxonomy') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-taxonomy', params, response_type: response_type)
      end
      define_method('thread') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-thread', params, response_type: response_type)
      end
      define_method('threads') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-threads', params, response_type: response_type)
      end
      define_method('user') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-user', params, response_type: response_type)
      end
      define_method('users') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boardgamegeek-users', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
