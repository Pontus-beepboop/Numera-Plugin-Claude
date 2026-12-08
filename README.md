# Numera MCP server and Claude plugin

[![mcptry](https://mcptry.com/badge/io.github.Pontus-beepboop/numera)](https://mcptry.com/servers/io.github.Pontus-beepboop/numera)

**Swedish bookkeeping for Claude and ChatGPT.** [Numera](https://usenumera.se) is a Swedish bookkeeping app for sole traders (enskild firma) and limited companies (aktiebolag): BAS chart of accounts, VAT (moms), payroll and employer declarations, Peppol e-invoicing, and year-end with K2 and NE. Your books are end-to-end encrypted, and Numera has a built-in MCP server with 117 tools, so Claude, ChatGPT and other MCP clients can read the books, draft vouchers and invoices, and help you close the month.

- Remote MCP endpoint: `https://app.usenumera.se/mcp` (Streamable HTTP, OAuth 2.1 with PKCE)
- Website: [usenumera.se](https://usenumera.se)
- REST API and webhooks: [usenumera.se/api](https://usenumera.se/api)
- This repo: the Claude plugin (skills and the Mac connector), the tool list and the MCP Registry metadata

[Svensk sammanfattning längre ner](#svenska)

---

## Safety model: the AI suggests, you decide

- **Drafts first.** Receipts, invoices, quotes, payroll and payouts are created as drafts. You review them in Numera.
- **Posting only on request.** Tools that post, issue or lock (`book_vouchers`, `issue_invoice`, `post_payslips`, `settle_vat`, `close_year` and a few others) run only when you explicitly ask, for example "book the drafts". Every voucher an assistant posts is marked as posted by the assistant, logged in the audit trail and listed back to you.
- **Nothing is sent or deleted.** The assistant never sends an invoice, never files a declaration and cannot delete anything in the books.
- **Swedish bookkeeping law is enforced by Numera, not by the prompt.** Posted vouchers are sealed and can only be corrected with a reversing voucher. Locked fiscal years and settled VAT periods block every change, for the AI as well. Each proposal is checked before it is saved: debit equals credit, the accounts exist, VAT matches the company's registration and the cash or accrual method is followed. Payroll accounts are blocked in free-form proposals.
- **Encrypted sync.** The books live on your devices and sync end-to-end encrypted through Numera's server. The server can only read them while an assistant calls it with your connection's key. During a session the working copy is encrypted on disk and removed after 30 minutes of inactivity (at most 8 hours) or when you remove the connection.
- **You consent first.** Connecting an assistant shares the books with that assistant's provider (Anthropic or OpenAI). Numera warns you and asks for confirmation before a connection is created, and you can remove it at any time.

## Quick start

You need a Numera account (free trial at [usenumera.se](https://usenumera.se)) and a Claude or ChatGPT plan that supports custom connectors.

### Claude Desktop and claude.ai

1. Open **Settings → Connectors** (in the desktop app: **Customize → Connectors**), click **+** and choose **Add custom connector**.
2. Name it **Numera** and paste `https://app.usenumera.se/mcp`. Click **Add**, then **Connect**.
3. Sign in to Numera, pick the company, read the warning and approve. Start a new chat.

Optional: add the workflows (skills) from this repo. In the desktop app go to **Customize → Plugins → Add marketplace → Add from a repository**, paste `Pontus-beepboop/Numera-Plugin-Claude` and install **Numera**. Using the Numera app on a Mac? Also install **Numera på Mac** to connect to the local app instead of the server.

### Claude Code

1. Add the server:
   ```
   claude mcp add --transport http numera https://app.usenumera.se/mcp
   ```
2. Start Claude Code, run `/mcp` and sign in to Numera.
3. Optional skills:
   ```
   /plugin marketplace add Pontus-beepboop/Numera-Plugin-Claude
   /plugin install numera@numera
   ```

### ChatGPT

1. Turn on **Developer mode** under **Settings → Apps** (the label can differ by plan).
2. Create an app with the URL `https://app.usenumera.se/mcp` and **OAuth** authentication.
3. Sign in to Numera and approve. Pick Numera in the chat's tool menu.

### Other MCP clients

Any client that supports Streamable HTTP and OAuth (dynamic client registration, PKCE, `https` or `localhost` redirects) can connect to `https://app.usenumera.se/mcp`. Clients without OAuth can use a personal connection URL created in Numera under **Settings → Claude and ChatGPT**. That URL is a key to your books: never share it.

## Example prompts

| Svenska | English |
|---|---|
| Bokför det här kvittot (with a photo or PDF) | Book this receipt |
| Visa resultaträkningen för Q4 | Show the income statement for Q4 |
| Skapa en faktura till Bergs Bygg AB på 10 timmar konsulttid à 950 kr | Create an invoice to Bergs Bygg AB for 10 hours of consulting at 950 SEK |
| Hur mycket moms ska jag betala och när? | How much VAT do I owe, and when is it due? |
| Gör en offert till Lindqvist Café, gör den till faktura när de har godkänt | Draft a quote for Lindqvist Café and turn it into an invoice once accepted |
| Vilka leverantörsfakturor förfaller nästa vecka? | Which supplier invoices are due next week? |
| Kör lönerna för november med lönedag den 25:e | Run November payroll with the 25th as pay day |
| Kolla om något saknas i bokföringen | Check my books for errors and gaps |
| Gör klart oktober | Close October |
| Är vi redo för bokslutet? | Are we ready for year-end? |

## Tools

117 tools in eleven groups. Full list with descriptions and read or write status: [docs/tools.md](docs/tools.md) (machine readable: [docs/tools.json](docs/tools.json)).

| Group | Tools |
|---|---|
| Company and overview | `get_company`, `list_companies`, `lookup_company`, `setup_company`, `save_company_instructions`, `list_notifications`, `audit`, `dismiss_duplicate`, `month_close_status`, `numera_receipts` |
| Vouchers, drafts and documents | `list_drafts`, `get_voucher`, `attach_document`, `list_vouchers`, `search_accounts`, `account_balances`, `propose_booking`, `propose_opening_balance`, `book_vouchers`, `correct_voucher`, `list_voucher_gaps`, `list_voucher_comments`, `add_voucher_comment`, `resolve_voucher_comment`, `save_counterparty_rule`, `list_invoice_inbox`, `import_invoice_inbox`, `find_receipts_in_mail`, `read_mail`, `import_receipts_from_mail` |
| Invoices, quotes, customers and articles | `list_invoices`, `create_invoice_draft`, `issue_invoice`, `invoice_send_options`, `create_credit_note`, `register_payment`, `batch_remind_overdue`, `payment_details`, `quote_responses`, `quote_to_invoice`, `list_recurring_invoices`, `save_recurring_invoice`, `run_recurring_invoices`, `list_customers`, `create_customer`, `update_customer`, `list_articles`, `save_article` |
| Suppliers, purchasing and stock | `list_suppliers`, `save_supplier`, `supplier_overview`, `supplier_credit_note`, `settle_supplier_credit`, `attest_status`, `list_purchase_orders`, `save_purchase_order`, `receive_purchase_order`, `list_stock`, `save_stock_item`, `stock_change` |
| Bank and daily takings | `list_bank_transactions`, `import_bank_transactions`, `match_bank_transaction`, `fetch_bank_transactions`, `list_day_cash`, `add_day_cash`, `swish_to_day_cash`, `propose_payout`, `fetch_day_cash`, `import_ecommerce_payout` |
| VAT and tax | `vat_report`, `settle_vat`, `oss_report`, `control_statements`, `ab_tax_overview` |
| Payroll, staff, time and mileage | `list_employees`, `save_employee`, `run_payroll`, `post_payslips`, `payroll_summary`, `book_agi_payment`, `book_vacation_accrual`, `list_tax_tables`, `list_absences`, `add_absence`, `add_hours`, `unsocial_rules`, `save_unsocial_rule`, `personnel_reminders`, `list_staff_reports`, `list_time`, `add_time`, `attest_time`, `list_mileage`, `add_mileage_trip` |
| Projects | `list_projects`, `project_summary`, `save_project`, `set_project`, `bill_project` |
| Reports, budget and KPIs | `report`, `financial_kpis`, `cashflow_forecast`, `budget_report`, `save_budget`, `list_cost_centers`, `save_cost_center` |
| Accruals, fixed assets and year-end | `list_accruals`, `create_accrual`, `post_accrual_month`, `list_assets`, `set_depreciation_plan`, `book_depreciation`, `year_end_readiness`, `close_year` |
| Import and export | `export_sie`, `import_sie` |

Tool descriptions and answers are in Swedish, since the books follow Swedish rules. Claude and ChatGPT handle that fine in any language. Tools carry MCP annotations (`readOnlyHint`), and the mail tools need the mailbox to be connected in Numera's receipt finder.

The server also exposes two prompts: `bokfor_utkast` (book my drafts) and `oversikt` (how is the business doing).

## Skills in the Claude plugin

| Skill | What it does |
|---|---|
| `setup` | Connects Claude to Numera and checks the connection |
| `foretag` | Sets up a new company in the chat from the organisation number |
| `start` | Short overview: profit, VAT due, bank, drafts, incoming e-invoices, next steps |
| `bokfor` | Books receipts and invoices: reads the document, proposes the entry, posts on request |
| `kvitton` | Finds receipts and invoices in your email and imports them as drafts |
| `faktura` | Invoices, quotes, recurring invoices, payments, reminders, customers and articles |
| `leverantor` | Supplier invoices, incoming e-invoices, approval, payments, purchase orders and stock |
| `dagskassa` | Daily takings from card, Swish, cash register, Zettle, SumUp, Stripe, Shopify and Klarna |
| `moms` | VAT return box by box, VAT settlement and EU OSS |
| `lon` | Payroll, payslips, employer declaration totals and employees |
| `personal` | Absence, sick leave, hours, overtime and staff reminders |
| `rapport` | Income statement, balance sheet, KPIs, cash flow forecast, budget, projects |
| `manad` | Month-end close checklist |
| `bokslut` | Year-end: checklist, depreciation, accruals, KU31, closing the year, SIE export |
| `kolla` | Read-only audit with a prioritised to-do list |

## License

The plugin, skills and documentation in this repo are MIT licensed, see [LICENSE](LICENSE). Numera itself and its server are proprietary.

## Support

[support@usenumera.se](mailto:support@usenumera.se). Numera and the assistants are tools: check your VAT return before you file it, and consider having an accountant review the year-end.

---

<a id="svenska"></a>

## Svenska

**Numera** är ett svenskt bokföringsprogram för enskild firma och aktiebolag, med BAS-kontoplanen, moms, löner och arbetsgivardeklaration, e-faktura via Peppol och bokslut med K2 och NE-bilaga. Bokföringen är krypterad hela vägen, och Numera har en inbyggd MCP-server med 117 verktyg. Claude, ChatGPT och andra AI-assistenter kan läsa bokföringen, lägga in kvitton och fakturor som utkast och hjälpa dig med månadsavslut, moms och bokslut.

**Säkerhet: AI:n föreslår, du bestämmer.** Allt blir utkast som du granskar. Assistenten bokför, gör klart fakturor, bokför löner, avräknar moms eller låser året bara när du uttryckligen ber om det, och visar allt den bokfört. Den skickar aldrig fakturor, lämnar aldrig in deklarationer och kan inte ta bort något. Bokförda verifikationer rättas bara med en rättelseverifikation, och låsta räkenskapsår och avräknade momsperioder går inte att ändra, inte heller för AI:n. Synken är krypterad, och Numera ber om ditt godkännande innan bokföringen delas med Claude eller ChatGPT.

**Kom igång i tre steg:**

1. **Claude (appen eller claude.ai):** Inställningar → Connectors, **Add custom connector**, namnet **Numera** och adressen `https://app.usenumera.se/mcp`. Klicka på Connect, logga in i Numera och godkänn.
2. **Claude Code:** `claude mcp add --transport http numera https://app.usenumera.se/mcp`, och sedan `/mcp` för att logga in.
3. **ChatGPT:** slå på utvecklarläget under Inställningar, Appar, skapa en app med samma adress och OAuth, logga in och godkänn.

Vill du ha Numeras arbetsflöden i Claude-appen: **Customize → Plugins → Add marketplace → Add from a repository**, klistra in `Pontus-beepboop/Numera-Plugin-Claude` och installera **Numera**. Använder du Numera-appen på en Mac kan du i stället installera **Numera på Mac** (slå först på *Låt Claude och ChatGPT hjälpa till* under Inställningar → AI-hjälp i Numera).

**Prova till exempel:** *Bokför det här kvittot*, *Visa resultaträkningen för Q4*, *Skapa en faktura till Bergs Bygg AB på 10 timmar à 950 kr*, *Hur mycket moms ska jag betala?*, *Gör klart oktober*.

Läs mer på [usenumera.se](https://usenumera.se). Utvecklare: [usenumera.se/api](https://usenumera.se/api). Hela verktygslistan på svenska: [docs/tools.md](docs/tools.md).

## För den som underhåller repot

- `docs/tools.json` är verktygslistan, synkad med huvudrepots `README.md` och `Web/packages/core/src/NumeraMCP*.ts`. Ändra där och kör `python3 scripts/check.py --write` för att bygga `docs/tools.md`.
- `python3 scripts/check.py` kontrollerar JSON-filerna, versionerna, `server.json` mot MCP Registry-schemat, skills, att alla verktyg som nämns finns och att inga långa tankstreck smugit sig in. Körs också i GitHub Actions.
- `server.json` är metadata för det officiella MCP Registry, `glama.json` för Glama.
