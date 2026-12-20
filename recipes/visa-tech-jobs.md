# Visa Tech Jobs with Relocation Support through Zyla API Hub

> Relocate Me Visa Tech Jobs Search API returns structured JSON rows through the Zyla API Hub gateway. Send your Zyla API key as `Authorization: Bearer $ZYLA_API_KEY`; every parameter is a query parameter. The same endpoint is available as the `call_api` tool on the hosted MCP server at https://mcp.zylalabs.com/mcp.

- Zyla API page: https://zylalabs.com/api-marketplace/search+%26+discovery/relocate+me+visa+tech+jobs+search+api/15880
- Category: Search & Discovery
- Gateway endpoint: `GET https://zylalabs.com/api/15880/relocate-me-visa-tech-jobs-search-api/46674/search-visa-tech-jobs`
- API ID: `15880`; endpoint ID: `46674`
- Billing: $0.060837 per successful call. Failed calls are free. 8-day trial.
- Monthly plans: Free $0.00/mo (100 requests), Basic $24.99/mo (1,068 requests), Pro $49.99/mo (2,137 requests), ProPlus $99.99/mo (4,274 requests), Premium $199.99/mo (20,000 requests), Elite $499.99/mo (100,000 requests), Ultimate $999.99/mo (300,000 requests)
- OpenAPI 3.1: [`openapi/relocate-me-jobs-scraper.json`](../openapi/relocate-me-jobs-scraper.json)

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `keyword` | string | no | Keyword or tech stack to search for, such as python, react or devops; used when searchUrls is empty. |
| `searchUrls` | string | no | JSON array of up to 20 Relocate.me search page URLs to filter by country or role, for example ["https://relocate.me/search?query=python"]. |
| `maxResults` | number | no | Maximum number of job listings returned per call, from 1 to 20. One call answers at most 20 rows across every search URL. |

## Copy-paste curl

```bash
curl -sS "https://zylalabs.com/api/15880/relocate-me-visa-tech-jobs-search-api/46674/search-visa-tech-jobs?keyword=python&maxResults=1" \
  -H "Authorization: Bearer $ZYLA_API_KEY"
```

## Live JSON output (2026-12-20)

Captured from a live call with the exact parameters above. The raw response is saved at [`examples/visa-tech-jobs.json`](../examples/visa-tech-jobs.json).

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

## Python and TypeScript

```bash
export ZYLA_API_KEY="your-zyla-api-key"
python3 python/zyla_recipes.py --recipe visa-tech-jobs
python3 python/zyla_recipes.py --recipe visa-tech-jobs --transport mcp
python3 python/zyla_recipes.py --recipe visa-tech-jobs --dry-run
node --experimental-strip-types typescript/zyla_recipes.ts --recipe visa-tech-jobs
```

Both scripts read `ZYLA_API_KEY`, send the same parameters on direct HTTP and MCP, and print JSON. `--dry-run` prints the request without calling the network. Override a default parameter with `--param key=value`.

## MCP tool call

Send this JSON-RPC `tools/call` body to https://mcp.zylalabs.com/mcp with your Zyla API key in the `Authorization` header:

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "call_api",
    "arguments": {
      "api_id": 15880,
      "endpoint_id": 46674,
      "method": "GET",
      "params": {
        "keyword": "python",
        "maxResults": "1"
      }
    }
  }
}
```

Suggested prompt for an MCP client: "Use the Relocate Me Visa Tech Jobs Search API (api_id 15880, endpoint_id 46674) with keyword "python" and maxResults 1. List the title, company, location and apply URL."

The `search_catalog` query `visa sponsorship tech jobs` returns this API as a top match, then `get_api_info` with `api_id` 15880 returns its endpoint ids and parameter schema. The MCP tool returns the API response data and includes the call cost as `cost_usd` (per the Zyla MCP docs). Catalog tools are free; only successful `call_api` calls use Zyla Credits or an API plan.

## Fields

| Field | Type | Meaning |
| --- | --- | --- |
| `job_id` | string | Relocate.me listing identifier. |
| `title` | string | Job title. |
| `company` | string | Hiring company. |
| `country / city / location` | string | Location fields; location combines city and country. |
| `description` | string | Public job description text. |
| `url` | string | Direct URL on Relocate.me. |
| `source` | string | Source label (Relocate.me). |
| `search` | string | Search URL that produced the row. |
| `is_partner_ad` | boolean | True for partner or promoted rows. |
| `remote_scope` | string | Remote, hybrid or onsite scope when published. |
| `eligible_locations` | array | Locations the job is open to when published. |
| `eligibility_evidence` | string | null | Quote from the listing that supports relocation or visa eligibility. |
| `is_hybrid` | boolean | Hybrid work flag. |

## Data and limits

Returns public job postings with visa sponsorship or relocation support. The listing states no personal data is returned. Failed calls are free.
