# Zyla API Hub MCP configs and calls

The hosted server is remote Streamable HTTP at https://mcp.zylalabs.com/mcp. You do not install Python, Node.js, Docker or a local bridge. Clients with OAuth sign in to Zyla in the browser; other clients send `Authorization: Bearer $ZYLA_API_KEY`. Never put the key in the URL.

## Client configs in this folder

| File | Client |
| --- | --- |
| [claude-code.md](claude-code.md) | Claude Code CLI commands with OAuth or API key auth |
| [cursor.mcp.json](cursor.mcp.json) | Cursor `.cursor/mcp.json` with OAuth (`url` only) |
| [cursor-api-key.mcp.json](cursor-api-key.mcp.json) | Cursor config with an `Authorization` header |
| [codex.config.toml](codex.config.toml) | Codex `~/.codex/config.toml` block with API key auth |
| [openai_agents_sdk.py](openai_agents_sdk.py) | Python OpenAI Agents SDK using `MCPServerStreamableHttp` |

## Raw JSON-RPC example

Initialize, then call `search_catalog`, then call `get_api_info` and `call_api`:

```json
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"zyla-mcp-recipes","version":"1.0.0"}}}
```

```json
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_catalog","arguments":{"query":"threads user posts history","limit":1}}}
```

```json
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_api_info","arguments":{"api_id":15880}}}
```

```json
{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"call_api","arguments":{"api_id":15880,"endpoint_id":46674,"method":"GET","params":{"keyword":"python","maxResults":"1"}}}}
```

Send each body as `POST https://mcp.zylalabs.com/mcp` with `Authorization: Bearer $ZYLA_API_KEY`, `Content-Type: application/json` and `Accept: application/json, text/event-stream`. The server answers `application/json` or an SSE stream whose last `data:` line holds the JSON-RPC response. If a response carries an `Mcp-Session-Id` header, send it back on later requests.

## Captured `search_catalog` response

The real answer from `search_catalog` with query `threads user posts history` and limit 1 on 2026-12-20 is saved at [../examples/mcp/search-catalog.json](../examples/mcp/search-catalog.json):

```json
{
  "query": "threads user posts history",
  "total": 15,
  "apis": [
    {
      "id": 15529,
      "name": "Threads User Posts History API",
      "description": "Returns the public posts, replies or reposts of one Meta Threads account as JSON, newest first: full text, attached long text, UTC publication time, likes, replies, reposts, quotes, shares, mentions, real destination links and image or video URLs. Send one username, pick the tab, ask for up to 20 rows and cut the result with UTC date limits. No login, cookies or source key needed.",
      "category": "Social Media & Networking",
      "relevance_score": 0.377946,
      "popularity": 0.067445,
      "price_per_call_usd": 0.03436,
      "avg_response_time_ms": 5736,
      "endpoints_count": 1,
      "endpoints": [
        {
          "id": 46502,
          "name": "Get Threads User Posts",
          "method": "GET"
        }
      ]
    }
  ],
  "source": "semantic",
  "hint": "Showing 1 of 15 results. Use browse_catalog with search=\"threads user posts history\" and page parameter to see more."
}
```

## `call_api` arguments for each recipe

All `params` values are strings because MCP `call_api` declares `additionalProperties: {"type": "string"}`.

| Recipe | `call_api` arguments |
| --- | --- |
| visa-tech-jobs | `{"api_id":15880,"endpoint_id":46674,"method":"GET","params":{"keyword":"python","maxResults":"1"}}` |
| threads-user-history | `{"api_id":15529,"endpoint_id":46502,"method":"GET","params":{"usernames":"natgeo","mode":"posts","maxResults":"2"}}` |
| cars-com-deals | `{"api_id":15816,"endpoint_id":45766,"method":"GET","params":{"zipCode":"90210","searchRadius":"50","stockType":"used","make":"bmw","model":"x5","minYear":"2019","maxYear":"2026","minPrice":"15000","maxPrice":"45000","maxMileage":"60000","dealRating":"great_deal,good_deal","maxListings":"1","includePhotos":"false","includeDealerInfo":"true","includeFlipScore":"true"}}` |
| tiktok-trending | `{"api_id":15737,"endpoint_id":45721,"method":"GET","params":{"country":"US","category":"All","maxVideos":"2"}}` |

For the second Cars.com endpoint, use `endpoint_id` 45767 and pass `listingUrls` as the comma-separated list of Cars.com vehicle or search URLs.

## Example prompts

- "Find a Zyla API for trending TikTok videos, inspect it, then fetch two trending videos for the US and summarize their view counts."
- "Use Zyla API 15529 to read the newest two Threads posts from natgeo and report likes, replies and reposts."
- "Search the Zyla catalog for Cars.com vehicle listings, then look up one used BMW X5 near 90210 under $45,000."
- "Find the Zyla visa sponsorship jobs API and list one Python role in the Netherlands with its apply link."

## Credits and errors

The catalog tools are free. Each successful `call_api` uses credit at that API's price, and failed calls are free. A new Zyla account can claim USD 5 of free credit once the email is verified at https://zylalabs.com/agents/connect (anti-abuse checks may deny it). When the balance runs out, `call_api` returns `status: 402` with `error: "credits_required"` and the Zyla Credits plans. The agent can show those plans and use `subscribe_credits` to get a payment link for the user.

Source: https://zylalabs.com/docs/mcp
