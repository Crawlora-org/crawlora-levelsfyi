require_relative "lib/crawlora/levelsfyi/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-levelsfyi"
  spec.version = Crawlora::Levelsfyi::VERSION
  spec.summary = "Levels.fyi API client for Crawlora (19 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Levels.fyi API. Access salary benchmarks, company levels, job families, and public community threads. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=levelsfyi-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-levelsfyi", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-levelsfyi/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
