#!/usr/bin/env python3
"""Kontroller för Numera-Plugin-Claude.

Kör: python3 scripts/check.py          (kontrollerar)
     python3 scripts/check.py --write  (bygger docs/tools.md ur docs/tools.json och kontrollerar)

Kontrollerar att:
- alla JSON-filer går att läsa och att versionerna i marketplace.json och plugin.json stämmer
- server.json följer det officiella MCP Registry-schemat (om jsonschema och schemat finns)
- varje SKILL.md har name som matchar mappen och en description
- varje verktyg som nämns i skills och README finns i docs/tools.json
- docs/tools.md är byggd ur docs/tools.json
- ingen text innehåller långa tankstreck (Numeras stilregel)
"""
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA_URL = "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json"
DASHES = ("–", "—")

# Ord i `backticks` som ser ut som verktyg men är parametrar, värden eller skillnamn.
NOT_TOOLS = {
    "voucher_id", "data_base64", "content_type", "file_name", "only_with_document", "include_document",
    "min_priority", "payouts_on_bank", "swish_on_bank", "still_to_ask", "employee_id", "ledig_med_lon",
    "waiting_for_approval", "other_mails", "not_scanned", "dry_run", "document_id", "item_id", "pay_date",
    "supplier_id", "invoice_voucher_id", "all_due", "eur_rate", "skattekonto", "depreciation_years",
    "receipt_id", "not_found", "use_agreed_fee", "include_baseline", "schedule_id", "installment_index", "income_year",
    "employee_ids", "payslip_ids", "include_reminder_fee", "quote_id", "foraldraledig", "kind",
    "finding_id", "bank_account", "target_invoice_voucher_id",
}

# Muses klassning (riktlinjerna 3.2, 2026-12-12): read, write eller sensitive (bokför, låser eller kostar).
MUSE_CLASS = {"read": "Read", "write": "Write", "sensitive": "Sensitive write"}

errors = []


def fail(msg):
    errors.append(msg)


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def load_json(path):
    try:
        return json.loads(read(path))
    except Exception as e:  # noqa: BLE001
        fail(f"{path}: går inte att läsa som JSON ({e})")
        return None


def build_tools_md(data):
    by_cat = {c["key"]: [] for c in data["categories"]}
    for t in data["tools"]:
        by_cat[t["category"]].append(t)
    out = [
        "# Numeras MCP-verktyg",
        "",
        f"Byggd ur `docs/tools.json` med `python3 scripts/check.py --write`. Synkad med huvudrepot {data['synced']}.",
        "Ändra inte den här filen för hand.",
        "",
        f"{len(data['tools'])} verktyg. **Läser** ändrar ingenting. **Ändrar** skapar eller ändrar utkast och register,",
        "och de få som bokför eller låser gör det bara när användaren uttryckligen ber om det.",
        "",
        "## For reviewers (Muse and other MCP clients)",
        "",
        "- **Endpoint:** `https://app.usenumera.se/mcp`, Streamable HTTP (POST only, no SSE).",
        "- **Auth:** OAuth 2.1 authorization code with PKCE (S256), public client, dynamic client registration at",
        "  `https://app.usenumera.se/oauth/register`. Metadata: `/.well-known/oauth-authorization-server` and",
        "  `/.well-known/oauth-protected-resource`. The owner of the books approves the connection in Numera and can",
        "  tick *Bara läsa* (read only): the connection then lists and accepts only the Read tools.",
        "- **Inputs and outputs:** full JSON schemas for every tool in",
        "  [server-card.json](https://app.usenumera.se/.well-known/mcp/server-card.json) and from `tools/list`.",
        "  Results carry `structuredContent` and a Swedish text summary.",
        "- **Side effects:** Read tools change nothing. Write tools create or change drafts and registers; nothing is",
        "  posted. Sensitive write tools post vouchers, issue invoices, post payroll, settle VAT or lock the year, and run",
        "  only when the user explicitly asks. Posted vouchers are sealed and can only be corrected with a reversing",
        "  voucher (Swedish Bookkeeping Act). Every change is recorded in Numera's change log.",
        "- **Errors and status:** tool errors return `isError: true` with a Swedish explanation (for example debit and",
        "  credit not balancing). An unknown or removed connection gets HTTP 401 or 404, a tool outside the connection's",
        "  scope gets JSON-RPC error -32602.",
        "- **Rate limits:** 120 requests per minute per connection, HTTP 429 above.",
        "- **Availability:** the three Kvittokollen tools appear only when the user has shared their e-mail with the",
        "  connection.",
        "",
        f"Muse classes: {sum(t['muse'] == 'read' for t in data['tools'])} Read, "
        f"{sum(t['muse'] == 'write' for t in data['tools'])} Write, "
        f"{sum(t['muse'] == 'sensitive' for t in data['tools'])} Sensitive write.",
        "",
    ]
    for c in data["categories"]:
        tools = by_cat[c["key"]]
        out += [f"## {c['sv']} ({c['en']})", "", "| Verktyg | Typ | Muse | Gör |", "|---|---|---|---|"]
        for t in tools:
            kind = "Läser" if t["read_only"] else "Ändrar"
            muse = MUSE_CLASS[t["muse"]]
            extra = f" ({t['availability']})" if t.get("availability") else ""
            out.append(f"| `{t['name']}` | {kind} | {muse} | {t['description_sv']}{extra} |")
        out.append("")
    out += ["## Promptar", "", "| Prompt | Titel |", "|---|---|"]
    for p in data["prompts"]:
        out.append(f"| `{p['name']}` | {p['title']} |")
    return "\n".join(out) + "\n"


def main():
    write = "--write" in sys.argv

    # JSON och versioner
    market = load_json(".claude-plugin/marketplace.json")
    tools_data = load_json("docs/tools.json")
    server = load_json("server.json")
    load_json("glama.json")
    if market:
        for p in market["plugins"]:
            plugin = load_json(os.path.join(p["source"], ".claude-plugin/plugin.json"))
            if plugin and plugin.get("version") != p.get("version"):
                fail(f"{p['name']}: version {p.get('version')} i marketplace.json men {plugin.get('version')} i plugin.json")

    # server.json mot schemat
    if server:
        if len(server.get("description", "")) > 100:
            fail("server.json: description är längre än 100 tecken")
        if not re.match(r"^[a-zA-Z0-9.-]+/[a-zA-Z0-9._-]+$", server.get("name", "")):
            fail("server.json: name har fel form")
        try:
            import jsonschema
            schema = json.loads(urllib.request.urlopen(SCHEMA_URL, timeout=15).read())
            jsonschema.validate(server, schema)
            print("server.json följer MCP Registry-schemat")
        except ImportError:
            print("jsonschema saknas, hoppar över schemakontrollen (pip install jsonschema)")
        except OSError as e:
            print(f"kunde inte hämta schemat ({e}), hoppar över schemakontrollen")
        except Exception as e:  # noqa: BLE001
            fail(f"server.json följer inte schemat: {e}")

    # Verktygslistan
    tool_names = set()
    prompt_names = set()
    if tools_data:
        names = [t["name"] for t in tools_data["tools"]]
        tool_names = set(names)
        prompt_names = {p["name"] for p in tools_data["prompts"]}
        if len(names) != len(tool_names):
            fail("docs/tools.json: samma verktyg finns två gånger")
        cats = {c["key"] for c in tools_data["categories"]}
        for t in tools_data["tools"]:
            if t["category"] not in cats:
                fail(f"docs/tools.json: {t['name']} har okänd kategori {t['category']}")
        md = build_tools_md(tools_data)
        if write:
            with open(os.path.join(ROOT, "docs/tools.md"), "w", encoding="utf-8") as f:
                f.write(md)
        elif not os.path.exists(os.path.join(ROOT, "docs/tools.md")) or read("docs/tools.md") != md:
            fail("docs/tools.md är inte byggd ur docs/tools.json, kör python3 scripts/check.py --write")

    # Skills
    skills_dir = os.path.join(ROOT, "plugins/numera/skills")
    skill_names = set(os.listdir(skills_dir))
    for skill in sorted(skill_names):
        path = f"plugins/numera/skills/{skill}/SKILL.md"
        text = read(path)
        m = re.match(r"^---\nname: (.+)\ndescription: (.+)\n---\n", text)
        if not m:
            fail(f"{path}: saknar frontmatter med name och description")
            continue
        if m.group(1).strip() != skill:
            fail(f"{path}: name är {m.group(1)} men mappen heter {skill}")
        if len(m.group(2)) > 1024:
            fail(f"{path}: description är längre än 1024 tecken")

    # Verktyg som nämns i texterna
    texts = [f"plugins/numera/skills/{s}/SKILL.md" for s in sorted(skill_names)] + ["README.md"]
    for path in texts:
        for token in set(re.findall(r"`([a-z]+(?:_[a-z0-9]+)+)`", read(path))):
            if token not in tool_names and token not in prompt_names and token not in NOT_TOOLS and token not in skill_names:
                fail(f"{path}: `{token}` finns inte bland verktygen i docs/tools.json")

    # Inga långa tankstreck
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for name in filenames:
            if name.endswith((".md", ".json", ".yml", ".yaml", ".txt")):
                rel = os.path.relpath(os.path.join(dirpath, name), ROOT)
                for n, line in enumerate(read(rel).splitlines(), 1):
                    if any(d in line for d in DASHES):
                        fail(f"{rel}:{n}: långt tankstreck")

    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} fel")
        sys.exit(1)
    print(f"Allt ok: {len(tool_names)} verktyg, {len(skill_names)} skills")


if __name__ == "__main__":
    main()
