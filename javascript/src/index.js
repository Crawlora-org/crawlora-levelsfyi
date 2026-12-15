import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class LevelsFyiClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-levelsfyi-js/0.1.0" });
    this["cities"] = (...args) => this.request("levelsfyi-cities", ...args);
    this["communities"] = (...args) => this.request("levelsfyi-communities", ...args);
    this["communityComments"] = (...args) => this.request("levelsfyi-community-comments", ...args);
    this["communityFeed"] = (...args) => this.request("levelsfyi-community-feed", ...args);
    this["communityThread"] = (...args) => this.request("levelsfyi-community-thread", ...args);
    this["companiesByLevel"] = (...args) => this.request("levelsfyi-companies-by-level", ...args);
    this["company"] = (...args) => this.request("levelsfyi-company", ...args);
    this["companyDefaultCountry"] = (...args) => this.request("levelsfyi-company-default-country", ...args);
    this["companySearch"] = (...args) => this.request("levelsfyi-company-search", ...args);
    this["currencies"] = (...args) => this.request("levelsfyi-currencies", ...args);
    this["focusTags"] = (...args) => this.request("levelsfyi-focus-tags", ...args);
    this["histogram"] = (...args) => this.request("levelsfyi-histogram", ...args);
    this["jobFamilies"] = (...args) => this.request("levelsfyi-job-families", ...args);
    this["jobTitles"] = (...args) => this.request("levelsfyi-job-titles", ...args);
    this["locations"] = (...args) => this.request("levelsfyi-locations", ...args);
    this["newsStories"] = (...args) => this.request("levelsfyi-news-stories", ...args);
    this["salaries"] = (...args) => this.request("levelsfyi-salaries", ...args);
    this["sitemap"] = (...args) => this.request("levelsfyi-sitemap", ...args);
    this["topCompanies"] = (...args) => this.request("levelsfyi-top-companies", ...args);
  }
}

export { LevelsFyiClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default LevelsFyiClient;
