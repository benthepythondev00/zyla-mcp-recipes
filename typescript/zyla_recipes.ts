#!/usr/bin/env node
/**
 * Run four Zyla API Hub workflow recipes over direct HTTP or the hosted MCP endpoint.
 *
 * Zero dependencies: Node 22.6+ runs this TypeScript file directly with
 * `node --experimental-strip-types typescript/zyla_recipes.ts` (Node 22.18+ needs no flag).
 * The Zyla API key is read from ZYLA_API_KEY or --api-key and is never printed.
 */

const MCP_URL = "https://mcp.zylalabs.com/mcp";
const USER_AGENT = "zyla-mcp-recipes/1.0";

type RecipeConfig = {
  api_id: number;
  endpoint_id: number;
  gateway_url: string;
  listing_url: string;
  params: Record<string, string>;
  price_per_call_usd: number;
};

const RECIPES: Record<string, RecipeConfig> = {
  "visa-tech-jobs": {
    api_id: 15880,
    endpoint_id: 46674,
    gateway_url:
      "https://zylalabs.com/api/15880/relocate-me-visa-tech-jobs-search-api/46674/search-visa-tech-jobs",
    listing_url:
      "https://zylalabs.com/api-marketplace/search+%26+discovery/relocate+me+visa+tech+jobs+search+api/15880",
    params: { keyword: "python", maxResults: "1" },
    price_per_call_usd: 0.060837,
  },
  "threads-user-history": {
    api_id: 15529,
    endpoint_id: 46502,
    gateway_url:
      "https://zylalabs.com/api/15529/threads-user-posts-history-api/46502/get-threads-user-posts",
    listing_url:
      "https://zylalabs.com/api-marketplace/social+media+%26+networking/threads+user+posts+history+api/15529",
    params: { usernames: "natgeo", mode: "posts", maxResults: "2" },
    price_per_call_usd: 0.03436,
  },
  "cars-com-deals": {
    api_id: 15816,
    endpoint_id: 45766,
    gateway_url:
      "https://zylalabs.com/api/15816/cars-com-used-vehicle-listings-and-deals-api/45766/search-cars-com-vehicle-listings",
    listing_url:
      "https://zylalabs.com/api-marketplace/automotive+%26+vehicle+data/cars+com+used+vehicle+listings+and+deals+api/15816",
    params: {
      zipCode: "90210",
      searchRadius: "50",
      stockType: "used",
      make: "bmw",
      model: "x5",
      minYear: "2019",
      maxYear: "2026",
      minPrice: "15000",
      maxPrice: "45000",
      maxMileage: "60000",
      dealRating: "great_deal,good_deal",
      maxListings: "1",
      includePhotos: "false",
      includeDealerInfo: "true",
      includeFlipScore: "true",
    },
    price_per_call_usd: 0.026871,
  },
  "tiktok-trending": {
    api_id: 15737,
    endpoint_id: 45721,
    gateway_url:
      "https://zylalabs.com/api/15737/tiktok-trending-videos-feed-api/45721/get-trending-videos-by-country",
    listing_url:
      "https://zylalabs.com/api-marketplace/social+media+%26+networking/tiktok+trending+videos+feed+api/15737",
    params: { country: "US", category: "All", maxVideos: "2" },
    price_per_call_usd: 0.030419,
  },
};

function buildHttpUrl(recipe: string): string {
  const config = RECIPES[recipe];
  const query = new URLSearchParams(config.params).toString();
  return query ? `${config.gateway_url}?${query}` : config.gateway_url;
}

function buildMcpCall(recipe: string): Record<string, unknown> {
  const config = RECIPES[recipe];
  const params: Record<string, string> = {};
  for (const [key, value] of Object.entries(config.params)) {
    params[key] = String(value);
  }
  return {
    jsonrpc: "2.0",
    id: 3,
    method: "tools/call",
    params: {
      name: "call_api",
      arguments: {
        api_id: config.api_id,
        endpoint_id: config.endpoint_id,
        method: "GET",
        params,
      },
    },
  };
}

function dryRunPayload(recipe: string, transport: string): Record<string, unknown> {
  const config = RECIPES[recipe];
  const payload: Record<string, unknown> = {
    dry_run: true,
    recipe,
    transport,
    price_per_call_usd: config.price_per_call_usd,
    listing_url: config.listing_url,
  };
  if (transport === "http") {
    payload.request = {
      method: "GET",
      url: buildHttpUrl(recipe),
      headers: { Authorization: "Bearer $ZYLA_API_KEY" },
      params: config.params,
    };
  } else {
    payload.request = {
      mcp_url: MCP_URL,
      headers: {
        Authorization: "Bearer $ZYLA_API_KEY",
        "Content-Type": "application/json",
        Accept: "application/json, text/event-stream",
      },
      body: buildMcpCall(recipe),
    };
  }
  return payload;
}

function decodeBody(raw: string, contentType: string): any {
  if (contentType.includes("text/event-stream")) {
    const events = raw
      .split(/\r?\n/)
      .filter((line) => line.startsWith("data:"))
      .map((line) => line.slice(5).trim());
    if (events.length === 0) {
      throw new Error("empty MCP event stream response");
    }
    return JSON.parse(events[events.length - 1]);
  }
  return raw.trim() ? JSON.parse(raw) : null;
}

async function mcpPost(
  apiKey: string,
  payload: Record<string, unknown>,
  sessionId?: string | null,
): Promise<{ answer: any; sessionId: string | null }> {
  const headers: Record<string, string> = {
    Authorization: `Bearer ${apiKey}`,
    "Content-Type": "application/json",
    Accept: "application/json, text/event-stream",
    "User-Agent": USER_AGENT,
  };
  if (sessionId) {
    headers["Mcp-Session-Id"] = sessionId;
  }
  const response = await fetch(MCP_URL, {
    method: "POST",
    headers,
    body: JSON.stringify(payload),
  });
  const raw = await response.text();
  if (!response.ok) {
    throw new Error(`MCP HTTP ${response.status}: ${raw.slice(0, 500)}`);
  }
  const nextSession = response.headers.get("Mcp-Session-Id") ?? sessionId ?? null;
  return { answer: decodeBody(raw, response.headers.get("Content-Type") ?? ""), sessionId: nextSession };
}

async function callMcp(recipe: string, apiKey: string): Promise<any> {
  const init = await mcpPost(apiKey, {
    jsonrpc: "2.0",
    id: 1,
    method: "initialize",
    params: {
      protocolVersion: "2025-06-18",
      capabilities: {},
      clientInfo: { name: "zyla-mcp-recipes-typescript", version: "1.0.0" },
    },
  });
  if (init.answer && init.answer.error) {
    throw new Error(`MCP initialize failed: ${JSON.stringify(init.answer.error)}`);
  }
  await mcpPost(
    apiKey,
    { jsonrpc: "2.0", method: "notifications/initialized" },
    init.sessionId,
  );
  const { answer } = await mcpPost(apiKey, buildMcpCall(recipe), init.sessionId);
  if (!answer || answer.error) {
    throw new Error(`MCP call_api failed: ${JSON.stringify(answer)}`);
  }
  const result = answer.result ?? {};
  if (result.isError) {
    const detail = (result.content ?? []).map((part: any) => part.text ?? "").join("\n");
    throw new Error(`MCP call_api returned an error: ${detail.slice(0, 500)}`);
  }
  const text = (result.content ?? [])
    .filter((part: any) => part.type === "text")
    .map((part: any) => part.text ?? "")
    .join("\n");
  try {
    return JSON.parse(text);
  } catch {
    return text;
  }
}

async function callHttp(recipe: string, apiKey: string): Promise<any> {
  const response = await fetch(buildHttpUrl(recipe), {
    headers: {
      Authorization: `Bearer ${apiKey}`,
      Accept: "application/json",
      "User-Agent": USER_AGENT,
    },
  });
  const body = await response.text();
  if (!response.ok) {
    throw new Error(`HTTP ${response.status}: ${body.slice(0, 500)}`);
  }
  return JSON.parse(body);
}

function parseArgs(argv: string[]): Record<string, any> {
  const args: Record<string, any> = { params: [] };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--list" || arg === "--dry-run") {
      args[arg.slice(2).replace(/-/g, "_")] = true;
    } else if (arg === "--recipe" || arg === "--transport" || arg === "--api-key" || arg === "--output" || arg === "--param") {
      if (i + 1 >= argv.length) {
        throw new Error(`${arg} needs a value`);
      }
      const value = argv[i + 1];
      i += 1;
      if (arg === "--param") {
        args.params.push(value);
      } else {
        args[arg.slice(2).replace(/-/g, "_")] = value;
      }
    } else if (arg === "--help" || arg === "-h") {
      args.help = true;
    } else {
      throw new Error(`unknown argument: ${arg}`);
    }
  }
  return args;
}

async function main(): Promise<number> {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log("Usage: zyla_recipes.ts --recipe <name> [--transport http|mcp] [--dry-run] [--param key=value] [--output file]");
    console.log(`Recipes: ${Object.keys(RECIPES).join(", ")}`);
    return 0;
  }
  if (args.list) {
    const listing: Record<string, unknown> = {};
    for (const [name, config] of Object.entries(RECIPES)) {
      listing[name] = {
        api_id: config.api_id,
        endpoint_id: config.endpoint_id,
        gateway_url: config.gateway_url,
        listing_url: config.listing_url,
        price_per_call_usd: config.price_per_call_usd,
        params: config.params,
      };
    }
    console.log(JSON.stringify(listing, null, 2));
    return 0;
  }
  const recipe = args.recipe;
  if (!recipe) {
    console.error("--recipe is required unless --list is used");
    return 2;
  }
  if (!RECIPES[recipe]) {
    console.error(`unknown recipe: ${recipe}`);
    return 2;
  }
  const transport = args.transport ?? "http";
  if (transport !== "http" && transport !== "mcp") {
    console.error("--transport must be http or mcp");
    return 2;
  }
  for (const item of args.params as string[]) {
    const index = item.indexOf("=");
    if (index < 0) {
      console.error(`--param expects key=value, got ${item}`);
      return 2;
    }
    RECIPES[recipe].params[item.slice(0, index)] = item.slice(index + 1);
  }
  if (args.dry_run) {
    console.log(JSON.stringify(dryRunPayload(recipe, transport), null, 2));
    return 0;
  }
  const apiKey = args.api_key ?? process.env.ZYLA_API_KEY;
  if (!apiKey) {
    console.error("ZYLA_API_KEY is not set. Export it or pass --api-key, or use --dry-run.");
    return 2;
  }
  try {
    const answer = transport === "mcp" ? await callMcp(recipe, apiKey) : await callHttp(recipe, apiKey);
    const text = JSON.stringify(answer, null, 2);
    console.log(text);
    if (args.output) {
      const { writeFile } = await import("node:fs/promises");
      await writeFile(args.output, `${text}\n`, "utf-8");
    }
    return 0;
  } catch (error) {
    console.error(`Error: ${error instanceof Error ? error.message : String(error)}`);
    return 1;
  }
}

main().then((code) => {
  process.exitCode = code;
});
