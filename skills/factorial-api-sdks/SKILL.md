---
name: factorial-api-sdks
description: >-
  Build integrations with the Factorial HR API using the official TypeScript
  (@factorialco/api-client) and Python (factorial-api-client) SDKs. Use when
  authenticating, calling endpoints, paginating list results, subscribing to
  webhooks, or typing webhook handler payloads against the Factorial API. Also
  the reference for which endpoints and resources the Factorial public API
  exposes: answer "does the API have / support X?" from its endpoint list.
---

# Factorial API SDKs

Official SDKs that wrap the Factorial public API with a domain-namespaced client,
pagination helpers, and clean auth. This skill teaches an agent how to use them
and how to work with Factorial webhooks. Generated reference data lives in
`reference/` (see [References](#references)).

- **TypeScript**: `@factorialco/api-client` (npm)
- **Python**: `factorial-api-client` (PyPI)
- **Ruby**: `factorial_api` (RubyGems)

## Install

```bash
npm install @factorialco/api-client     # TypeScript
pip install factorial-api-client          # Python
gem install factorial_api                 # Ruby
```

## Authentication

Provide **either** an API key **or** an OAuth token (or both):

| Option   | Header sent                  |
| -------- | ---------------------------- |
| `apiKey` | `x-api-key: <value>`         |
| `token`  | `Authorization: Bearer <value>` |

> The Factorial API key is JWT-formatted but is sent as `x-api-key`, **not** as a bearer token.

Credentials can be passed explicitly or read from the environment
(`FACTORIAL_API_KEY`, `FACTORIAL_TOKEN`, optional `FACTORIAL_BASE_URL`).

```ts
import { FactorialClient } from "@factorialco/api-client";
const client = new FactorialClient({ apiKey: process.env.FACTORIAL_API_KEY });
```

```python
from factorial_api_client import FactorialClient
client = FactorialClient(api_key="YOUR_KEY")   # or token="...", or from env
```

```ruby
require "factorial_api"
api = F::Api.new(api_key: ENV["FACTORIAL_API_KEY"])   # or token:, or from env
```

## Calling endpoints

The client is organized as `client.<namespace>.<resource>.<method>`. Namespaces and
resources mirror the REST path `/api/<version>/resources/<namespace>/<resource>`.

Method naming is deterministic:

| HTTP / shape                | SDK method                          |
| --------------------------- | ----------------------------------- |
| `GET` collection            | `list()` / `paginate()` / `all()`   |
| `GET` by id                 | `get(id)`                           |
| `POST` collection           | `create(body)`                      |
| `PUT`/`PATCH` by id         | `update(id, body)`                  |
| `DELETE` by id              | `delete(id)`                        |
| Custom action (e.g. `apply`)| camelCased action, e.g. `apply()`   |

```ts
const { data } = await client.employees.employees.list({
  query: { only_active: true, only_managers: false },
});
const created = await client.apiPublic.webhookSubscriptions.create({ /* body */ });
```

```python
employees = client.employees.employees.list(only_active=True, only_managers=False)
sub = client.api_public.webhook_subscriptions.create(body={...})
```

Ruby follows the same shape in `snake_case`, with required params — path,
query or form alike — as **named keywords**; optional query params go in a
`query_params:` hash and bodies under their `*_request` keyword. (The raw
low-level accessors, e.g.
`api.employees_employee.employees_employees_get(true, false)`, keep working
underneath.)

```ruby
employees = api.employees.employee.list(only_active: true, only_managers: false).data
team = api.teams.team.create(teams_teams_post_request: { name: "Platform" })
```

To discover the exact namespace/resource/method for any endpoint, consult
`reference/sdk-methods.md` (every endpoint with its TS and Ruby calls, grouped).
The [online API reference](https://apidoc.factorialhr.com/reference) has the
request and response fields.

## Is X in the public API?

`reference/sdk-methods.md` is generated from the same OpenAPI spec as the online
reference, for the API version this SDK targets, and lists **every** public
endpoint. It is the answer to "does the API have goals / shifts / …?":

1. Read its **Index** (namespace → resources) at the top.
2. Search the file for the term and its synonyms (e.g. goals → objectives, OKR,
   targets; time off → leave, absences) rather than reading it page by page.
3. Found → name the namespace, resource and SDK call. Not found → the public API
   does not offer it in this version; say so plainly.

Do not infer what the API offers from OAuth scopes: they are coarse permissions,
and a resource can sit under a broader scope. Do not fetch the online reference
to check whether something exists; this file already says.

The **OAuth scope** column of `reference/sdk-methods.md` is the scope each endpoint needs.

## Pagination

Most list endpoints use cursor pagination (the exceptions are below). One
request returns one page: `{ data: T[], meta }`, with at most **100 records**
(25 on a few resources). `meta` carries
`has_next_page`, `has_previous_page`, `start_cursor`, `end_cursor`, `total`
(records in the whole list) and `limit` (the page size applied). The API sorts
by id, ascending.

- `list()` — one page. Code that needs the whole list (to list all employees,
  for example) must not stop here: the records after the first page are lost,
  with no error.
- `paginate()` — every page, one record at a time: async iterator (TS) / sync
  generator (Python; `paginate_async()` is the async one)
- `all()` — every page, in one array/list. In Python a resource that already
  has an API action named `all` exposes this as `collect_all()` instead.
- Ruby: `paginate` (lazy Enumerator, caps via `limit:`/`max_items:`) and `all`
  on every listable resource; `F::Api.paginate { |page| ... }` wraps raw calls

```ts
// Every active employee: all pages, in one array
const everyone = await client.employees.employees.all({
  query: { only_active: true, only_managers: false },
});
for await (const emp of client.employees.employees.paginate({
  query: { only_active: true, only_managers: false },
  limit: 50,
  maxItems: 500,
})) { /* ... */ }
```

```python
# Every active employee: all pages, in one list
everyone = client.employees.employees.all(only_active=True, only_managers=False)
for emp in client.employees.employees.paginate(
    only_active=True, only_managers=False, limit=50, max_items=500
): ...
```

Pagination parameters:

| Parameter | Meaning | TypeScript | Python |
| --- | --- | --- | --- |
| `limit` | Page size, records per request (100 at most, 25 on a few resources). It does not cap the total | `paginate` / `all`: top-level option. `list`: inside `query` | `paginate` / `all`: keyword. `list()` does not take it |
| `maxItems` / `max_items` | Stop after this many records in total | `paginate` / `all` | `paginate` / `all` |
| `after_id` | Cursor: return the records after it | Set by `paginate` / `all` from `meta.end_cursor`. By hand: `after_id` inside `list()`'s `query` (untyped, needs a cast) | Set by `paginate` / `all`. `list()` does not take it |
| `before_id` | Cursor: return the records before it | Never sent by the helpers. By hand: `before_id` inside `list()`'s `query` (untyped, needs a cast) | Not available |

`limit`, `after_id` and `before_id` are not in the OpenAPI spec, so the
TypeScript `query` type does not list them (they work at runtime) and the
Python `list()` accepts only the endpoint's own filters: it always reads the
first page. `paginate()` and `all()` stop when `meta.has_next_page` is false,
and a page that fails throws / raises instead of ending the list early.

Two exceptions to the 100-record cursor page:

- **Pages of 25 records.** Three resources return at most 25 records per
  page, whatever `limit` asks for: `contracts.contracts`,
  `employeeUpdates.terminations` (Python: `employee_updates.terminations`) and
  `timeoff.allowanceStats` (Python: `timeoff.allowance_stats`). A single
  `list()` there loses the rest after 25 records, not after 100.
- **Lists the API does not paginate.** Some resources return every matching
  record in one response and ignore `limit` and `after_id`. Their `meta` has
  `paginateable: false` and a null `limit`. `attendance.shifts` is one before
  API version 2027-04-01. `list()` loses nothing there; `all()` is still the
  safe call, because it keeps working when such a list starts to page.

### High-volume retrieval

Pages are capped at **100 items** (25 on the resources above) — the default
and the server-side hard max
(see the [pagination docs](https://apidoc.factorialhr.com/docs/pagination)).
Passing a larger `limit` has no effect. Cursor pagination is sequential (page
N+1 needs page N's `end_cursor`), so `all()` on a big dataset (e.g. a full
company-month of `attendance/worked_times`) means dozens of sequential
requests. To keep request counts and latency sane:

- **Filter first.** Use the endpoint's query params (date ranges, `ids`,
  `employee_ids`, …) instead of pulling everything and filtering locally.
- **Sync incrementally.** Where an endpoint supports `updated_at`-style
  filters, fetch only what changed since your last run and cache locally —
  don't re-pull the full dataset per report.
- **Shard big pulls.** Split one large query into filtered sub-queries (by
  date window or id chunks) and run those concurrently — each sub-query still
  paginates sequentially, but wall-clock time drops. Total request count is
  unchanged, so watch rate limits.
- **Cap defensively.** Pass `max_items` / `maxItems` so a bug or unexpected
  data volume can't turn into an unbounded crawl.

There is no server-side aggregation endpoint; totals (e.g. hours per employee
per period) must be computed client-side from the raw records.

## Errors

Every SDK fails loudly on a non-2xx response (bad/expired token, wrong base URL,
server errors) instead of silently returning empty data. Each raises a typed
error carrying the status and the response body:

| SDK | Class | Status | Body |
|-----|-------|--------|------|
| TypeScript | `FactorialApiError` (extends `Error`) | `status` | `body` (parsed), plus `method`, `url` |
| Python | `UnexpectedStatus` | `status_code` | `content` (bytes) |
| Ruby | `F::Api::ApiError` | `code` | `response_body` |

```ts
// TypeScript — results have no `error` field; failures throw.
import { FactorialApiError } from "@factorialco/api-client";
try {
  const { data } = await client.employees.employees.get({ path: { id: "42" } });
} catch (err) {
  if (err instanceof FactorialApiError) console.error(err.status, err.url, err.body);
  else throw err; // transport failure (DNS/connection), not an HTTP response
}
```

```python
# Python
from factorial_api_client.generated.errors import UnexpectedStatus
try:
    employees = client.employees.employees.list(only_active=True, only_managers=False)
except UnexpectedStatus as e:
    print(e.status_code, e.content)
```

```ruby
# Ruby
begin
  api.employees.employee.list
rescue F::Api::ApiError => e
  puts e.code, e.response_body
end
```

## API versioning

The SDK targets a specific Factorial API date version (e.g. `2026-04-01`), pinned
by the SDK's major version. Newer API versions ship as new SDK majors.

## Webhooks

Webhooks are HTTP POSTs Factorial sends to your `target_url` when an event happens.

**How delivery works**

- You create a **webhook subscription** for a `subscription_type` (e.g.
  `ats/application/create`), pointing at a `target_url`, with your `company_id`.
- When the event fires, Factorial sends a `POST` to `target_url`. **The payload is
  the resource object at the top level** — it is *not* wrapped in a `{ type, data }`
  envelope. Use a distinct URL per event if you need to tell them apart easily.
- If you set a `challenge` when subscribing, Factorial echoes it back in the
  `x-factorial-wh-challenge` request header so you can verify the source.
- Optional author headers `x-factorial-author-id` / `x-factorial-author-type`
  (`employee` or `company`) identify who triggered the event, when safe to expose.
- **Retry policy**: up to 20 retries over 48h; after that the subscription is
  disabled and you are emailed. Re-enable with a `PUT { enabled: true }`.

**Manage subscriptions via the SDK**

```ts
await client.apiPublic.webhookSubscriptions.create({
  subscription_type: "ats/application/create",
  target_url: "https://example.com/webhooks/factorial",
  challenge: "a-secret-you-choose",
  company_id: 55,
});
```

```python
client.api_public.webhook_subscription.create(body={
    "subscription_type": "ats/application/create",
    "target_url": "https://example.com/webhooks/factorial",
    "challenge": "a-secret-you-choose",
    "company_id": 55,
})
```

**Type the handler payload** with the exported webhook types:

```ts
import type { AtsApplicationCreateWebhook, WebhookPayloadMap, WebhookSubscriptionType }
  from "@factorialco/api-client";

// Direct alias
function onApplicationCreated(payload: AtsApplicationCreateWebhook) { /* ... */ }

// Typed dispatch keyed on the runtime subscription_type
function handle<T extends WebhookSubscriptionType>(type: T, payload: WebhookPayloadMap[T]) { /* ... */ }
```

```python
from factorial_api_client import AtsApplicationCreateWebhook, WEBHOOK_PAYLOAD_TYPES

def on_application_created(payload: AtsApplicationCreateWebhook) -> None: ...

# Runtime lookup of the model class for a subscription_type
model_cls = WEBHOOK_PAYLOAD_TYPES["ats/application/create"]
```

The full list of events, their `subscription_type`, and payload fields is in
`reference/webhooks.md`.

## References

Generated, SDK-specific lookup tables (consult these for exact names/shapes):

- `reference/webhooks.md` — every webhook event, its `subscription_type`, and payload fields.
- `reference/sdk-methods.md` — every REST endpoint grouped by namespace/resource, with the SDK call.
  The source of truth for which endpoints exist (see [Is X in the public API?](#is-x-in-the-public-api)).

For prose guides (OAuth flows, API keys, versioning, webhook policies, etc.) and the exact
request/response fields, use the live docs:

- Getting started: <https://apidoc.factorialhr.com/docs/getting-started>
- Full API reference: <https://apidoc.factorialhr.com/reference>
