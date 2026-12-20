"""Offline checks for the Zyla API Hub MCP recipes and starter SDKs repository."""
from __future__ import annotations

import ast
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
import zyla_recipes  # noqa: E402

PROHIBITED = ("github.io", "apify", "rapidapi", "api.market", "mcpize", "apihub", "apilayer", "/home/paseo")
EXPECTED_ROWS = {
    "visa-tech-jobs": 1,
    "threads-user-history": 2,
    "cars-com-deals": 1,
    "tiktok-trending": 2,
}
REQUIRED_KEYS = {
    "visa-tech-jobs": {"job_id", "title", "company", "location", "url", "is_partner_ad", "remote_scope"},
    "threads-user-history": {"record_type", "id", "url", "username", "text", "posted_at", "likes", "replies", "reposts"},
    "cars-com-deals": {"listing_id", "url", "title", "price", "mileage", "deal_rating", "vin", "price_history", "dealer", "flip_score"},
    "tiktok-trending": {"country", "category", "rank", "video_id", "url", "play_count", "like_count", "engagement_rate", "author_username"},
}


def snapshot() -> dict:
    return json.loads((ROOT / "schema" / "apis.json").read_text(encoding="utf-8"))


def strip_code_fences(markdown: str) -> str:
    return re.sub(r"```.*?```", "", markdown, flags=re.S)


class BundleTests(unittest.TestCase):
    def test_snapshot_and_examples(self):
        data = snapshot()
        self.assertEqual(data["captured_at"], "2026-12-20")
        self.assertEqual(data["mcp_endpoint"], "https://mcp.zylalabs.com/mcp")
        apis = {api["recipe"]: api for api in data["apis"]}
        self.assertEqual(set(apis), set(EXPECTED_ROWS))
        self.assertEqual(apis["visa-tech-jobs"]["zyla_listing_id"], 15880)
        self.assertEqual(apis["visa-tech-jobs"]["price_per_call_usd"], 0.060837)
        self.assertEqual(apis["threads-user-history"]["zyla_listing_id"], 15529)
        self.assertEqual(apis["threads-user-history"]["price_per_call_usd"], 0.03436)
        self.assertEqual(apis["cars-com-deals"]["zyla_listing_id"], 15816)
        self.assertEqual(apis["cars-com-deals"]["price_per_call_usd"], 0.026871)
        self.assertEqual(apis["tiktok-trending"]["zyla_listing_id"], 15737)
        self.assertEqual(apis["tiktok-trending"]["price_per_call_usd"], 0.030419)
        for recipe, api in apis.items():
            rows = json.loads((ROOT / api["example_file"]).read_text(encoding="utf-8"))
            self.assertIsInstance(rows, list)
            self.assertEqual(len(rows), EXPECTED_ROWS[recipe])
            self.assertTrue(REQUIRED_KEYS[recipe].issubset(rows[0]), recipe)
            self.assertTrue(api["zyla_listing_url"].startswith("https://zylalabs.com/api-marketplace/"))
            self.assertTrue(api["monthly_plans"])
            for endpoint in api["endpoints"]:
                self.assertTrue(endpoint["url"].startswith("https://zylalabs.com/api/"))

    def test_openapi_specs_match_snapshot(self):
        data = snapshot()
        for api in data["apis"]:
            path = ROOT / api["openapi_file"]
            self.assertTrue(path.is_file(), api["openapi_file"])
            spec = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(spec["openapi"], "3.1.0")
            self.assertEqual(spec["info"]["x-zyla"]["listingId"], api["zyla_listing_id"])
            self.assertEqual(spec["info"]["x-zyla"]["productKey"], api["product_key"])
            self.assertEqual(spec["info"]["x-zyla"]["listingUrl"], api["zyla_listing_url"])
            server = spec["servers"][0]["url"]
            for endpoint in api["endpoints"]:
                self.assertEqual(server + "/" + str(endpoint["endpoint_id"]) + "/" + endpoint["url"].rsplit("/", 1)[-1], endpoint["url"])
                self.assertIn(f"/{endpoint['endpoint_id']}/{endpoint['url'].rsplit('/', 1)[-1]}", spec["paths"])
            auth = spec["components"]["securitySchemes"]["zylaApiKey"]
            self.assertEqual(auth["name"], "Authorization")
            self.assertEqual(auth["in"], "header")
            text = path.read_text(encoding="utf-8").lower()
            for bad in PROHIBITED:
                self.assertNotIn(bad, text, f"{bad} in {api['openapi_file']}")

    def test_recipe_pages_have_exact_curl_and_output(self):
        data = snapshot()
        for api in data["apis"]:
            recipe = api["recipe"]
            page = (ROOT / api["recipe_file"]).read_text(encoding="utf-8")
            self.assertIn(f"# ", page)
            self.assertIn(api["zyla_listing_url"], page)
            self.assertIn(api["endpoints"][0]["url"], page)
            self.assertIn(f"`{api['zyla_listing_id']}`", page)
            self.assertIn(f"`{api['endpoints'][0]['endpoint_id']}`", page)
            self.assertIn("Authorization: Bearer $ZYLA_API_KEY", page)
            expected_url = zyla_recipes.build_http_url(recipe)
            self.assertIn(expected_url, page)
            rows = json.loads((ROOT / api["example_file"]).read_text(encoding="utf-8"))
            self.assertIn(json.dumps(rows, indent=2, ensure_ascii=False), page)
            self.assertIn(f"python3 python/zyla_recipes.py --recipe {recipe}", page)
            self.assertIn(f"typescript/zyla_recipes.ts --recipe {recipe}", page)
            mcp_body = zyla_recipes.build_mcp_call(recipe)
            self.assertIn(json.dumps(mcp_body, indent=2), page)
            for parameter in api["endpoints"][0]["params"]:
                self.assertIn(parameter["key"], page)

    def test_readme_mcp_and_machine_files(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        data = snapshot()
        for api in data["apis"]:
            self.assertIn(api["zyla_listing_url"], readme)
            self.assertIn(api["recipe_file"], readme)
        for needle in (
            "https://mcp.zylalabs.com/mcp",
            "https://zylalabs.com/docs/mcp",
            "https://listingrail.com/zyla/README.md",
            "mcp/claude-code.md",
            "mcp/cursor.mcp.json",
            "mcp/codex.config.toml",
            "mcp/openai_agents_sdk.py",
            "python/zyla_recipes.py",
            "typescript/zyla_recipes.ts",
            "schema/apis.json",
        ):
            self.assertIn(needle, readme)

        cursor = json.loads((ROOT / "mcp" / "cursor.mcp.json").read_text(encoding="utf-8"))
        self.assertEqual(cursor["mcpServers"]["zyla"]["url"], "https://mcp.zylalabs.com/mcp")
        cursor_key = json.loads((ROOT / "mcp" / "cursor-api-key.mcp.json").read_text(encoding="utf-8"))
        self.assertEqual(
            cursor_key["mcpServers"]["zyla"]["headers"]["Authorization"],
            "Bearer YOUR_ZYLA_API_KEY",
        )
        codex = (ROOT / "mcp" / "codex.config.toml").read_text(encoding="utf-8")
        try:
            import tomllib

            parsed = tomllib.loads(codex)
            self.assertEqual(parsed["mcp_servers"]["zyla"]["url"], "https://mcp.zylalabs.com/mcp")
            self.assertEqual(
                parsed["mcp_servers"]["zyla"]["http_headers"]["Authorization"],
                "Bearer YOUR_ZYLA_API_KEY",
            )
        except ImportError:
            self.assertIn('url = "https://mcp.zylalabs.com/mcp"', codex)
        claude = (ROOT / "mcp" / "claude-code.md").read_text(encoding="utf-8")
        self.assertIn("claude mcp add --transport http --scope user zyla https://mcp.zylalabs.com/mcp", claude)
        self.assertIn("--header \"Authorization: Bearer $ZYLA_API_KEY\"", claude)
        agents_source = (ROOT / "mcp" / "openai_agents_sdk.py").read_text(encoding="utf-8")
        ast.parse(agents_source)
        for needle in ("MCPServerStreamableHttp", "https://mcp.zylalabs.com/mcp", "ZYLA_API_KEY", "Authorization"):
            self.assertIn(needle, agents_source)
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\nname: zyla-mcp-recipes\n"))
        llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
        for api in data["apis"]:
            self.assertIn(api["recipe_file"], llms)

    def test_mcp_examples(self):
        search = json.loads((ROOT / "examples" / "mcp" / "search-catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(search["apis"][0]["id"], 15529)
        self.assertEqual(search["apis"][0]["endpoints"][0]["id"], 46502)
        info = json.loads((ROOT / "examples" / "mcp" / "get-api-info.json").read_text(encoding="utf-8"))
        self.assertEqual(info["id"], 15880)
        self.assertEqual(info["price_per_call_usd"], 0.060837)
        self.assertEqual(info["endpoints"][0]["id"], 46674)
        mcp_readme = (ROOT / "mcp" / "README.md").read_text(encoding="utf-8")
        self.assertIn('"id": 15529', mcp_readme)
        self.assertIn("call_api", mcp_readme)

    def test_no_prohibited_text_or_dashes(self):
        generated = {"examples", "openapi", "schema"}
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            rel = path.relative_to(ROOT)
            if rel.as_posix() == "tests/test_bundle.py":
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            lowered = text.lower()
            for bad in PROHIBITED:
                self.assertNotIn(bad, lowered, f"{bad} in {rel}")
            if rel.parts[0] in generated:
                continue
            if path.suffix == ".md":
                text = strip_code_fences(text)
            self.assertNotIn("\u2014", text, f"em dash in {rel}")
            self.assertNotIn("\u2013", text, f"en dash in {rel}")

    def test_python_cli_dry_run_and_overrides(self):
        env = dict(os.environ)
        env.pop("ZYLA_API_KEY", None)
        listed = subprocess.run(
            [sys.executable, str(ROOT / "python" / "zyla_recipes.py"), "--list"],
            capture_output=True, text=True, check=True, env=env,
        )
        self.assertEqual(set(json.loads(listed.stdout)), set(EXPECTED_ROWS))
        for recipe in EXPECTED_ROWS:
            for transport in ("http", "mcp"):
                result = subprocess.run(
                    [sys.executable, str(ROOT / "python" / "zyla_recipes.py"),
                     "--recipe", recipe, "--transport", transport, "--dry-run"],
                    capture_output=True, text=True, check=True, env=env,
                )
                payload = json.loads(result.stdout)
                self.assertEqual(payload, zyla_recipes.dry_run_payload(recipe, transport))
        override = subprocess.run(
            [sys.executable, str(ROOT / "python" / "zyla_recipes.py"),
             "--recipe", "visa-tech-jobs", "--param", "keyword=rust", "--dry-run"],
            capture_output=True, text=True, check=True, env=env,
        )
        self.assertIn("keyword=rust", json.loads(override.stdout)["request"]["url"])
        missing_key = subprocess.run(
            [sys.executable, str(ROOT / "python" / "zyla_recipes.py"), "--recipe", "visa-tech-jobs"],
            capture_output=True, text=True, env=env,
        )
        self.assertEqual(missing_key.returncode, 2)
        self.assertIn("ZYLA_API_KEY", missing_key.stderr)

    def test_typescript_cli_matches_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not installed")
        env = dict(os.environ)
        env.pop("ZYLA_API_KEY", None)
        for recipe in EXPECTED_ROWS:
            for transport in ("http", "mcp"):
                py = subprocess.run(
                    [sys.executable, str(ROOT / "python" / "zyla_recipes.py"),
                     "--recipe", recipe, "--transport", transport, "--dry-run"],
                    capture_output=True, text=True, check=True, env=env,
                )
                ts = subprocess.run(
                    [node, "--experimental-strip-types", str(ROOT / "typescript" / "zyla_recipes.ts"),
                     "--recipe", recipe, "--transport", transport, "--dry-run"],
                    capture_output=True, text=True, check=True, env=env,
                )
                self.assertEqual(json.loads(py.stdout), json.loads(ts.stdout), f"{recipe} {transport}")


if __name__ == "__main__":
    unittest.main()
