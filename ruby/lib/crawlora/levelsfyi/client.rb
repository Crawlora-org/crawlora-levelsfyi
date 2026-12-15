require "json"
require "net/http"
require "uri"

module Crawlora
  module Levelsfyi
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
      {"levelsfyi-cities": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-cities", "method": "GET", "params": [{"description": "City name or prefix, 1 to 80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "seattle"}], "path": "/levelsfyi/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-communities": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-communities", "method": "GET", "params": [], "path": "/levelsfyi/communities", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-community-comments": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-community-comments", "method": "GET", "params": [{"description": "Thread id from levelsfyi-community-feed", "in": "query", "name": "thread_id", "required": true, "type": "integer", "x-example": 12477}, {"description": "Comment ranking by reaction count", "enum": ["DESC", "ASC"], "in": "query", "name": "order", "type": "string", "x-example": "DESC"}, {"description": "Top-level comments to return, 1 to 100; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}], "path": "/levelsfyi/community-comments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "thread_id", "required": true, "type": "integer"}, {"enum": ["DESC", "ASC"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "levelsfyi-community-feed": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-community-feed", "method": "GET", "params": [{"description": "Feed ordering", "enum": ["trending", "new", "relevance", "topOfLastMonth"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "trending"}, {"description": "Community id from levelsfyi-communities", "in": "query", "name": "community_id", "type": "integer", "x-example": 5419}, {"description": "Text search, 1 to 100 characters; required when type is relevance", "in": "query", "name": "search", "type": "string", "x-example": "amazon"}, {"description": "Threads to return, 1 to 10; defaults to 10", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"collectionFormat": "csv", "description": "Thread ids already read, comma-separated, at most 300; the source removes them from its result set and total", "in": "query", "items": {"type": "integer"}, "name": "skip_thread_ids", "type": "array", "x-example": 12605}], "path": "/levelsfyi/community-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["trending", "new", "relevance", "topOfLastMonth"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "community_id", "type": "integer"}, {"in": "query", "name": "search", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"collectionFormat": "csv", "in": "query", "name": "skip_thread_ids", "type": "array"}], "security": ["ApiKeyAuth"]}, "levelsfyi-community-thread": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-community-thread", "method": "GET", "params": [{"description": "Thread id from levelsfyi-community-feed", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 12597}], "path": "/levelsfyi/community-thread", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "levelsfyi-companies-by-level": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-companies-by-level", "method": "GET", "params": [{"description": "Job family slug from levelsfyi-job-families; omit for every family", "in": "query", "name": "job_family_slug", "type": "string", "x-example": "software-engineer"}], "path": "/levelsfyi/companies-by-level", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "job_family_slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-company": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-company", "method": "GET", "params": [{"description": "Company slug, for example google", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "google"}], "path": "/levelsfyi/company", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-company-default-country": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-company-default-country", "method": "GET", "params": [{"description": "Company slug from levelsfyi-company-search", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "google"}], "path": "/levelsfyi/company-default-country", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-company-search": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-company-search", "method": "GET", "params": [{"description": "Company name or prefix, 1 to 80 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "goog"}], "path": "/levelsfyi/company-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-currencies": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-currencies", "method": "GET", "params": [], "path": "/levelsfyi/currencies", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-focus-tags": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-focus-tags", "method": "GET", "params": [], "path": "/levelsfyi/focus-tags", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-histogram": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-histogram", "method": "GET", "params": [{"description": "Job family slug from levelsfyi-job-families", "in": "query", "name": "job_family_slug", "required": true, "type": "string", "x-example": "software-engineer"}, {"description": "Location slug from levelsfyi-locations", "in": "query", "name": "location_slug", "required": true, "type": "string", "x-example": "united-states"}], "path": "/levelsfyi/histogram", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "job_family_slug", "required": true, "type": "string"}, {"in": "query", "name": "location_slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-job-families": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-job-families", "method": "GET", "params": [], "path": "/levelsfyi/job-families", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-job-titles": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-job-titles", "method": "GET", "params": [], "path": "/levelsfyi/job-titles", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "levelsfyi-locations": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-locations", "method": "GET", "params": [{"description": "Comma-separated location slugs, up to 20, for example united-states", "in": "query", "name": "slugs", "required": true, "type": "string", "x-example": "united-states"}], "path": "/levelsfyi/locations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slugs", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-news-stories": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-news-stories", "method": "GET", "params": [{"description": "Stories to return, 1 to 100; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Stories to skip from the start of the list; defaults to 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/levelsfyi/news-stories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "levelsfyi-salaries": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-salaries", "method": "GET", "params": [{"description": "Job family slug from levelsfyi-job-families", "in": "query", "name": "job_family_slug", "required": true, "type": "string", "x-example": "software-engineer"}, {"description": "Comma-separated country ids from levelsfyi-locations; omit for no country filter", "in": "query", "name": "country_ids", "type": "string", "x-example": "254"}, {"description": "ISO-4217 currency code from levelsfyi-currencies; defaults to USD", "in": "query", "name": "currency", "type": "string", "x-example": "USD"}, {"description": "Restrict to one company slug from levelsfyi-company-search", "in": "query", "name": "company_slug", "type": "string", "x-example": "google"}, {"description": "Restrict to one focus tag slug from levelsfyi-focus-tags", "in": "query", "name": "focus_tag_slug", "type": "string", "x-example": "ic-packaging"}, {"description": "Rows to return, 1 to 20; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/levelsfyi/salaries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "job_family_slug", "required": true, "type": "string"}, {"in": "query", "name": "country_ids", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}, {"in": "query", "name": "company_slug", "type": "string"}, {"in": "query", "name": "focus_tag_slug", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "levelsfyi-sitemap": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-sitemap", "method": "GET", "params": [{"description": "Exact Levels.fyi sitemap link from a prior response; defaults to the root index", "in": "query", "name": "url", "type": "string", "x-example": "https://www.levels.fyi/sitemaps/companies-sitemap.xml"}], "path": "/levelsfyi/sitemap", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "levelsfyi-top-companies": {"bodyParam": null, "bodyRequired": false, "id": "levelsfyi-top-companies", "method": "GET", "params": [{"description": "Job family slug from levelsfyi-job-families", "in": "query", "name": "job_family_slug", "required": true, "type": "string", "x-example": "software-engineer"}, {"description": "Country id from levelsfyi-locations, for example 254 for United States", "in": "query", "name": "country_id", "required": true, "type": "integer", "x-example": 254}], "path": "/levelsfyi/top-companies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "job_family_slug", "required": true, "type": "string"}, {"in": "query", "name": "country_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["levelsfyi-cities", "levelsfyi-communities", "levelsfyi-community-comments", "levelsfyi-community-feed", "levelsfyi-community-thread", "levelsfyi-companies-by-level", "levelsfyi-company", "levelsfyi-company-default-country", "levelsfyi-company-search", "levelsfyi-currencies", "levelsfyi-focus-tags", "levelsfyi-histogram", "levelsfyi-job-families", "levelsfyi-job-titles", "levelsfyi-locations", "levelsfyi-news-stories", "levelsfyi-salaries", "levelsfyi-sitemap", "levelsfyi-top-companies"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-levelsfyi-ruby/0.1.0", transport: nil)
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

            define_method('cities') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-cities', params, response_type: response_type)
      end
      define_method('communities') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-communities', params, response_type: response_type)
      end
      define_method('community_comments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-community-comments', params, response_type: response_type)
      end
      define_method('community_feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-community-feed', params, response_type: response_type)
      end
      define_method('community_thread') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-community-thread', params, response_type: response_type)
      end
      define_method('companies_by_level') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-companies-by-level', params, response_type: response_type)
      end
      define_method('company') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-company', params, response_type: response_type)
      end
      define_method('company_default_country') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-company-default-country', params, response_type: response_type)
      end
      define_method('company_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-company-search', params, response_type: response_type)
      end
      define_method('currencies') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-currencies', params, response_type: response_type)
      end
      define_method('focus_tags') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-focus-tags', params, response_type: response_type)
      end
      define_method('histogram') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-histogram', params, response_type: response_type)
      end
      define_method('job_families') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-job-families', params, response_type: response_type)
      end
      define_method('job_titles') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-job-titles', params, response_type: response_type)
      end
      define_method('locations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-locations', params, response_type: response_type)
      end
      define_method('news_stories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-news-stories', params, response_type: response_type)
      end
      define_method('salaries') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-salaries', params, response_type: response_type)
      end
      define_method('sitemap') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-sitemap', params, response_type: response_type)
      end
      define_method('top_companies') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('levelsfyi-top-companies', params, response_type: response_type)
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
