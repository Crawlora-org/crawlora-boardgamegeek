require_relative "lib/crawlora/boardgamegeek/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-boardgamegeek"
  spec.version = Crawlora::Boardgamegeek::VERSION
  spec.summary = "BoardGameGeek API client for Crawlora (20 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted BoardGameGeek API. Access public game, geeklist, review, thread, and taxonomy data. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boardgamegeek-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-boardgamegeek", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-boardgamegeek/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
