#!/usr/bin/env python3
"""Run four Zyla API Hub workflow recipes over direct HTTP or the hosted MCP endpoint.

Zero dependencies: Python 3.9+ standard library only. The Zyla API key is read from
ZYLA_API_KEY or --api-key and is never printed. Pass --dry-run to print the exact
request without calling the network.

Examples:
    python3 python/zyla_recipes.py --list
    python3 python/zyla_recipes.py --recipe visa-tech-jobs --dry-run
    ZYLA_API_KEY=... python3 python/zyla_recipes.py --recipe threads-user-history
    ZYLA_API_KEY=... python3 python/zyla_recipes.py --recipe tiktok-trending --transport mcp
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

MCP_URL = "https://mcp.zylalabs.com/mcp"
USER_AGENT = "zyla-mcp-recipes/1.0"

RECIPES = {
    "visa-tech-jobs": {
        "api_id": 15880,
        "endpoint_id": 46674,
        "gateway_url": "https://zylalabs.com/api/15880/relocate-me-visa-tech-jobs-search-api/46674/search-visa-tech-jobs",
        "listing_url": "https://zylalabs.com/api-marketplace/search+%26+discovery/relocate+me+visa+tech+jobs+search+api/15880",
        "params": {"keyword": "python", "maxResults": "1"},
        "price_per_call_usd": 0.060837,
    },
    "threads-user-history": {
        "api_id": 15529,
        "endpoint_id": 46502,
        "gateway_url": "https://zylalabs.com/api/15529/threads-user-posts-history-api/46502/get-threads-user-posts",
        "listing_url": "https://zylalabs.com/api-marketplace/social+media+%26+networking/threads+user+posts+history+api/15529",
        "params": {"usernames": "natgeo", "mode": "posts", "maxResults": "2"},
        "price_per_call_usd": 0.03436,
    },
    "cars-com-deals": {
        "api_id": 15816,
        "endpoint_id": 45766,
        "gateway_url": "https://zylalabs.com/api/15816/cars-com-used-vehicle-listings-and-deals-api/45766/search-cars-com-vehicle-listings",
        "listing_url": "https://zylalabs.com/api-marketplace/automotive+%26+vehicle+data/cars+com+used+vehicle+listings+and+deals+api/15816",
        "params": {
            "zipCode": "90210",
            "searchRadius": "50",
            "stockType": "used",
            "make": "bmw",
            "model": "x5",
            "minYear": "2019",
            "maxYear": "2026",
            "minPrice": "15000",
            "maxPrice": "45000",
            "maxMileage": "60000",
            "dealRating": "great_deal,good_deal",
            "maxListings": "1",
            "includePhotos": "false",
            "includeDealerInfo": "true",
            "includeFlipScore": "true",
        },
        "price_per_call_usd": 0.026871,
    },
    "tiktok-trending": {
        "api_id": 15737,
        "endpoint_id": 45721,
        "gateway_url": "https://zylalabs.com/api/15737/tiktok-trending-videos-feed-api/45721/get-trending-videos-by-country",
        "listing_url": "https://zylalabs.com/api-marketplace/social+media+%26+networking/tiktok+trending+videos+feed+api/15737",
        "params": {"country": "US", "category": "All", "maxVideos": "2"},
        "price_per_call_usd": 0.030419,
    },
}


def build_http_url(recipe: str) -> str:
    config = RECIPES[recipe]
    query = urllib.parse.urlencode(config["params"])
    return f"{config['gateway_url']}?{query}" if query else config["gateway_url"]


def build_mcp_call(recipe: str) -> dict:
    config = RECIPES[recipe]
    return {
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "call_api",
            "arguments": {
                "api_id": config["api_id"],
                "endpoint_id": config["endpoint_id"],
                "method": "GET",
                "params": {key: str(value) for key, value in config["params"].items()},
            },
        },
    }


def dry_run_payload(recipe: str, transport: str) -> dict:
    config = RECIPES[recipe]
    payload = {
        "dry_run": True,
        "recipe": recipe,
        "transport": transport,
        "price_per_call_usd": config["price_per_call_usd"],
        "listing_url": config["listing_url"],
    }
    if transport == "http":
        payload["request"] = {
            "method": "GET",
            "url": build_http_url(recipe),
            "headers": {"Authorization": "Bearer $ZYLA_API_KEY"},
            "params": config["params"],
        }
    else:
        payload["request"] = {
            "mcp_url": MCP_URL,
            "headers": {
                "Authorization": "Bearer $ZYLA_API_KEY",
                "Content-Type": "application/json",
                "Accept": "application/json, text/event-stream",
            },
            "body": build_mcp_call(recipe),
        }
    return payload


def _decode_body(raw: str, content_type: str):
    if "text/event-stream" in content_type:
        events = [line[5:].strip() for line in raw.splitlines() if line.startswith("data:")]
        if not events:
            raise RuntimeError("empty MCP event stream response")
        return json.loads(events[-1])
    return json.loads(raw) if raw.strip() else None


def _mcp_post(api_key: str, payload: dict, session_id: str | None = None):
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": USER_AGENT,
    }
    if session_id:
        headers["Mcp-Session-Id"] = session_id
    request = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        raw = response.read().decode("utf-8")
        content_type = response.headers.get("Content-Type") or ""
        return _decode_body(raw, content_type), response.headers.get("Mcp-Session-Id") or session_id


def call_mcp(recipe: str, api_key: str):
    init, session_id = _mcp_post(
        api_key,
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "zyla-mcp-recipes-python", "version": "1.0.0"},
            },
        },
    )
    if init and init.get("error"):
        raise RuntimeError(f"MCP initialize failed: {init['error']}")
    _mcp_post(api_key, {"jsonrpc": "2.0", "method": "notifications/initialized"}, session_id)
    answer, _ = _mcp_post(api_key, build_mcp_call(recipe), session_id)
    if not answer or answer.get("error"):
        raise RuntimeError(f"MCP call_api failed: {answer}")
    result = answer.get("result") or {}
    if result.get("isError"):
        text = "\n".join(part.get("text", "") for part in result.get("content") or [])
        raise RuntimeError(f"MCP call_api returned an error: {text[:500]}")
    text = "\n".join(part.get("text", "") for part in result.get("content") or [] if part.get("type") == "text")
    try:
        return json.loads(text)
    except ValueError:
        return text


def call_http(recipe: str, api_key: str):
    request = urllib.request.Request(
        build_http_url(recipe),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.loads(response.read().decode("utf-8"))


def parse_params(overrides: list[str]) -> dict[str, str]:
    parsed = {}
    for item in overrides:
        if "=" not in item:
            raise SystemExit(f"--param expects key=value, got {item!r}")
        key, value = item.split("=", 1)
        parsed[key] = value
    return parsed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--list", action="store_true", help="list recipe names and endpoints as JSON")
    parser.add_argument("--recipe", choices=sorted(RECIPES), help="workflow recipe to run")
    parser.add_argument("--transport", choices=["http", "mcp"], default="http", help="call the gateway directly or use the MCP server")
    parser.add_argument("--dry-run", action="store_true", help="print the exact request JSON without calling the network")
    parser.add_argument("--api-key", default=os.environ.get("ZYLA_API_KEY"), help="Zyla API key (default: ZYLA_API_KEY env var)")
    parser.add_argument("--param", action="append", default=[], metavar="KEY=VALUE", help="override a recipe query parameter")
    parser.add_argument("--output", help="also write the JSON answer to this file")
    args = parser.parse_args()

    if args.list:
        print(json.dumps({
            name: {
                "api_id": config["api_id"],
                "endpoint_id": config["endpoint_id"],
                "gateway_url": config["gateway_url"],
                "listing_url": config["listing_url"],
                "price_per_call_usd": config["price_per_call_usd"],
                "params": config["params"],
            }
            for name, config in RECIPES.items()
        }, indent=2))
        return 0
    if not args.recipe:
        parser.error("--recipe is required unless --list is used")
    if args.param:
        RECIPES[args.recipe]["params"].update(parse_params(args.param))

    if args.dry_run:
        print(json.dumps(dry_run_payload(args.recipe, args.transport), indent=2))
        return 0
    if not args.api_key:
        print("ZYLA_API_KEY is not set. Export it or pass --api-key, or use --dry-run.", file=sys.stderr)
        return 2
    try:
        answer = call_mcp(args.recipe, args.api_key) if args.transport == "mcp" else call_http(args.recipe, args.api_key)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        print(f"HTTP {exc.code}: {body[:600]}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    text = json.dumps(answer, indent=2, ensure_ascii=False)
    print(text)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
