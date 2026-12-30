"""Checks the files of this plugin: python tests/check.py (nothing to install)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
TOOLS = {"list_businesses", "search", "list_products", "price_items", "list_orders", "get_document_template", "save_document_template"}


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


names = [".claude-plugin/plugin.json", ".codex-plugin/plugin.json", "plugin.json"]
found = {(load(n)["name"], load(n)["version"]) for n in names}
assert len(found) == 1, f"name or version differs: {found}"
codex = load(".codex-plugin/plugin.json")
for key in ("skills", "mcpServers"):
    assert (ROOT / codex[key]).exists(), key
assert load(codex["mcpServers"])["mcpServers"]["laris"]["url"] == "https://larisniaga.com/api/mcp"
assert load(".mcp.json")["mcpServers"]["laris"]["url"] == "${user_config.server}/api/mcp"
assert load(".claude-plugin/plugin.json")["userConfig"]["server"]["default"] == "https://larisniaga.com"
assert load(".claude-plugin/marketplace.json")["plugins"][0]["name"] == "laris"

skill, readme = ((ROOT / f).read_text(encoding="utf-8") for f in ("skills/laris/SKILL.md", "README.md"))
assert re.match(r"---\nname: laris\ndescription: .+\n---\n", skill)
for tool in TOOLS:
    assert f"`{tool}`" in skill and f"`{tool}`" in readme, f"{tool} is not explained"
print("ok")
