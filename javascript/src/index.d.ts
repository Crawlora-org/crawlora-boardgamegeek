import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class BoardGameGeekClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  blog(params: OperationParamsMap["boardgamegeek-blog"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  blogpost(params: OperationParamsMap["boardgamegeek-blogpost"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  blogposts(params?: OperationParamsMap["boardgamegeek-blogposts"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  blogs(params?: OperationParamsMap["boardgamegeek-blogs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardsets(params: OperationParamsMap["boardgamegeek-cardsets"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  entity(params: OperationParamsMap["boardgamegeek-entity"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  game(params: OperationParamsMap["boardgamegeek-game"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  geeklist(params: OperationParamsMap["boardgamegeek-geeklist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  geeklistItems(params: OperationParamsMap["boardgamegeek-geeklist-items"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  geeklists(params: OperationParamsMap["boardgamegeek-geeklists"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hotness(params?: OperationParamsMap["boardgamegeek-hotness"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  links(params: OperationParamsMap["boardgamegeek-links"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  media(params: OperationParamsMap["boardgamegeek-media"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  recommendations(params: OperationParamsMap["boardgamegeek-recommendations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  reviews(params: OperationParamsMap["boardgamegeek-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  taxonomy(params?: OperationParamsMap["boardgamegeek-taxonomy"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  thread(params: OperationParamsMap["boardgamegeek-thread"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  threads(params: OperationParamsMap["boardgamegeek-threads"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  user(params: OperationParamsMap["boardgamegeek-user"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  users(params: OperationParamsMap["boardgamegeek-users"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  blog(params: OperationParamsMap["boardgamegeek-blog"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  blogpost(params: OperationParamsMap["boardgamegeek-blogpost"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  blogposts(params?: OperationParamsMap["boardgamegeek-blogposts"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  blogs(params?: OperationParamsMap["boardgamegeek-blogs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardsets(params: OperationParamsMap["boardgamegeek-cardsets"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  entity(params: OperationParamsMap["boardgamegeek-entity"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  game(params: OperationParamsMap["boardgamegeek-game"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  geeklist(params: OperationParamsMap["boardgamegeek-geeklist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  geeklistItems(params: OperationParamsMap["boardgamegeek-geeklist-items"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  geeklists(params: OperationParamsMap["boardgamegeek-geeklists"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hotness(params?: OperationParamsMap["boardgamegeek-hotness"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  links(params: OperationParamsMap["boardgamegeek-links"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  media(params: OperationParamsMap["boardgamegeek-media"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  recommendations(params: OperationParamsMap["boardgamegeek-recommendations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  reviews(params: OperationParamsMap["boardgamegeek-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  taxonomy(params?: OperationParamsMap["boardgamegeek-taxonomy"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  thread(params: OperationParamsMap["boardgamegeek-thread"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  threads(params: OperationParamsMap["boardgamegeek-threads"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  user(params: OperationParamsMap["boardgamegeek-user"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  users(params: OperationParamsMap["boardgamegeek-users"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  blog(...args: OperationRequestArgs<"boardgamegeek-blog">): Promise<OperationResponseMap["boardgamegeek-blog"]>;
  blogpost(...args: OperationRequestArgs<"boardgamegeek-blogpost">): Promise<OperationResponseMap["boardgamegeek-blogpost"]>;
  blogposts(...args: OperationRequestArgs<"boardgamegeek-blogposts">): Promise<OperationResponseMap["boardgamegeek-blogposts"]>;
  blogs(...args: OperationRequestArgs<"boardgamegeek-blogs">): Promise<OperationResponseMap["boardgamegeek-blogs"]>;
  cardsets(...args: OperationRequestArgs<"boardgamegeek-cardsets">): Promise<OperationResponseMap["boardgamegeek-cardsets"]>;
  entity(...args: OperationRequestArgs<"boardgamegeek-entity">): Promise<OperationResponseMap["boardgamegeek-entity"]>;
  game(...args: OperationRequestArgs<"boardgamegeek-game">): Promise<OperationResponseMap["boardgamegeek-game"]>;
  geeklist(...args: OperationRequestArgs<"boardgamegeek-geeklist">): Promise<OperationResponseMap["boardgamegeek-geeklist"]>;
  geeklistItems(...args: OperationRequestArgs<"boardgamegeek-geeklist-items">): Promise<OperationResponseMap["boardgamegeek-geeklist-items"]>;
  geeklists(...args: OperationRequestArgs<"boardgamegeek-geeklists">): Promise<OperationResponseMap["boardgamegeek-geeklists"]>;
  hotness(...args: OperationRequestArgs<"boardgamegeek-hotness">): Promise<OperationResponseMap["boardgamegeek-hotness"]>;
  links(...args: OperationRequestArgs<"boardgamegeek-links">): Promise<OperationResponseMap["boardgamegeek-links"]>;
  media(...args: OperationRequestArgs<"boardgamegeek-media">): Promise<OperationResponseMap["boardgamegeek-media"]>;
  recommendations(...args: OperationRequestArgs<"boardgamegeek-recommendations">): Promise<OperationResponseMap["boardgamegeek-recommendations"]>;
  reviews(...args: OperationRequestArgs<"boardgamegeek-reviews">): Promise<OperationResponseMap["boardgamegeek-reviews"]>;
  taxonomy(...args: OperationRequestArgs<"boardgamegeek-taxonomy">): Promise<OperationResponseMap["boardgamegeek-taxonomy"]>;
  thread(...args: OperationRequestArgs<"boardgamegeek-thread">): Promise<OperationResponseMap["boardgamegeek-thread"]>;
  threads(...args: OperationRequestArgs<"boardgamegeek-threads">): Promise<OperationResponseMap["boardgamegeek-threads"]>;
  user(...args: OperationRequestArgs<"boardgamegeek-user">): Promise<OperationResponseMap["boardgamegeek-user"]>;
  users(...args: OperationRequestArgs<"boardgamegeek-users">): Promise<OperationResponseMap["boardgamegeek-users"]>;
}
export { BoardGameGeekClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default BoardGameGeekClient;
