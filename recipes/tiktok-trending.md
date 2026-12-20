# TikTok Explore Trending Videos through Zyla API Hub

> TikTok Trending Videos Feed API returns structured JSON rows through the Zyla API Hub gateway. Send your Zyla API key as `Authorization: Bearer $ZYLA_API_KEY`; every parameter is a query parameter. The same endpoint is available as the `call_api` tool on the hosted MCP server at https://mcp.zylalabs.com/mcp.

- Zyla API page: https://zylalabs.com/api-marketplace/social+media+%26+networking/tiktok+trending+videos+feed+api/15737
- Category: Social Media & Networking
- Gateway endpoint: `GET https://zylalabs.com/api/15737/tiktok-trending-videos-feed-api/45721/get-trending-videos-by-country`
- API ID: `15737`; endpoint ID: `45721`
- Billing: $0.030419 per successful call. Failed calls are free. 7-day trial.
- Monthly plans: Basic $24.99/mo (2,136 requests), Pro $49.99/mo (4,274 requests), ProPlus $99.99/mo (8,549 requests)
- OpenAPI 3.1: [`openapi/tiktok-trending-videos-scraper.json`](../openapi/tiktok-trending-videos-scraper.json)

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | yes | Two-letter ISO 3166-1 country code, for example US, GB, DE, JP or BR. Up to 5 countries per call, separated by commas; each feed is read through an address in that country. |
| `category` | string | no | TikTok Explore category, for example All, Comedy, Sports, Food or Technology. Up to 5 per call, separated by commas. Empty means All. |
| `maxVideos` | number | no | Videos returned by this call, from 1 to 50 across all requested feeds. One call counts as one request against your plan whatever the number. |

## Copy-paste curl

```bash
curl -sS "https://zylalabs.com/api/15737/tiktok-trending-videos-feed-api/45721/get-trending-videos-by-country?country=US&category=All&maxVideos=2" \
  -H "Authorization: Bearer $ZYLA_API_KEY"
```

## Live JSON output (2026-12-20)

Captured from a live call with the exact parameters above. The raw response is saved at [`examples/tiktok-trending.json`](../examples/tiktok-trending.json).

```json
[
  {
    "country": "US",
    "category": "All",
    "rank": 1,
    "video_id": "7695876638248078612",
    "url": "https://www.tiktok.com/@pinos781/video/7695876638248078612",
    "description": "",
    "created_at": "2026-10-12T20:11:57+00:00",
    "language": "un",
    "duration_secs": 5,
    "cover_url": "https://p19-common-sign.tiktokcdn-us.com/tos-alisg-p-0037/oIU5KByXaEZrPYqNAbBviH7ICQBivsVNz9A0I~tplv-tiktokx-origin.image?dr=9636&x-expires=1797904800&x-signature=Bza%2B05%2FsWA5kUT5SzR9VP3ChZOw%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast8",
    "play_count": 31800000,
    "like_count": 8000000,
    "comment_count": 25200,
    "share_count": 756400,
    "save_count": 705750,
    "engagement_rate": 0.2762,
    "hashtags": [],
    "is_ad": false,
    "author_username": "pinos781",
    "author_nickname": "pinos",
    "author_id": "7207528238184268806",
    "author_sec_uid": "MS4wLjABAAAA_1hFIoV5RSkQlP8LIM4Z0XQo5EFNQMMGQR1KLXd5XXTvl06i7W2PHArFx0tyBpVr",
    "author_verified": false,
    "author_followers": 36100,
    "author_likes": 8000000,
    "author_videos": 4,
    "music_id": "7472440964796255031",
    "music_title": "оригинальный звук",
    "music_author": "palejmo",
    "music_original": true,
    "music_url": "https://www.tiktok.com/music/sound-7472440964796255031",
    "scraped_at": "2026-12-20T02:47:55.245212+00:00"
  },
  {
    "country": "US",
    "category": "All",
    "rank": 2,
    "video_id": "7699466965940718866",
    "url": "https://www.tiktok.com/@misir_han/video/7699466965940718866",
    "description": "неловкая ситуация однако",
    "created_at": "2026-10-22T12:24:17+00:00",
    "language": "ru",
    "duration_secs": 15,
    "cover_url": "https://p19-common-sign.tiktokcdn-us.com/tos-alisg-p-0037/oQaxJXEQQBgqqi2fTAFU0cOX2PBVfEAYDBgRGp~tplv-tiktokx-origin.image?dr=9636&x-expires=1797904800&x-signature=%2Fx7E3RW3qrLJXyEbo2yJ%2BNL7juM%3D&t=4d5b0474&ps=13740610&shp=81f88b70&shcp=43f4a2f9&idc=useast8",
    "play_count": 26100000,
    "like_count": 2400000,
    "comment_count": 10600,
    "share_count": 116400,
    "save_count": 169267,
    "engagement_rate": 0.0968,
    "hashtags": [],
    "is_ad": false,
    "author_username": "misir_han",
    "author_nickname": "misir_han",
    "author_id": "7626309500044035073",
    "author_sec_uid": "MS4wLjABAAAArJPdagg_mJ-iVQuN0RgZq7El-4nFwagZZdTOqx8X39_AgA8yZEsGN6NAqQobyYLq",
    "author_verified": false,
    "author_followers": 209000,
    "author_likes": 15800000,
    "author_videos": 190,
    "music_id": "7699467036427995925",
    "music_title": "оригинальный звук",
    "music_author": "misir_han",
    "music_original": true,
    "music_url": "https://www.tiktok.com/music/sound-7699467036427995925",
    "scraped_at": "2026-12-20T02:47:55.245212+00:00"
  }
]
```

## Python and TypeScript

```bash
export ZYLA_API_KEY="your-zyla-api-key"
python3 python/zyla_recipes.py --recipe tiktok-trending
python3 python/zyla_recipes.py --recipe tiktok-trending --transport mcp
python3 python/zyla_recipes.py --recipe tiktok-trending --dry-run
node --experimental-strip-types typescript/zyla_recipes.ts --recipe tiktok-trending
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
      "api_id": 15737,
      "endpoint_id": 45721,
      "method": "GET",
      "params": {
        "country": "US",
        "category": "All",
        "maxVideos": "2"
      }
    }
  }
}
```

Suggested prompt for an MCP client: "Use the TikTok Trending Videos Feed API (api_id 15737, endpoint_id 45721) for country US, category All with maxVideos 2. List each video URL, play count and author username."

The `search_catalog` query `tiktok trending videos feed` returns this API as a top match, then `get_api_info` with `api_id` 15737 returns its endpoint ids and parameter schema. The MCP tool returns the API response data and includes the call cost as `cost_usd` (per the Zyla MCP docs). Catalog tools are free; only successful `call_api` calls use Zyla Credits or an API plan.

## Fields

| Field | Type | Meaning |
| --- | --- | --- |
| `country / category` | string | Feed country and TikTok Explore category. |
| `rank` | number | Rank within the feed. |
| `video_id` | string | TikTok video id. |
| `url` | string | Public TikTok video URL. |
| `description` | string | Caption text when published. |
| `created_at` | string | UTC publish timestamp. |
| `duration_secs / language` | number / string | Video duration and detected language code. |
| `cover_url` | string | Cover image URL. |
| `play_count / like_count / comment_count / share_count / save_count` | number | Engagement counters. |
| `engagement_rate` | number | Engagement rate reported by the feed. |
| `hashtags` | array | Hashtags attached to the video. |
| `is_ad` | boolean | Advertisement flag. |
| `author_username / author_nickname / author_id` | string | Public creator identity. |
| `author_verified / author_followers / author_likes / author_videos` | boolean / number | Creator profile stats. |
| `music_id / music_title / music_author / music_url` | string | Sound metadata. |
| `scraped_at` | string | UTC time the row was captured. |

## Data and limits

Reads TikTok Explore at request time without login. Rows include public creator handles, captions and engagement counts. One call returns up to 50 videos across up to 5 countries and 5 categories; invalid input, an empty feed and upstream failures are not billed.
