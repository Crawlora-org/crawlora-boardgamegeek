import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class BoardGameGeekClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-boardgamegeek-js/0.3.0" });
    this["blog"] = (...args) => this.request("boardgamegeek-blog", ...args);
    this["blogpost"] = (...args) => this.request("boardgamegeek-blogpost", ...args);
    this["blogposts"] = (...args) => this.request("boardgamegeek-blogposts", ...args);
    this["blogs"] = (...args) => this.request("boardgamegeek-blogs", ...args);
    this["cardsets"] = (...args) => this.request("boardgamegeek-cardsets", ...args);
    this["entity"] = (...args) => this.request("boardgamegeek-entity", ...args);
    this["game"] = (...args) => this.request("boardgamegeek-game", ...args);
    this["geeklist"] = (...args) => this.request("boardgamegeek-geeklist", ...args);
    this["geeklistItems"] = (...args) => this.request("boardgamegeek-geeklist-items", ...args);
    this["geeklists"] = (...args) => this.request("boardgamegeek-geeklists", ...args);
    this["hotness"] = (...args) => this.request("boardgamegeek-hotness", ...args);
    this["links"] = (...args) => this.request("boardgamegeek-links", ...args);
    this["media"] = (...args) => this.request("boardgamegeek-media", ...args);
    this["recommendations"] = (...args) => this.request("boardgamegeek-recommendations", ...args);
    this["reviews"] = (...args) => this.request("boardgamegeek-reviews", ...args);
    this["taxonomy"] = (...args) => this.request("boardgamegeek-taxonomy", ...args);
    this["thread"] = (...args) => this.request("boardgamegeek-thread", ...args);
    this["threads"] = (...args) => this.request("boardgamegeek-threads", ...args);
    this["user"] = (...args) => this.request("boardgamegeek-user", ...args);
    this["users"] = (...args) => this.request("boardgamegeek-users", ...args);
  }
}

export { BoardGameGeekClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.3.0";
export default BoardGameGeekClient;
