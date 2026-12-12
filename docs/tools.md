# Numeras MCP-verktyg

Byggd ur `docs/tools.json` med `python3 scripts/check.py --write`. Synkad med huvudrepot 2026-12-12.
Ändra inte den här filen för hand.

119 verktyg. **Läser** ändrar ingenting. **Ändrar** skapar eller ändrar utkast och register,
och de få som bokför eller låser gör det bara när användaren uttryckligen ber om det.

## For reviewers (Muse and other MCP clients)

- **Endpoint:** `https://app.usenumera.se/mcp`, Streamable HTTP (POST only, no SSE).
- **Auth:** OAuth 2.1 authorization code with PKCE (S256), public client, dynamic client registration at
  `https://app.usenumera.se/oauth/register`. Metadata: `/.well-known/oauth-authorization-server` and
  `/.well-known/oauth-protected-resource`. The owner of the books approves the connection in Numera and can
  tick *Bara läsa* (read only): the connection then lists and accepts only the Read tools.
- **Inputs and outputs:** full JSON schemas for every tool in
  [server-card.json](https://app.usenumera.se/.well-known/mcp/server-card.json) and from `tools/list`.
  Results carry `structuredContent` and a Swedish text summary.
- **Side effects:** Read tools change nothing. Write tools create or change drafts and registers; nothing is
  posted. Sensitive write tools post vouchers, issue invoices, post payroll, settle VAT or lock the year, and run
  only when the user explicitly asks. Posted vouchers are sealed and can only be corrected with a reversing
  voucher (Swedish Bookkeeping Act). Every change is recorded in Numera's change log.
- **Errors and status:** tool errors return `isError: true` with a Swedish explanation (for example debit and
  credit not balancing). An unknown or removed connection gets HTTP 401 or 404, a tool outside the connection's
  scope gets JSON-RPC error -32602.
- **Rate limits:** 120 requests per minute per connection, HTTP 429 above.
- **Availability:** the three Kvittokollen tools appear only when the user has shared their e-mail with the
  connection.

Muse classes: 54 Read, 45 Write, 20 Sensitive write.

## Företaget och översikt (Company and overview)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `get_company` | Läser | Read | Företagsuppgifter, metod, testläge/låst läge och en översikt (resultat, moms med deklarationsdatum, bank, skatt, antal utkast) |
| `list_companies` | Läser | Read | Byråöversikten: alla företag i kontot med det som väntar i vart och ett |
| `lookup_company` | Läser | Read | Slår upp ett organisationsnummer i Bolagsverkets register (när företaget sätts upp i chatten) |
| `setup_company` | Ändrar | Write | Lägger upp företaget i Numera efter en förhandsvisning och användarens ja |
| `save_company_instructions` | Ändrar | Write | Sparar företagets egna instruktioner för bokföringen (högst 2 000 tecken) |
| `list_notifications` | Läser | Read | Samma som klockan i Numera: inkomna e-fakturor som väntar på att bokföras och raderna i Att göra, med var i Numera de görs |
| `audit` | Läser | Read | Samma kontroll som sidan Kontroll: en prioriterad lista över fel och luckor. Ändrar inget |
| `dismiss_duplicate` | Ändrar | Write | Inte en dubblett: markerar en möjlig dubblett från audit som riktig (samma som knappen under Kontroll). Ändrar ingen verifikation, loggas |
| `month_close_status` | Läser | Read | Visa checklista och resultat för "Stäng månaden på 2 min" (bank, kvitton, utkast, periodiseringar, löner, frågor) |
| `numera_receipts` | Ändrar | Write | Kvittona för det användaren har betalat till Numera (abonnemang, e-faktura och Numera AI utöver det som ingår). Med `receipt_id` läggs kvittot som utkast med PDF:en som underlag (5420, 2640, 1930). Bokför inget |

## Verifikationer, utkast och underlag (Vouchers, drafts and documents)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `list_drafts` | Läser | Read | Utkasten som väntar, med början av den utlästa texten |
| `get_voucher` | Läser | Read | En verifikation eller ett utkast med hela underlaget som bild (PDF-sidor som bilder) och utläst text |
| `attach_document` | Ändrar | Write | Lägger in en bild eller PDF som användaren gett Claude/ChatGPT: nytt utkast som läses av som ett kvitto, eller underlag på ett befintligt utkast eller en verifikation (högst 5 MB, samma underlag två gånger stoppas). Bokför aldrig |
| `list_vouchers` | Läser | Read | Sök i grundboken på datum, text, motpart och konto |
| `search_accounts` | Läser | Read | Sök i kontoplanen med förklaringar och exempel |
| `account_balances` | Läser | Read | Saldon per konto för en period |
| `propose_booking` | Ändrar | Write | Skapar eller uppdaterar ett **utkast**, bokför aldrig. Köp på 1220/1210 får en avskrivningsplan (standard 5 år, `depreciation_years`, 0 = ingen) så att inventarien hamnar i anläggningsregistret. Köp under ett halvt prisbasbelopp (prisbasbeloppet per år i `AssetRules`) får ingen plan av sig själv och en varning om att 5410 oftast är enklare |
| `propose_opening_balance` | Ändrar | Write | Ingående balans som utkast på räkenskapsårets första dag (saldona när företaget börjar bokföra i Numera, skillnaden till eget kapital) |
| `book_vouchers` | Ändrar | Sensitive write | Bokför utkast, bara när användaren uttryckligen ber om det. Visar allt som bokfördes |
| `correct_voucher` | Ändrar | Sensitive write | Rättar en bokförd verifikation med en rättelseverifikation (utkast för den rätta) |
| `list_voucher_gaps` | Läser | Read | Luckor i verifikationsnumreringen och om de är förklarade |
| `list_voucher_comments` | Läser | Read | Lista kommentarer och obesvarade frågor på en verifikation eller i hela bokföringen |
| `add_voucher_comment` | Ändrar | Write | Lägg till en kommentar eller fråga på en verifikation eller ett utkast (utanför sigillet) |
| `resolve_voucher_comment` | Ändrar | Write | Markera en fråga på en verifikation som besvarad (eller öppna den igen) |
| `save_counterparty_rule` | Ändrar | Write | Lägger till, ändrar eller tar bort en motpartsregel. Slår aldrig på automatisk bokföring |
| `list_invoice_inbox` | Läser | Read | Fakturainkorgens adress och mejlen som väntar (öppnas på enheten, bara för ägaren) |
| `import_invoice_inbox` | Ändrar | Write | Gör ett avläst och konterat **utkast** av ett mejl i fakturainkorgen med bilagorna som underlag (samma som när mejlen tas in av sig själva, 2026-12-03) |
| `find_receipts_in_mail` | Läser | Read | Kvittokollen (Mac-appen, och via servern när e-posten är delad med kopplingen): letar kvitton i de kopplade e-postadresserna för en period, bara läsning. Lämnar också mejlen reglerna inte kände igen (`other_mails`) och söker i mejlens innehåll med `text` (Kvittokollen: Mac-appen, eller servern när e-posten är delad med kopplingen) |
| `read_mail` | Läser | Read | Läser ett mejl som Kvittokollen hittat (Mac-appen, och via servern när e-posten är delad med kopplingen) (Kvittokollen: Mac-appen, eller servern när e-posten är delad med kopplingen) |
| `import_receipts_from_mail` | Ändrar | Write | Importerar valda mejl som utkast eller underlag på bankrader och utkast, aldrig på bokförda verifikationer (Kvittokollen: Mac-appen, eller servern när e-posten är delad med kopplingen) |

## Kundfakturor, offerter, kunder och artiklar (Invoices, quotes, customers and articles)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `list_invoices` | Läser | Read | Kundfakturor, kreditfakturor, offerter, proformafakturor och orderbekräftelser, eller leverantörsfakturor, med status och obetalt |
| `create_invoice_draft` | Ändrar | Write | Skapar ett **utkast** till faktura, offert, proformafaktura eller orderbekräftelse, som du gör klart och skickar själv |
| `issue_invoice` | Ändrar | Sensitive write | Gör ett fakturautkast klart: numret sätts och fakturan bokförs. Användaren skickar den i Numera |
| `invoice_send_options` | Läser | Read | Hur en faktura kan skickas (e-faktura och e-post, e-faktura, e-post från Numera, PDF) och vad Numera föreslår. Skickar inget |
| `create_credit_note` | Ändrar | Sensitive write | Krediterar en faktura, helt eller delvis |
| `register_payment` | Ändrar | Sensitive write | Registrerar en betalning på en kund- eller leverantörsfaktura, även delbetalning |
| `batch_remind_overdue` | Ändrar | Sensitive write | Förhandsvisar (`dry_run = true`) eller skapar påminnelser för alla förfallna kundfakturor med valbar avtalad påminnelseavgift. Användaren skickar mejlen i Numera |
| `payment_details` | Läser | Read | Betalningsuppgifterna på fakturorna (bankgiro, plusgiro, bankkonto, IBAN, Swish), vilka QR-koder fakturorna får och det som ser fel ut. Läser bara: uppgifterna ändrar användaren själv |
| `quote_responses` | Ändrar | Write | Kundernas svar på offertlänkarna (godkänd eller avböjd, namn och meddelande) och uppdaterar offertens status |
| `quote_to_invoice` | Ändrar | Write | Gör ett **utkast** till faktura av en klar offert, proformafaktura eller orderbekräftelse |
| `list_recurring_invoices` | Läser | Read | Mallarna för återkommande fakturor: kund, rader, intervall, nästa datum och slutdatum |
| `save_recurring_invoice` | Ändrar | Write | Lägger till eller ändrar en mall för återkommande faktura. Skapar utkast, skickar och bokför inget |
| `run_recurring_invoices` | Ändrar | Sensitive write | Skapar utkast för månadens förfallna återkommande fakturor, och gör dem klara och bokför dem direkt med `issue = true`. Användaren skickar mejlen i Numera |
| `list_customers` | Läser | Read | Kundregistret (personnummer visas bara med de fyra sista siffrorna) och obetalt per kund |
| `create_customer` | Ändrar | Write | Lägger till en kund, stoppas om samma namn eller organisationsnummer redan finns |
| `update_customer` | Ändrar | Write | Ändrar en befintlig kund (bara fälten som skickas), eller arkiverar den |
| `list_articles` | Läser | Read | Artikelregistret (varor och tjänster) med pris, enhet, moms, intäktskonto och ROT/RUT-typ |
| `save_article` | Ändrar | Write | Lägger till eller ändrar en artikel. Vid ändring ändras bara fälten som skickas. Fakturor påverkas inte |
| `list_invoice_templates` | Läser | Read | Listar fakturamallarna: de färdiga (id `ready.…`) och företagets egna, med rader, meddelande och villkor |
| `save_invoice_template` | Ändrar | Write | Sparar, ändrar (`template_id`) eller tar bort (`remove`) en egen fakturamall. De färdiga går inte att ändra |

## Leverantörer, inköp och lager (Suppliers, purchasing and stock)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `list_suppliers` | Läser | Read | Leverantörsregistret med adress, betalningsvillkor och bankuppgifter |
| `save_supplier` | Ändrar | Write | Lägger till eller ändrar en leverantör, stoppas om samma namn eller organisationsnummer redan finns. Bankuppgifter blir förslag som användaren godkänner |
| `supplier_overview` | Läser | Read | Per leverantör: köpt i år, obetalt, förfallet, senaste köp, inköpsorder på väg, eller en leverantörs kvitton och fakturor |
| `supplier_credit_note` | Ändrar | Write | Utkast till en kreditnota från en leverantör på en bokförd leverantörsfaktura (backar kostnad och moms, minskar skulden när den bokförs). På en betald faktura blir den ett tillgodo hos leverantören |
| `settle_supplier_credit` | Ändrar | Sensitive write | Tillgodo hos en leverantör (kreditnota på en betald faktura): pengarna tillbaka till banken, eller avdrag på en annan obetald faktura från samma leverantör |
| `attest_status` | Läser | Read | Attest av leverantörsfakturor: regeln och vilka fakturor som väntar på attest. Läser bara, attestera gör en person själv |
| `list_purchase_orders` | Läser | Read | Inköpsordrarna med status, beställt och mottaget antal och kopplad leverantörsfaktura |
| `save_purchase_order` | Ändrar | Write | Skapar eller ändrar ett **utkast** till inköpsorder. Bokförs och skickas inte |
| `receive_purchase_order` | Ändrar | Write | Tar emot en leverans (allt som är kvar eller valda rader), lagerförda varor går in i lagret |
| `list_stock` | Läser | Read | Lagret: saldo, inköpspris, värde, beställningspunkt och vad som behöver beställas, eller en varas historik |
| `save_stock_item` | Ändrar | Write | Slår på lagerföring för en vara (startsaldo, inköpspris, beställningspunkt, leverantör). Bokför inget |
| `stock_change` | Ändrar | Write | Inleverans, inventering (räknat saldo) eller justering med orsak |

## Bank och dagskassa (Bank and daily takings)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `list_bank_transactions` | Läser | Read | Bankens rader och skattekontot (1630) med status, kopplade verifikationer och saldo mot bokföringen |
| `import_bank_transactions` | Ändrar | Sensitive write | Läser in ett kontoutdrag (CSV-text) och kopplar säkra träffar |
| `match_bank_transaction` | Ändrar | Sensitive write | Kopplar en bankrad till en verifikation eller faktura |
| `fetch_bank_transactions` | Ändrar | Write | Hämtar nytt från bankerna som är kopplade under Bank (bankkopplingen), utan fil. Inget bokförs (där bankens godkännande finns: apparna och webbappen) |
| `list_day_cash` | Läser | Read | Dagskassorna med läge, vad som ligger på väg till banken (1580 till 1582), dagar som saknas, bankrader som ser ut som utbetalningar och Swish på banken |
| `add_day_cash` | Ändrar | Write | Lägger in en dags försäljning (per momssats och betalsätt) som **utkast** |
| `swish_to_day_cash` | Ändrar | Write | Gör en dagskassa per dag (utkast) av bankens Swish-inbetalningar och kopplar raderna |
| `propose_payout` | Ändrar | Write | Skapar ett **utkast** för en utbetalning från kortinlösaren, Swish eller en betaltjänst, med avgiften på 6570 |
| `fetch_day_cash` | Ändrar | Write | Hämtar dagarna som saknas från Zettle eller Stripe som utkast (där Numera har nyckeln: apparna och webbappen) |
| `import_ecommerce_payout` | Ändrar | Write | Importera CSV-utbetalningsrapporter från Shopify, WooCommerce eller Klarna som dagskassa-utkast |

## Moms och skatt (VAT and tax)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `vat_report` | Läser | Read | Momsdeklarationen ruta för ruta, sista dag, om momsen är avräknad och kontrollerna före filen |
| `settle_vat` | Ändrar | Sensitive write | Avräknar momsen för en avslutad period |
| `oss_report` | Läser | Read | OSS-deklarationen för ett kvartal i euro: per land, momssats och varor eller tjänster, rättelser och moms att betala |
| `control_statements` | Läser | Read | Kontrolluppgifter för ett inkomstår: utbetald utdelning, om KU31 ska lämnas och sista dag. Skapar ingen fil |
| `ab_tax_overview` | Läser | Read | Skatteöversikt för aktiebolagsägare: löneuttag mot brytpunkt för statlig skatt, 2026 års 3:12/K10-utrymme och kvarvarande periodiseringsfond |

## Lön, personal, tid och körjournal (Payroll, staff, time and mileage)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `list_employees` | Läser | Read | De anställda med lön, skattetabell och lönekonto (personnummer visas bara med de fyra sista siffrorna) |
| `save_employee` | Ändrar | Write | Lägger till eller ändrar en anställd |
| `run_payroll` | Ändrar | Write | Kör månadens löner: lönebeskeden blir utkast |
| `post_payslips` | Ändrar | Sensitive write | Bokför godkända lönebesked |
| `payroll_summary` | Läser | Read | Lönerna för en månad och arbetsgivardeklarationens summor (utan personnummer) |
| `book_agi_payment` | Ändrar | Sensitive write | Bokför att arbetsgivardeklarationens skatt och avgifter har dragits från skattekontot |
| `book_vacation_accrual` | Ändrar | Sensitive write | Bokför semesterskulden |
| `list_tax_tables` | Läser | Read | Skattetabellerna i Numera, vilka anställda som använder vilken och vilka som saknas för året |
| `list_absences` | Läser | Read | Frånvaro och timmar per anställd, status (godkänd, rapporterad, nekad), semestersaldo och förslaget till nästa lön |
| `add_absence` | Ändrar | Write | Lägger in sjukdom, vab, föräldraledighet, semester, tjänstledighet eller ledigt med lön. Räknas in i nästa lön, bokför inget |
| `add_hours` | Ändrar | Write | Rapporterar arbetade timmar, övertid eller OB en dag. Betalas med lönen månaden efter, bokför inget |
| `unsocial_rules` | Läser | Read | Företagets OB-tider: dagar, klockslag och OB-tillägg per timme |
| `save_unsocial_rule` | Ändrar | Write | Lägger till eller ändrar en OB-tid. Påverkar löner som räknas härefter |
| `personnel_reminders` | Läser | Read | Det som behöver göras för personalen: provanställning, visstid, anställningsbevis, Försäkringskassan, semesterår och rapporter att godkänna |
| `list_staff_reports` | Läser | Read | Det personalen har skickat från Min anställning och som väntar: tid att attestera, frånvaro att godkänna, utlägg som kvittoutkast, utlägg att betala tillbaka och resor. Ändrar inget |
| `list_time` | Läser | Read | Tidrapporterna för en period (standard innevarande vecka) med summor per anställd (rapporterat, godkänt, väntar, övertid, dagar utan tid) och per projekt |
| `add_time` | Ändrar | Write | Lägger in tid för en anställd (timmar eller start, slut och rast, med projekt). Väntar på attest |
| `attest_time` | Ändrar | Sensitive write | Godkänner eller nekar tid som väntar på attest, bara när användaren ber om det. Tid i en lön ändras aldrig |
| `list_mileage` | Läser | Read | Körjournalen för en period: resor, summor per förare, bilar med senaste mätarställning och sparade rutter |
| `add_mileage_trip` | Ändrar | Write | Lägger till en resa (eller en sparad rutt), med hemresan om du vill. Bokför inget |

## Projekt (Projects)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `list_projects` | Läser | Read | Projekten med intäkter, kostnader, resultat, obetalt, inlagt men inte bokfört, budget och prognos (räknat ur bokföringen) |
| `project_summary` | Läser | Read | Ett projekt i detalj: kostnader per slag, täckningsbidrag, betalt och obetalt, prognos och händelserna |
| `save_project` | Ändrar | Write | Lägger upp eller ändrar ett projekt (namn, kund, ansvarig, datum, status, budget). Bokför inget |
| `set_project` | Ändrar | Write | Sätter projekt på en verifikation eller fördelar den i procent. Utkast: raderna ändras. Bokförd: sparas bredvid bokföringen och loggas |
| `bill_project` | Ändrar | Write | Listar ofakturerade godkända timmar och projektutlägg (`dry_run = true`) eller skapar ett kundfakturautkast och märker tidposterna med fakturan |

## Rapporter, budget och nyckeltal (Reports, budget and KPIs)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `report` | Läser | Read | Resultaträkning för en period eller balansräkning per ett datum |
| `financial_kpis` | Läser | Read | Nyckeltal (soliditet, kassalikviditet, rörelsemarginal, vinstmarginal, rörelsekapital) samt resultat och tillgångar jämfört med föregående år |
| `cashflow_forecast` | Läser | Read | 6 eller 12 månaders kassaflödesprognos utifrån kassa/bank, kundfordringar, leverantörsskulder, återkommande fakturor, moms samt rullande snitt för löner och driftkostnader |
| `budget_report` | Läser | Read | Företagsbudgeten per konto jämfört med bokfört utfall för valt räkenskapsår |
| `save_budget` | Ändrar | Write | Sparar företagsbudgeten per konto (helår eller tolv månader), valfritt med föregående års utfall som start |
| `list_cost_centers` | Läser | Read | Kostnadsställena, om de används, och kontoreglerna med standardkostnadsställe |
| `save_cost_center` | Ändrar | Write | Lägger till, byter namn på eller avslutar ett kostnadsställe (koden går inte att byta om den används) |

## Periodiseringar, anläggningar och bokslut (Accruals, fixed assets and year-end)

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `list_accruals` | Läser | Read | Lista löpande periodiseringsplaner och förfallna månader t.o.m. ett datum |
| `create_accrual` | Ändrar | Sensitive write | Skapa en periodiseringsplan (förutbetald/upplupen kostnad eller intäkt över 2 till 60 månader) med valfri inledande omföring |
| `post_accrual_month` | Ändrar | Sensitive write | Skapa utkast eller bokför en förfallen periodiseringsmånad (eller alla förfallna t.o.m. ett datum) |
| `list_assets` | Läser | Read | Anläggningsregistret med restvärden och avskrivning som inte är bokförd, och inköp på 1220/1210 som saknar avskrivningsplan |
| `set_depreciation_plan` | Ändrar | Write | Sätter, ändrar eller tar bort avskrivningsplanen på ett inköp på 1220/1210 (utkast eller bokförd). Bokför inget, ändringen loggas |
| `book_depreciation` | Ändrar | Sensitive write | Bokför avskrivningarna enligt anläggningsregistret |
| `year_end_readiness` | Läser | Read | Checklistan inför bokslutet, resultat före skatt och föreslagen bolagsskatt |
| `close_year` | Ändrar | Sensitive write | Bokslutet: låser året, bara när användaren uttryckligen ber om det |

## Import och export (SIE) (Import and export (SIE))

| Verktyg | Typ | Muse | Gör |
|---|---|---|---|
| `export_sie` | Läser | Read | Räkenskapsårets SIE 4-fil som text. Ändrar inget |
| `import_sie` | Ändrar | Sensitive write | Förhandsvisar en SIE-fil, och importerar den med `confirm = true` när användaren uttryckligen ber om det |

## Promptar

| Prompt | Titel |
|---|---|
| `bokfor_utkast` | Bokför mina utkast |
| `oversikt` | Hur går det för företaget? |
