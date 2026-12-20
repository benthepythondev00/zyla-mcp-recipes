# Claude Code

The Zyla MCP server is remote Streamable HTTP at https://mcp.zylalabs.com/mcp. Run this outside a `claude` session:

```bash
claude mcp add --transport http --scope user zyla https://mcp.zylalabs.com/mcp
```

Then in Claude Code run `/mcp`, pick `zyla` and choose Authenticate. The browser opens to sign in to Zyla and approve. `--scope user` adds the server for every project on the machine.

With an API key instead of browser sign-in:

```bash
claude mcp add --transport http --scope user zyla https://mcp.zylalabs.com/mcp \
  --header "Authorization: Bearer $ZYLA_API_KEY"
```

Confirm the server is registered with `claude mcp list`.

Try one of these prompts after connecting:

- "Use the Relocate Me Visa Tech Jobs Search API (api_id 15880, endpoint_id 46674) to find one python job with visa sponsorship and show the company, location and apply URL."
- "Use the Cars Com Used Vehicle Listings and Deals API (api_id 15816, endpoint_id 45766) to find one used BMW X5 near ZIP 90210 with dealRating great_deal,good_deal and show the price, price drop and flip score."

The MCP server exposes 14 tools. The catalog tools (`search_catalog`, `browse_catalog`, `list_categories`, `get_api_info`) are free. `call_api` uses Zyla Credits or a plan on successful calls, and failed calls are free.

Source: https://zylalabs.com/docs/mcp
