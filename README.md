# Zyla API Hub MCP recipes and starter SDKs

> Four runnable Zyla API Hub workflows for developers and AI agents: visa-sponsored tech jobs, Threads user post history, Cars.com used-vehicle deals and TikTok Explore trending videos. Call each API directly over HTTP with one Zyla API key, or connect any MCP client to the hosted server at https://mcp.zylalabs.com/mcp and let the agent discover and call the same endpoints.

- Zyla API Hub: https://zylalabs.com/
- Hosted MCP server: https://mcp.zylalabs.com/mcp
- MCP setup guide: https://zylalabs.com/docs/mcp
- Zyla API catalogue on Listingrail: https://listingrail.com/zyla/README.md
- Verified live: 2026-12-20

## What is in this repository

| Path | What it contains |
| --- | --- |
| [recipes/visa-tech-jobs.md](recipes/visa-tech-jobs.md) | Relocate Me Visa Tech Jobs Search API: exact curl, live JSON output, parameters, fields and MCP call. |
| [recipes/threads-user-history.md](recipes/threads-user-history.md) | Threads User Posts History API: exact curl, live JSON output, parameters, fields and MCP call. |
| [recipes/cars-com-deals.md](recipes/cars-com-deals.md) | Cars Com Used Vehicle Listings and Deals API: search and lookup endpoints, exact curl and live JSON output. |
| [recipes/tiktok-trending.md](recipes/tiktok-trending.md) | TikTok Trending Videos Feed API: exact curl, live JSON output, parameters, fields and MCP call. |
| [python/zyla_recipes.py](python/zyla_recipes.py) | Zero-dependency Python 3.9+ CLI for all four recipes over direct HTTP or MCP, with `--dry-run`. |
| [typescript/zyla_recipes.ts](typescript/zyla_recipes.ts) | Zero-dependency TypeScript CLI with the same flags, run directly with Node 22. |
| [mcp/](mcp/) | Client configs for Claude Code, Cursor, Codex and the OpenAI Agents SDK, plus MCP tool arguments for each recipe. |
| [openapi/](openapi/) | OpenAPI 3.1 specifications for the four APIs, read from the live Zyla listings. |
| [schema/apis.json](schema/apis.json) | Live snapshot of API ids, endpoint ids, parameters, prices and monthly plans taken 2026-12-20. |
| [examples/](examples/) | Real JSON responses captured 2026-12-20 and real MCP `search_catalog` and `get_api_info` outputs. |
| [SKILL.md](SKILL.md) | Agent Skill for coding assistants that use these APIs. |
| [llms.txt](llms.txt) | Compact machine-readable map for AI agents. |

## Quick start

### 1. Get a Zyla API key

Create or copy your key from https://zylalabs.com/docs/mcp. New accounts can claim USD 5 of free Zyla Credits once the email is verified at https://zylalabs.com/agents/connect (anti-abuse checks may deny it). A monthly plan bought for one API also works with that API's key.

Send the key in the `Authorization` header:

```bash
export ZYLA_API_KEY="your-zyla-api-key"
```

Never put the key in a URL query string. MCP clients that support OAuth can connect to https://mcp.zylalabs.com/mcp with the URL alone and sign in to Zyla in the browser.

### 2. Call an API over HTTP

Search visa-sponsored tech jobs:

```bash
curl -sS "https://zylalabs.com/api/15880/relocate-me-visa-tech-jobs-search-api/46674/search-visa-tech-jobs?keyword=python&maxResults=1" \
  -H "Authorization: Bearer $ZYLA_API_KEY"
```

Live JSON output on 2026-12-20:

```json
[
  {
    "job_id": "10302",
    "title": "Security Tech Lead Manager",
    "company": "Catawiki",
    "country": "Netherlands",
    "city": "Amsterdam",
    "location": "Amsterdam, Netherlands",
    "description": "As our Security Tech Lead Manager, you’ll manage a team of 2–3 security engineers within Platform Engineering and remain hands-on. You&...",
    "url": "https://relocate.me/netherlands/amsterdam/catawiki/security-tech-lead-manager-10302",
    "source": "Relocate.me",
    "search": "https://relocate.me/international-jobs?query=python",
    "is_partner_ad": false,
    "remote_scope": "onsite",
    "eligible_locations": [],
    "eligibility_evidence": null,
    "is_hybrid": true
  }
]
```

The exact raw response is in [examples/visa-tech-jobs.json](examples/visa-tech-jobs.json). The other three recipes have the same curl and full live output in their recipe pages.

### 3. Connect an MCP client

The hosted server uses remote Streamable HTTP at https://mcp.zylalabs.com/mcp. Do not install a local stdio bridge and do not append the API key to the URL.

| Client | Setup | Config file |
| --- | --- | --- |
| Claude Code | `claude mcp add --transport http --scope user zyla https://mcp.zylalabs.com/mcp`, then `/mcp` and Authenticate, or use the `--header` variant | [mcp/claude-code.md](mcp/claude-code.md) |
| Cursor | Add the `zyla` server to `.cursor/mcp.json` or `~/.cursor/mcp.json`, then click Needs login | [mcp/cursor.mcp.json](mcp/cursor.mcp.json) |
| Codex | `codex mcp add zyla --url https://mcp.zylalabs.com/mcp` then `codex mcp login zyla`, or paste the TOML block | [mcp/codex.config.toml](mcp/codex.config.toml) |
| OpenAI Agents SDK | `MCPServerStreamableHttp` pointing at https://mcp.zylalabs.com/mcp with a Bearer header | [mcp/openai_agents_sdk.py](mcp/openai_agents_sdk.py) |

Tool flow on the MCP server: `search_catalog` (free) -> `get_api_info` (free) -> `call_api` (successful calls use Zyla Credits or an API plan; failed calls are free). See [mcp/README.md](mcp/README.md) for the exact `tools/call` arguments for each recipe and a real captured `search_catalog` response.

### 4. Run the Python or TypeScript starter

Python 3.9+ standard library only:

```bash
python3 python/zyla_recipes.py --list
python3 python/zyla_recipes.py --recipe visa-tech-jobs --dry-run
ZYLA_API_KEY=... python3 python/zyla_recipes.py --recipe visa-tech-jobs
ZYLA_API_KEY=... python3 python/zyla_recipes.py --recipe visa-tech-jobs --transport mcp
```

TypeScript on Node 22.6+ (no build step and no dependencies):

```bash
node --experimental-strip-types typescript/zyla_recipes.ts --list
node --experimental-strip-types typescript/zyla_recipes.ts --recipe visa-tech-jobs --dry-run
ZYLA_API_KEY=... node --experimental-strip-types typescript/zyla_recipes.ts --recipe visa-tech-jobs
```

`--dry-run` prints the exact request JSON without touching the network. `--param key=value` overrides a default parameter. Both CLIs print the JSON answer and exit non-zero on transport errors. A Zyla account with no credit or plan gets HTTP 401 from the direct gateway and a `status: 402` JSON payload from the MCP `call_api` tool.

## The four workflows

| Recipe | Zyla API | API ID | Endpoint ID | Price per successful call | Trial | Sample rows |
| --- | --- | --- | --- | --- | --- | --- |
| [visa-tech-jobs](recipes/visa-tech-jobs.md) | [Relocate Me Visa Tech Jobs Search API](https://zylalabs.com/api-marketplace/search+%26+discovery/relocate+me+visa+tech+jobs+search+api/15880) | 15880 | 46674 | $0.060837 | 8 days | 1 |
| [threads-user-history](recipes/threads-user-history.md) | [Threads User Posts History API](https://zylalabs.com/api-marketplace/social+media+%26+networking/threads+user+posts+history+api/15529) | 15529 | 46502 | $0.03436 | 8 days | 2 |
| [cars-com-deals](recipes/cars-com-deals.md) | [Cars Com Used Vehicle Listings and Deals API](https://zylalabs.com/api-marketplace/automotive+%26+vehicle+data/cars+com+used+vehicle+listings+and+deals+api/15816) | 15816 | 45766 (search), 45767 (lookup) | $0.026871 | 8 days | 1 |
| [tiktok-trending](recipes/tiktok-trending.md) | [TikTok Trending Videos Feed API](https://zylalabs.com/api-marketplace/social+media+%26+networking/tiktok+trending+videos+feed+api/15737) | 15737 | 45721 | $0.030419 | 7 days | 2 |

## Pricing and plans

These values were read from the live Zyla listings through `get_api_info` and `provider_get_listing` on 2026-12-20. Failed calls are free. Check each Zyla API page for the current terms before you buy.

| API | Per successful call | Monthly plans |
| --- | --- | --- |
| Relocate Me Visa Tech Jobs Search API | $0.060837 | Free $0.00 (100 requests), Basic $24.99 (1,068), Pro $49.99 (2,137), ProPlus $99.99 (4,274), Premium $199.99 (20,000), Elite $499.99 (100,000), Ultimate $999.99 (300,000) |
| Threads User Posts History API | $0.03436 | Basic $24.99 (1,891 requests), Pro $49.99 (3,783), ProPlus $99.99 (7,568) |
| Cars Com Used Vehicle Listings and Deals API | $0.026871 | Basic $24.99 (2,418 requests), Pro $49.99 (4,838), ProPlus $99.99 (9,677) |
| TikTok Trending Videos Feed API | $0.030419 | Basic $24.99 (2,136 requests), Pro $49.99 (4,274), ProPlus $99.99 (8,549) |

Zyla Credits cover `call_api` calls across any Zyla API Hub API at the API's per-call price. The published credit plans on 2026-12-20 are Basic $24.99/mo, Pro $49.99/mo, Pro Plus $99.99/mo (marked recommended by Zyla), Premium $199.99/mo, Elite $499.99/mo and Ultimate $999.99/mo. Each plan's monthly price is loaded as credit, and rate limits range from 60 to 240 requests per minute. See https://zylalabs.com/docs/mcp for current terms.

## MCP workflow recipes

Ask an MCP client in plain language, or call the tools directly:

| Recipe | `search_catalog` query | `call_api` arguments |
| --- | --- | --- |
| visa-tech-jobs | `visa sponsorship tech jobs` | `{"api_id":15880,"endpoint_id":46674,"method":"GET","params":{"keyword":"python","maxResults":"1"}}` |
| threads-user-history | `threads user posts history` | `{"api_id":15529,"endpoint_id":46502,"method":"GET","params":{"usernames":"natgeo","mode":"posts","maxResults":"2"}}` |
| cars-com-deals | `cars.com used vehicle listings deals` | `{"api_id":15816,"endpoint_id":45766,"method":"GET","params":{"zipCode":"90210","searchRadius":"50","stockType":"used","make":"bmw","model":"x5","minYear":"2019","maxYear":"2026","minPrice":"15000","maxPrice":"45000","maxMileage":"60000","dealRating":"great_deal,good_deal","maxListings":"1","includePhotos":"false","includeDealerInfo":"true","includeFlipScore":"true"}}` |
| tiktok-trending | `tiktok trending videos feed` | `{"api_id":15737,"endpoint_id":45721,"method":"GET","params":{"country":"US","category":"All","maxVideos":"2"}}` |

All `params` values sent to `call_api` are strings. See [mcp/README.md](mcp/README.md) for example prompts, the raw JSON-RPC request and the captured `search_catalog` response.

## Verification

On 2026-12-20:

- The four API endpoints returned real rows: 1 visa tech job, 2 Threads posts, 1 Cars.com vehicle listing and 2 TikTok trending videos. Raw outputs are in `examples/`.
- The hosted MCP server at https://mcp.zylalabs.com/mcp answered `initialize`, `tools/list` (14 tools), `search_catalog` and `get_api_info` with the saved Zyla account key. Captured outputs are in `examples/mcp/`.
- The repo's offline tests pass: `python3 -m unittest discover -s tests -p "test_*.py" -v`. They check the snapshot, OpenAPI files, example rows, MCP configs, links and Python/TypeScript dry-run parity.
- A live `call_api` requires Zyla Credits or an API plan. The saved account had no credit on 2026-12-20, so the MCP server answered a real `status: 402` `credits_required` payload and the direct gateway answered HTTP 401. The direct and MCP examples therefore show the request shape plus live rows captured from the same API endpoints with the exact query parameters.

## Data use

These APIs return public data. Threads posts, TikTok creator handles and captions, and Cars.com dealer contacts can contain personal data. Use the rows lawfully and follow each source's terms. See each recipe page for its data notes and row limits.

## OpenAPI

OpenAPI 3.1 files for the four APIs are in `openapi/`:

- [openapi/relocate-me-jobs-scraper.json](openapi/relocate-me-jobs-scraper.json)
- [openapi/threads-user-posts-scraper.json](openapi/threads-user-posts-scraper.json)
- [openapi/cars-com-scraper.json](openapi/cars-com-scraper.json)
- [openapi/tiktok-trending-videos-scraper.json](openapi/tiktok-trending-videos-scraper.json)

OpenAPI for other Zyla listings published by benthepythondev appears in the [Listingrail Zyla catalogue](https://listingrail.com/zyla/README.md) and https://listingrail.com/zyla/apis.json.

## License

MIT. See [LICENSE](LICENSE).
