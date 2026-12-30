# LARIS for AI tools

[![M8ven Score](https://m8ven.ai/badge/mcp/larisniaga-laris-plugin-dw742c?v=021ac437affd2efab4d530f42e1d799e)](https://m8ven.ai/mcp/larisniaga-laris-plugin-dw742c?s=readme)

Lets an AI tool search your LARIS records and work out prices with your own price rules. It cannot send or approve anything. The one thing it can save is a suggested look for your papers, only if you allow it, and nothing changes until you accept it in LARIS.

Works with [Claude Code](#claude-code), [Claude](#claude), [Codex](#codex), [OpenClaw](#openclaw), [Antigravity](#antigravity) and other tools that speak MCP.

You need no key. The tool opens LARIS in your browser, you sign in as the owner, choose what it may use and press **Allow**.

## Claude Code

Run this once, then type `/mcp`, choose laris and Authenticate.

```
claude mcp add --transport http --scope user laris https://larisniaga.com/api/mcp
```

Or install this plugin, which also brings the instructions in `skills/`:

```
/plugin marketplace add larisniaga/laris-plugin
/plugin install laris@laris
```

Then type `/mcp`, choose laris and Authenticate, the same as above. You sign in once; Claude Code keeps the sign-in.

## Claude

On the web, desktop or phone: in the settings for connectors, add a custom connector with the address `https://larisniaga.com/api/mcp`.

## Codex

```
codex mcp add laris --url https://larisniaga.com/api/mcp
```

Your browser opens LARIS: sign in and press **Allow**. Or install this plugin, which also brings the instructions in `skills/`:

```
codex plugin marketplace add larisniaga/laris-plugin
codex plugin add laris@laris
codex mcp login laris
```

## OpenClaw

The first line brings the instructions in `skills/`; OpenClaw asks you to confirm it. The other two connect LARIS and open your browser: sign in and press **Allow**.

```
openclaw plugins install laris --marketplace larisniaga/laris-plugin
openclaw mcp add laris --url https://larisniaga.com/api/mcp --transport streamable-http --auth oauth
openclaw mcp login laris
```

Check it with `openclaw mcp doctor laris --probe`.

**Who can ask it?** Everybody who can message your OpenClaw uses your one sign-in to LARIS. Connect only an OpenClaw that answers you alone, not one in a group or one your customers write to.

## Antigravity

Add this to `~/.gemini/config/mcp_config.json`, then open MCP Servers, choose laris and Authenticate.

```json
{ "mcpServers": { "laris": { "serverUrl": "https://larisniaga.com/api/mcp" } } }
```

To add the instructions in `skills/` as well:

```
git clone https://github.com/larisniaga/laris-plugin
agy plugin install laris-plugin
```

## Good to know

**Your own Enterprise server**: use its address instead of `larisniaga.com`. In Codex and OpenClaw use the `mcp add` line for that; the plugin itself always points to larisniaga.com there.

**Several businesses**: press "Allow, then add another business" and sign in to the next one. The tool then asks which business you mean.

**A tool that cannot open a browser**: in LARIS, Connect to external platforms, create a key with "This key is for an AI tool (MCP)" ticked, and send it as `Authorization: Bearer lar_...`.

## Make it your own

Most of it needs no file. In LARIS, open **Connect to external platforms**:

| You want | Where |
|---|---|
| Your own commands, for example `/week-plan` or `/price-reply` | Your own commands. Write what the tool should do; a word in curly brackets such as `{product}` is asked for each time. In Claude Code type `/` and the name |
| Only some tools or kinds of records | AI tools, Change |
| Your own instructions, for example "answer in Malay" | AI tools, Change, Your own instructions |

A change there reaches every connected tool at once. `list_orders` (what is due, late or unpaid, without customer names) is off until the owner ticks it.

To go further, copy this folder: change `skills/laris/SKILL.md`, or add a folder with its own `SKILL.md` beside it. It is open source (Apache-2.0).

## What each tool may do

Every tool says so itself, with the four hints of MCP, so your AI tool can warn you first.

| Tool | Reads only | Can delete or overwrite | Safe to repeat | Reaches other systems |
|---|---|---|---|---|
| `list_businesses`, `search`, `list_products`, `price_items`, `list_orders`, `get_document_template` | yes | no | yes | no |
| `save_document_template` | no: it leaves a suggestion for the owner | no | yes | no |

This plugin holds no program of its own: only instructions and the address of LARIS. `python tests/check.py` checks its files.

To change, pause or stop a tool: LARIS, Connect to external platforms, AI tools.

## Help

[Guide for developers](https://larisniaga.com/#/developers) · [Support](https://larisniaga.com/#/support) · [Report a problem](https://larisniaga.com/#/report)

LARIS is made by Solventure Technologies. This plugin is open source under the [Apache License 2.0](LICENSE).
