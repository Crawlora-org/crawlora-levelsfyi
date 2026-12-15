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

export class LevelsFyiClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cities(params: OperationParamsMap["levelsfyi-cities"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  communities(params?: OperationParamsMap["levelsfyi-communities"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  communityComments(params: OperationParamsMap["levelsfyi-community-comments"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  communityFeed(params: OperationParamsMap["levelsfyi-community-feed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  communityThread(params: OperationParamsMap["levelsfyi-community-thread"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  companiesByLevel(params?: OperationParamsMap["levelsfyi-companies-by-level"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  company(params: OperationParamsMap["levelsfyi-company"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  companyDefaultCountry(params: OperationParamsMap["levelsfyi-company-default-country"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  companySearch(params: OperationParamsMap["levelsfyi-company-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  currencies(params?: OperationParamsMap["levelsfyi-currencies"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  focusTags(params?: OperationParamsMap["levelsfyi-focus-tags"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  histogram(params: OperationParamsMap["levelsfyi-histogram"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jobFamilies(params?: OperationParamsMap["levelsfyi-job-families"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jobTitles(params?: OperationParamsMap["levelsfyi-job-titles"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  locations(params: OperationParamsMap["levelsfyi-locations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsStories(params?: OperationParamsMap["levelsfyi-news-stories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  salaries(params: OperationParamsMap["levelsfyi-salaries"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemap(params?: OperationParamsMap["levelsfyi-sitemap"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  topCompanies(params: OperationParamsMap["levelsfyi-top-companies"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cities(params: OperationParamsMap["levelsfyi-cities"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  communities(params?: OperationParamsMap["levelsfyi-communities"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  communityComments(params: OperationParamsMap["levelsfyi-community-comments"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  communityFeed(params: OperationParamsMap["levelsfyi-community-feed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  communityThread(params: OperationParamsMap["levelsfyi-community-thread"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  companiesByLevel(params?: OperationParamsMap["levelsfyi-companies-by-level"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  company(params: OperationParamsMap["levelsfyi-company"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  companyDefaultCountry(params: OperationParamsMap["levelsfyi-company-default-country"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  companySearch(params: OperationParamsMap["levelsfyi-company-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  currencies(params?: OperationParamsMap["levelsfyi-currencies"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  focusTags(params?: OperationParamsMap["levelsfyi-focus-tags"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  histogram(params: OperationParamsMap["levelsfyi-histogram"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jobFamilies(params?: OperationParamsMap["levelsfyi-job-families"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jobTitles(params?: OperationParamsMap["levelsfyi-job-titles"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  locations(params: OperationParamsMap["levelsfyi-locations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsStories(params?: OperationParamsMap["levelsfyi-news-stories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  salaries(params: OperationParamsMap["levelsfyi-salaries"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemap(params?: OperationParamsMap["levelsfyi-sitemap"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  topCompanies(params: OperationParamsMap["levelsfyi-top-companies"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  cities(...args: OperationRequestArgs<"levelsfyi-cities">): Promise<OperationResponseMap["levelsfyi-cities"]>;
  communities(...args: OperationRequestArgs<"levelsfyi-communities">): Promise<OperationResponseMap["levelsfyi-communities"]>;
  communityComments(...args: OperationRequestArgs<"levelsfyi-community-comments">): Promise<OperationResponseMap["levelsfyi-community-comments"]>;
  communityFeed(...args: OperationRequestArgs<"levelsfyi-community-feed">): Promise<OperationResponseMap["levelsfyi-community-feed"]>;
  communityThread(...args: OperationRequestArgs<"levelsfyi-community-thread">): Promise<OperationResponseMap["levelsfyi-community-thread"]>;
  companiesByLevel(...args: OperationRequestArgs<"levelsfyi-companies-by-level">): Promise<OperationResponseMap["levelsfyi-companies-by-level"]>;
  company(...args: OperationRequestArgs<"levelsfyi-company">): Promise<OperationResponseMap["levelsfyi-company"]>;
  companyDefaultCountry(...args: OperationRequestArgs<"levelsfyi-company-default-country">): Promise<OperationResponseMap["levelsfyi-company-default-country"]>;
  companySearch(...args: OperationRequestArgs<"levelsfyi-company-search">): Promise<OperationResponseMap["levelsfyi-company-search"]>;
  currencies(...args: OperationRequestArgs<"levelsfyi-currencies">): Promise<OperationResponseMap["levelsfyi-currencies"]>;
  focusTags(...args: OperationRequestArgs<"levelsfyi-focus-tags">): Promise<OperationResponseMap["levelsfyi-focus-tags"]>;
  histogram(...args: OperationRequestArgs<"levelsfyi-histogram">): Promise<OperationResponseMap["levelsfyi-histogram"]>;
  jobFamilies(...args: OperationRequestArgs<"levelsfyi-job-families">): Promise<OperationResponseMap["levelsfyi-job-families"]>;
  jobTitles(...args: OperationRequestArgs<"levelsfyi-job-titles">): Promise<OperationResponseMap["levelsfyi-job-titles"]>;
  locations(...args: OperationRequestArgs<"levelsfyi-locations">): Promise<OperationResponseMap["levelsfyi-locations"]>;
  newsStories(...args: OperationRequestArgs<"levelsfyi-news-stories">): Promise<OperationResponseMap["levelsfyi-news-stories"]>;
  salaries(...args: OperationRequestArgs<"levelsfyi-salaries">): Promise<OperationResponseMap["levelsfyi-salaries"]>;
  sitemap(...args: OperationRequestArgs<"levelsfyi-sitemap">): Promise<OperationResponseMap["levelsfyi-sitemap"]>;
  topCompanies(...args: OperationRequestArgs<"levelsfyi-top-companies">): Promise<OperationResponseMap["levelsfyi-top-companies"]>;
}
export { LevelsFyiClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default LevelsFyiClient;
