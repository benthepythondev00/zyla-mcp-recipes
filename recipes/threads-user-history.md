# Threads User Post History through Zyla API Hub

> Threads User Posts History API returns structured JSON rows through the Zyla API Hub gateway. Send your Zyla API key as `Authorization: Bearer $ZYLA_API_KEY`; every parameter is a query parameter. The same endpoint is available as the `call_api` tool on the hosted MCP server at https://mcp.zylalabs.com/mcp.

- Zyla API page: https://zylalabs.com/api-marketplace/social+media+%26+networking/threads+user+posts+history+api/15529
- Category: Social Media & Networking
- Gateway endpoint: `GET https://zylalabs.com/api/15529/threads-user-posts-history-api/46502/get-threads-user-posts`
- API ID: `15529`; endpoint ID: `46502`
- Billing: $0.034360 per successful call. Failed calls are free. 8-day trial.
- Monthly plans: Basic $24.99/mo (1,891 requests), Pro $49.99/mo (3,783 requests), ProPlus $99.99/mo (7,568 requests)
- OpenAPI 3.1: [`openapi/threads-user-posts-scraper.json`](../openapi/threads-user-posts-scraper.json)

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `mode` | string | no | Tab to read: posts (default), replies the account wrote, or reposts. |
| `maxResults` | number | no | Rows returned in this call, from 1 to 20, newest first. The default is 20. |
| `postedAfter` | date | no | Keep rows published on or after this UTC day (YYYY-MM-DD). Leave empty for no lower limit. |
| `postedBefore` | date | no | Keep rows published on or before this UTC day (YYYY-MM-DD). Leave empty for no upper limit. |
| `usernames` | string | yes | Threads username or profile slug to read, for example natgeo. One account per call. |

## Copy-paste curl

```bash
curl -sS "https://zylalabs.com/api/15529/threads-user-posts-history-api/46502/get-threads-user-posts?usernames=natgeo&mode=posts&maxResults=2" \
  -H "Authorization: Bearer $ZYLA_API_KEY"
```

## Live JSON output (2026-12-20)

Captured from a live call with the exact parameters above. The raw response is saved at [`examples/threads-user-history.json`](../examples/threads-user-history.json).

```json
[
  {
    "record_type": "post",
    "id": "4055811264500831035",
    "code": "DhJIttAmZM7",
    "url": "https://www.threads.com/@natgeo/post/DhJIttAmZM7",
    "username": "natgeo",
    "author_id": "63269174602",
    "full_name": "National Geographic",
    "is_verified": true,
    "text": "Spending \"too many hours\" at a museum? A concept that doesn't exist 🙂‍↔️",
    "attachment_text": null,
    "posted_at": "2026-12-19T20:00:19+00:00",
    "likes": 2804,
    "replies": 44,
    "reposts": 96,
    "quotes": 9,
    "shares": 9,
    "is_reply": false,
    "reply_to_author": null,
    "is_pinned": false,
    "is_edited": false,
    "mentions": [],
    "links": [],
    "link_title": null,
    "quoted_post_url": null,
    "image_urls": [],
    "video_urls": [],
    "scraped_at": "2026-12-20T02:47:22.993695+00:00"
  },
  {
    "record_type": "post",
    "id": "4055633627890692907",
    "code": "DhIgUwBjbMr",
    "url": "https://www.threads.com/@natgeo/post/DhIgUwBjbMr",
    "username": "natgeo",
    "author_id": "63269174602",
    "full_name": "National Geographic",
    "is_verified": true,
    "text": "El Niño is a recurring climate phenomenon that affects ocean temperatures and influences everything from rainfall to land temperatures. On December 9, many areas of the Pacific were more than 9 degrees Fahrenheit (5 degrees Celsius) warmer than average, according to data from NASA and NOAA. \n\nWatch how this powerful ocean pattern works and learn why some regions could experience wetter weather while others face unusual temperatures.",
    "attachment_text": null,
    "posted_at": "2026-12-19T14:07:05+00:00",
    "likes": 210,
    "replies": 7,
    "reposts": 19,
    "quotes": 2,
    "shares": 2,
    "is_reply": false,
    "reply_to_author": null,
    "is_pinned": false,
    "is_edited": false,
    "mentions": [],
    "links": [],
    "link_title": null,
    "quoted_post_url": null,
    "image_urls": [],
    "video_urls": [
      "https://instagram.fsac1-1.fna.fbcdn.net/o1/v/t16/f2/m84/AQOhJSgZ7AgAAWe44KLiQJlCRnB3Kvcj3LWwVGLemhtKgu-AlouMX7mXORFvfoYgapCYolTTRLa9Shldku87aUs7xLz4ZVZIhNZ79Fw.mp4?_nc_cat=101&_nc_oc=AdrsSkqyAJHI7hFZwyVm0kxPLevx3-qUC6t1hPAgTHW4UDlpN7EkilkMgsACssQS8Gk&_nc_sid=5e9851&_nc_ht=instagram.fsac1-1.fna.fbcdn.net&_nc_ohc=n5NUKSa9FVYQ7kNvwGIyT6r&efg=eyJ2ZW5jb2RlX3RhZyI6Inhwdl9wcm9ncmVzc2l2ZS5JTlNUQUdSQU0uRkVFRC5DMy43MjAuZGFzaF9iYXNlbGluZV8xX3YxIiwieHB2X2Fzc2V0X2lkIjoxODAwMDM3MzI0NTExMDYwMywiYXNzZXRfYWdlX2RheXMiOjEsInZpX3VzZWNhc2VfaWQiOjEwMTY0LCJkdXJhdGlvbl9zIjo1MCwidXJsZ2VuX3NvdXJjZSI6Ind3dyJ9&ccb=17-1&vs=fad77eb6abc7390d&_nc_vs=HBkcFQIYTGlnX2JhY2tmaWxsX3RpbWVsaW5lX3ZvZC9BRjZDNTZFMzk2QjU0QTcyQjFFNjg1QkIzNDU1OEI3RF92aWRlb19kYXNoaW5pdC5tcDQVAALIARIAKAAYABsDiAd1c2Vfb2lsATEScHJvZ3Jlc3NpdmVfcmVjaXBlATESY29weV9zYW1wbGVfZ3JvdXBzATEVAAAmlqXL0c_P-T8VAigCQzMsF0BJAAAAAAAAGBJkYXNoX2Jhc2VsaW5lXzFfdjERAHXqB2XongEA&_nc_gid=9IBtQVEcR62KwGsTsb3hHA&_nc_map=urlgen_bucketless&_nc_zt=28&_nc_ct=FQQlAhUKAA&_nc_enc=U6NUtotg9T4gBV_LTu51oKzChINDShFJFRGs4SjF_Q8tZ16WRKrfY4ZdzBpyEnZom6DQjrGu9uFIorWL_J_lk7cyFWrGNXQ98EmPLVvvIyqt3-78aIXON1_RuIM&oh=00_AQXPkb6E6pMW_mvZZaKf29h5MCYL4rKXq_-5wv6iKpuLRQ&oe=6B291FD3"
    ],
    "scraped_at": "2026-12-20T02:47:22.993695+00:00"
  }
]
```

## Python and TypeScript

```bash
export ZYLA_API_KEY="your-zyla-api-key"
python3 python/zyla_recipes.py --recipe threads-user-history
python3 python/zyla_recipes.py --recipe threads-user-history --transport mcp
python3 python/zyla_recipes.py --recipe threads-user-history --dry-run
node --experimental-strip-types typescript/zyla_recipes.ts --recipe threads-user-history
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
      "api_id": 15529,
      "endpoint_id": 46502,
      "method": "GET",
      "params": {
        "usernames": "natgeo",
        "mode": "posts",
        "maxResults": "2"
      }
    }
  }
}
```

Suggested prompt for an MCP client: "Use the Threads User Posts History API (api_id 15529, endpoint_id 46502) with usernames "natgeo", mode "posts" and maxResults 2. Summarize the posts and engagement counts."

The `search_catalog` query `threads user posts history` returns this API as a top match, then `get_api_info` with `api_id` 15529 returns its endpoint ids and parameter schema. The MCP tool returns the API response data and includes the call cost as `cost_usd` (per the Zyla MCP docs). Catalog tools are free; only successful `call_api` calls use Zyla Credits or an API plan.

## Fields

| Field | Type | Meaning |
| --- | --- | --- |
| `record_type` | string | post, reply or repost tab row. |
| `id` | string | Threads post id. |
| `code` | string | Short post code used in the URL. |
| `url` | string | Public Threads post URL. |
| `username / full_name` | string | Public author handle and display name. |
| `author_id` | string | Public Threads author id. |
| `is_verified` | boolean | Author verification flag. |
| `text / attachment_text` | string | Post text and attached long text. |
| `posted_at` | string | UTC timestamp in ISO 8601 format. |
| `likes / replies / reposts / quotes / shares` | number | Engagement counts returned by Threads. |
| `is_reply / reply_to_author` | boolean / string | Reply flag and parent handle when present. |
| `mentions / links / link_title` | array / string | Mentioned handles, destination links and link preview title. |
| `image_urls / video_urls` | array | Public media URLs. |
| `scraped_at` | string | UTC time the row was captured. |

## Data and limits

Reads only public Threads records visible to logged-out visitors; no account or cookies are needed. The rows contain public personal data (handles, display names and post text), so process it lawfully. One account per call, 1 to 20 rows, newest first.
