---
name: zyla-mcp-recipes
description: Use the Zyla API Hub hosted MCP server or direct HTTP to run four production recipes: visa-sponsored tech jobs (Relocate Me), Threads user post history, Cars.com used-vehicle deals and TikTok Explore trending videos. Use when a user asks for Zyla API Hub examples, MCP setup for Zyla, or live rows from these four APIs.
license: MIT
compatibility: Network access to https://mcp.zylalabs.com/mcp or https://zylalabs.com/api/. Python 3.9+ or Node 22. A Zyla API key is required for call_api and direct HTTP calls.
metadata:
  author: benthepythondev
  homepage: https://listingrail.com/zyla/README.md
  version: "1.0.0"
---

# Run Zyla API Hub MCP recipes

This skill covers four live APIs published by benthepythondev on Zyla API Hub. Every recipe works two ways: through the hosted MCP server at https://mcp.zylalabs.com/mcp, or with a direct HTTP call to the Zyla gateway using the same `Authorization: Bearer $ZYLA_API_KEY` key. The API pages and prices below were read from Zyla on 2026-12-20.

## Workflow

1. **Check the user's Zyla access.** MCP clients can connect to https://mcp.zylalabs.com/mcp with OAuth (URL only) or with `Authorization: Bearer $ZYLA_API_KEY`. Direct HTTP calls need the same key. Never print the key or put it in a URL.
2. **Discover over MCP first when the client is an agent.** Call `search_catalog` with a plain query such as `visa sponsorship tech jobs` or `threads user posts history`. Confirm the match with `get_api_info` using the numeric API id. Both catalog tools are free.
3. **Pick the recipe and its endpoint.**
   - Visa tech jobs: api_id 15880, endpoint_id 46674, `keyword`, `searchUrls`, `maxResults` (1 to 20 rows). $0.060837 per successful call. https://zylalabs.com/api-marketplace/search+%26+discovery/relocate+me+visa+tech+jobs+search+api/15880
   - Threads history: api_id 15529, endpoint_id 46502, `usernames` required, `mode` posts/replies/reposts, `maxResults` (1 to 20), `postedAfter`, `postedBefore`. $0.03436 per successful call. https://zylalabs.com/api-marketplace/social+media+%26+networking/threads+user+posts+history+api/15529
   - Cars.com deals: api_id 15816, endpoint_id 45766 for search (or 45767 for `listingUrls` lookup), filters such as `zipCode`, `make`, `model`, `dealRating`, `maxListings` (1 to 20). $0.026871 per successful call. https://zylalabs.com/api-marketplace/automotive+%26+vehicle+data/cars+com+used+vehicle+listings+and+deals+api/15816
   - TikTok trending: api_id 15737, endpoint_id 45721, `country` required, `category`, `maxVideos` (1 to 50). $0.030419 per successful call. https://zylalabs.com/api-marketplace/social+media+%26+networking/tiktok+trending+videos+feed+api/15737
4. **Call `call_api` with string params.** Pass `api_id`, `endpoint_id`, `method: "GET"` and a `params` object whose values are strings. For example: `{"api_id":15880,"endpoint_id":46674,"method":"GET","params":{"keyword":"python","maxResults":"1"}}`. Catalog tools are free; successful `call_api` calls use Zyla Credits or an API plan, and failed calls are free.
5. **Or call the gateway directly.** Send `GET https://zylalabs.com/api/<api_id>/<slug>/<endpoint_id>/<path>?<query>` with the `Authorization: Bearer $ZYLA_API_KEY` header. Exact curl and live JSON examples are in `recipes/` and `examples/`.
6. **Use the starter CLIs for local runs.** `python3 python/zyla_recipes.py --recipe visa-tech-jobs --dry-run` or `node --experimental-strip-types typescript/zyla_recipes.ts --recipe visa-tech-jobs --dry-run`. Add `--transport mcp` to use the hosted MCP server instead of direct HTTP.
7. **Report what is real.** State the API id, endpoint id, price, row count and whether a live call was made. A Zyla account with no credit returns HTTP 401 on direct calls and `status: 402` `credits_required` from MCP `call_api`. Do not invent rows or credit balances.

## Files

| Path | Use |
| --- | --- |
| `recipes/visa-tech-jobs.md` | Exact curl, live JSON, params, fields and MCP call for api_id 15880. |
| `recipes/threads-user-history.md` | Exact curl, live JSON, params, fields and MCP call for api_id 15529. |
| `recipes/cars-com-deals.md` | Search and lookup endpoints, exact curl, live JSON and MCP call for api_id 15816. |
| `recipes/tiktok-trending.md` | Exact curl, live JSON, params, fields and MCP call for api_id 15737. |
| `mcp/README.md` | Client configs for Claude Code, Cursor, Codex and OpenAI Agents SDK plus exact tools/call arguments. |
| `python/zyla_recipes.py`, `typescript/zyla_recipes.ts` | Zero-dependency CLIs for direct HTTP and MCP. |
| `openapi/`, `schema/apis.json` | OpenAPI 3.1 specs and live pricing/endpoint snapshot. |

## Data use

Relocate Me returns public job postings only and the listing states no personal data. Threads rows contain public handles, display names and post text. TikTok rows contain public creator handles, captions and engagement counts. Cars.com rows include public dealer names, phone numbers and locations. Process public personal data lawfully and follow each source's terms. Failed calls, invalid input and empty feeds are not billed.
