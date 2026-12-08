# Numeras MCP-verktyg

Byggd ur `docs/tools.json` med `python3 scripts/check.py --write`. Synkad med huvudrepot 2026-12-05.
Ändra inte den här filen för hand.

117 verktyg. **Läser** ändrar ingenting. **Ändrar** skapar eller ändrar utkast och register,
och de få som bokför eller låser gör det bara när användaren uttryckligen ber om det.

## Företaget och översikt (Company and overview)

| Verktyg | Typ | Gör |
|---|---|---|
| `get_company` | Läser | Företagsuppgifter, metod, testläge/låst läge och en översikt (resultat, moms med deklarationsdatum, bank, skatt, antal utkast) |
| `list_companies` | Läser | Byråöversikten: alla företag i kontot med det som väntar i vart och ett |
| `lookup_company` | Läser | Slår upp ett organisationsnummer i Bolagsverkets register (när företaget sätts upp i chatten) |
| `setup_company` | Ändrar | Lägger upp företaget i Numera efter en förhandsvisning och användarens ja |
| `save_company_instructions` | Ändrar | Sparar företagets egna instruktioner för bokföringen (högst 2 000 tecken) |
| `list_notifications` | Läser | Samma som klockan i Numera: inkomna e-fakturor som väntar på att bokföras och raderna i Att göra, med var i Numera de görs |
| `audit` | Läser | Samma kontroll som sidan Kontroll: en prioriterad lista över fel och luckor. Ändrar inget |
| `dismiss_duplicate` | Ändrar | Inte en dubblett: markerar en möjlig dubblett från audit som riktig (samma som knappen under Kontroll). Ändrar ingen verifikation, loggas |
| `month_close_status` | Läser | Visa checklista och resultat för "Stäng månaden på 2 min" (bank, kvitton, utkast, periodiseringar, löner, frågor) |
| `numera_receipts` | Ändrar | Kvittona för det användaren har betalat till Numera (abonnemang, e-faktura och Numera AI utöver det som ingår). Med `receipt_id` läggs kvittot som utkast med PDF:en som underlag (5420, 2640, 1930). Bokför inget |

## Verifikationer, utkast och underlag (Vouchers, drafts and documents)

| Verktyg | Typ | Gör |
|---|---|---|
| `list_drafts` | Läser | Utkasten som väntar, med början av den utlästa texten |
| `get_voucher` | Läser | En verifikation eller ett utkast med hela underlaget som bild (PDF-sidor som bilder) och utläst text |
| `attach_document` | Ändrar | Lägger in en bild eller PDF som användaren gett Claude/ChatGPT: nytt utkast som läses av som ett kvitto, eller underlag på ett befintligt utkast eller en verifikation (högst 5 MB, samma underlag två gånger stoppas). Bokför aldrig |
| `list_vouchers` | Läser | Sök i grundboken på datum, text, motpart och konto |
| `search_accounts` | Läser | Sök i kontoplanen med förklaringar och exempel |
| `account_balances` | Läser | Saldon per konto för en period |
| `propose_booking` | Ändrar | Skapar eller uppdaterar ett **utkast**, bokför aldrig. Köp på 1220/1210 får en avskrivningsplan (standard 5 år, `depreciation_years`, 0 = ingen) så att inventarien hamnar i anläggningsregistret. Köp under ett halvt prisbasbelopp (prisbasbeloppet per år i `AssetRules`) får ingen plan av sig själv och en varning om att 5410 oftast är enklare |
| `propose_opening_balance` | Ändrar | Ingående balans som utkast på räkenskapsårets första dag (saldona när företaget börjar bokföra i Numera, skillnaden till eget kapital) |
| `book_vouchers` | Ändrar | Bokför utkast, bara när användaren uttryckligen ber om det. Visar allt som bokfördes |
| `correct_voucher` | Ändrar | Rättar en bokförd verifikation med en rättelseverifikation (utkast för den rätta) |
| `list_voucher_gaps` | Läser | Luckor i verifikationsnumreringen och om de är förklarade |
| `list_voucher_comments` | Läser | Lista kommentarer och obesvarade frågor på en verifikation eller i hela bokföringen |
| `add_voucher_comment` | Ändrar | Lägg till en kommentar eller fråga på en verifikation eller ett utkast (utanför sigillet) |
| `resolve_voucher_comment` | Ändrar | Markera en fråga på en verifikation som besvarad (eller öppna den igen) |
| `save_counterparty_rule` | Ändrar | Lägger till, ändrar eller tar bort en motpartsregel. Slår aldrig på automatisk bokföring |
| `list_invoice_inbox` | Läser | Fakturainkorgens adress och mejlen som väntar (öppnas på enheten, bara för ägaren) |
| `import_invoice_inbox` | Ändrar | Gör ett avläst och konterat **utkast** av ett mejl i fakturainkorgen med bilagorna som underlag (samma som när mejlen tas in av sig själva, 2026-12-03) |
| `find_receipts_in_mail` | Läser | Kvittokollen (Mac-appen, och via servern när e-posten är delad med kopplingen): letar kvitton i de kopplade e-postadresserna för en period, bara läsning. Lämnar också mejlen reglerna inte kände igen (`other_mails`) och söker i mejlens innehåll med `text` (Kvittokollen: Mac-appen, eller servern när e-posten är delad med kopplingen) |
| `read_mail` | Läser | Läser ett mejl som Kvittokollen hittat (Mac-appen, och via servern när e-posten är delad med kopplingen) (Kvittokollen: Mac-appen, eller servern när e-posten är delad med kopplingen) |
| `import_receipts_from_mail` | Ändrar | Importerar valda mejl som utkast eller underlag på bankrader och utkast, aldrig på bokförda verifikationer (Kvittokollen: Mac-appen, eller servern när e-posten är delad med kopplingen) |

## Kundfakturor, offerter, kunder och artiklar (Invoices, quotes, customers and articles)

| Verktyg | Typ | Gör |
|---|---|---|
| `list_invoices` | Läser | Kundfakturor, kreditfakturor, offerter, proformafakturor och orderbekräftelser, eller leverantörsfakturor, med status och obetalt |
| `create_invoice_draft` | Ändrar | Skapar ett **utkast** till faktura, offert, proformafaktura eller orderbekräftelse, som du gör klart och skickar själv |
| `issue_invoice` | Ändrar | Gör ett fakturautkast klart: numret sätts och fakturan bokförs. Användaren skickar den i Numera |
| `invoice_send_options` | Läser | Hur en faktura kan skickas (e-faktura och e-post, e-faktura, e-post från Numera, PDF) och vad Numera föreslår. Skickar inget |
| `create_credit_note` | Ändrar | Krediterar en faktura, helt eller delvis |
| `register_payment` | Ändrar | Registrerar en betalning på en kund- eller leverantörsfaktura, även delbetalning |
| `batch_remind_overdue` | Ändrar | Förhandsvisar (`dry_run = true`) eller skapar påminnelser för alla förfallna kundfakturor med valbar avtalad påminnelseavgift. Användaren skickar mejlen i Numera |
| `payment_details` | Läser | Betalningsuppgifterna på fakturorna (bankgiro, plusgiro, bankkonto, IBAN, Swish), vilka QR-koder fakturorna får och det som ser fel ut. Läser bara: uppgifterna ändrar användaren själv |
| `quote_responses` | Ändrar | Kundernas svar på offertlänkarna (godkänd eller avböjd, namn och meddelande) och uppdaterar offertens status |
| `quote_to_invoice` | Ändrar | Gör ett **utkast** till faktura av en klar offert, proformafaktura eller orderbekräftelse |
| `list_recurring_invoices` | Läser | Mallarna för återkommande fakturor: kund, rader, intervall, nästa datum och slutdatum |
| `save_recurring_invoice` | Ändrar | Lägger till eller ändrar en mall för återkommande faktura. Skapar utkast, skickar och bokför inget |
| `run_recurring_invoices` | Ändrar | Skapar utkast för månadens förfallna återkommande fakturor, och gör dem klara och bokför dem direkt med `issue = true`. Användaren skickar mejlen i Numera |
| `list_customers` | Läser | Kundregistret (personnummer visas bara med de fyra sista siffrorna) och obetalt per kund |
| `create_customer` | Ändrar | Lägger till en kund, stoppas om samma namn eller organisationsnummer redan finns |
| `update_customer` | Ändrar | Ändrar en befintlig kund (bara fälten som skickas), eller arkiverar den |
| `list_articles` | Läser | Artikelregistret (varor och tjänster) med pris, enhet, moms, intäktskonto och ROT/RUT-typ |
| `save_article` | Ändrar | Lägger till eller ändrar en artikel. Vid ändring ändras bara fälten som skickas. Fakturor påverkas inte |

## Leverantörer, inköp och lager (Suppliers, purchasing and stock)

| Verktyg | Typ | Gör |
|---|---|---|
| `list_suppliers` | Läser | Leverantörsregistret med adress, betalningsvillkor och bankuppgifter |
| `save_supplier` | Ändrar | Lägger till eller ändrar en leverantör, stoppas om samma namn eller organisationsnummer redan finns. Bankuppgifter blir förslag som användaren godkänner |
| `supplier_overview` | Läser | Per leverantör: köpt i år, obetalt, förfallet, senaste köp, inköpsorder på väg, eller en leverantörs kvitton och fakturor |
| `supplier_credit_note` | Ändrar | Utkast till en kreditnota från en leverantör på en bokförd leverantörsfaktura (backar kostnad och moms, minskar skulden när den bokförs). På en betald faktura blir den ett tillgodo hos leverantören |
| `settle_supplier_credit` | Ändrar | Tillgodo hos en leverantör (kreditnota på en betald faktura): pengarna tillbaka till banken, eller avdrag på en annan obetald faktura från samma leverantör |
| `attest_status` | Läser | Attest av leverantörsfakturor: regeln och vilka fakturor som väntar på attest. Läser bara, attestera gör en person själv |
| `list_purchase_orders` | Läser | Inköpsordrarna med status, beställt och mottaget antal och kopplad leverantörsfaktura |
| `save_purchase_order` | Ändrar | Skapar eller ändrar ett **utkast** till inköpsorder. Bokförs och skickas inte |
| `receive_purchase_order` | Ändrar | Tar emot en leverans (allt som är kvar eller valda rader), lagerförda varor går in i lagret |
| `list_stock` | Läser | Lagret: saldo, inköpspris, värde, beställningspunkt och vad som behöver beställas, eller en varas historik |
| `save_stock_item` | Ändrar | Slår på lagerföring för en vara (startsaldo, inköpspris, beställningspunkt, leverantör). Bokför inget |
| `stock_change` | Ändrar | Inleverans, inventering (räknat saldo) eller justering med orsak |

## Bank och dagskassa (Bank and daily takings)

| Verktyg | Typ | Gör |
|---|---|---|
| `list_bank_transactions` | Läser | Bankens rader och skattekontot (1630) med status, kopplade verifikationer och saldo mot bokföringen |
| `import_bank_transactions` | Ändrar | Läser in ett kontoutdrag (CSV-text) och kopplar säkra träffar |
| `match_bank_transaction` | Ändrar | Kopplar en bankrad till en verifikation eller faktura |
| `fetch_bank_transactions` | Ändrar | Hämtar nytt från bankerna som är kopplade under Bank (bankkopplingen), utan fil. Inget bokförs (där bankens godkännande finns: apparna och webbappen) |
| `list_day_cash` | Läser | Dagskassorna med läge, vad som ligger på väg till banken (1580 till 1582), dagar som saknas, bankrader som ser ut som utbetalningar och Swish på banken |
| `add_day_cash` | Ändrar | Lägger in en dags försäljning (per momssats och betalsätt) som **utkast** |
| `swish_to_day_cash` | Ändrar | Gör en dagskassa per dag (utkast) av bankens Swish-inbetalningar och kopplar raderna |
| `propose_payout` | Ändrar | Skapar ett **utkast** för en utbetalning från kortinlösaren, Swish eller en betaltjänst, med avgiften på 6570 |
| `fetch_day_cash` | Ändrar | Hämtar dagarna som saknas från Zettle, SumUp, Stripe, Shopify eller Klarna som utkast (där Numera har nyckeln: apparna och webbappen) |
| `import_ecommerce_payout` | Ändrar | Importera CSV-utbetalningsrapporter från Shopify, WooCommerce eller Klarna som dagskassa-utkast |

## Moms och skatt (VAT and tax)

| Verktyg | Typ | Gör |
|---|---|---|
| `vat_report` | Läser | Momsdeklarationen ruta för ruta, sista dag, om momsen är avräknad och kontrollerna före filen |
| `settle_vat` | Ändrar | Avräknar momsen för en avslutad period |
| `oss_report` | Läser | OSS-deklarationen för ett kvartal i euro: per land, momssats och varor eller tjänster, rättelser och moms att betala |
| `control_statements` | Läser | Kontrolluppgifter för ett inkomstår: utbetald utdelning, om KU31 ska lämnas och sista dag. Skapar ingen fil |
| `ab_tax_overview` | Läser | Skatteöversikt för aktiebolagsägare: löneuttag mot brytpunkt för statlig skatt, 2026 års 3:12/K10-utrymme och kvarvarande periodiseringsfond |

## Lön, personal, tid och körjournal (Payroll, staff, time and mileage)

| Verktyg | Typ | Gör |
|---|---|---|
| `list_employees` | Läser | De anställda med lön, skattetabell och lönekonto (personnummer visas bara med de fyra sista siffrorna) |
| `save_employee` | Ändrar | Lägger till eller ändrar en anställd |
| `run_payroll` | Ändrar | Kör månadens löner: lönebeskeden blir utkast |
| `post_payslips` | Ändrar | Bokför godkända lönebesked |
| `payroll_summary` | Läser | Lönerna för en månad och arbetsgivardeklarationens summor (utan personnummer) |
| `book_agi_payment` | Ändrar | Bokför att arbetsgivardeklarationens skatt och avgifter har dragits från skattekontot |
| `book_vacation_accrual` | Ändrar | Bokför semesterskulden |
| `list_tax_tables` | Läser | Skattetabellerna i Numera, vilka anställda som använder vilken och vilka som saknas för året |
| `list_absences` | Läser | Frånvaro och timmar per anställd, status (godkänd, rapporterad, nekad), semestersaldo och förslaget till nästa lön |
| `add_absence` | Ändrar | Lägger in sjukdom, vab, föräldraledighet, semester, tjänstledighet eller ledigt med lön. Räknas in i nästa lön, bokför inget |
| `add_hours` | Ändrar | Rapporterar arbetade timmar, övertid eller OB en dag. Betalas med lönen månaden efter, bokför inget |
| `unsocial_rules` | Läser | Företagets OB-tider: dagar, klockslag och OB-tillägg per timme |
| `save_unsocial_rule` | Ändrar | Lägger till eller ändrar en OB-tid. Påverkar löner som räknas härefter |
| `personnel_reminders` | Läser | Det som behöver göras för personalen: provanställning, visstid, anställningsbevis, Försäkringskassan, semesterår och rapporter att godkänna |
| `list_staff_reports` | Läser | Det personalen har skickat från Min anställning och som väntar: tid att attestera, frånvaro att godkänna, utlägg som kvittoutkast, utlägg att betala tillbaka och resor. Ändrar inget |
| `list_time` | Läser | Tidrapporterna för en period (standard innevarande vecka) med summor per anställd (rapporterat, godkänt, väntar, övertid, dagar utan tid) och per projekt |
| `add_time` | Ändrar | Lägger in tid för en anställd (timmar eller start, slut och rast, med projekt). Väntar på attest |
| `attest_time` | Ändrar | Godkänner eller nekar tid som väntar på attest, bara när användaren ber om det. Tid i en lön ändras aldrig |
| `list_mileage` | Läser | Körjournalen för en period: resor, summor per förare, bilar med senaste mätarställning och sparade rutter |
| `add_mileage_trip` | Ändrar | Lägger till en resa (eller en sparad rutt), med hemresan om du vill. Bokför inget |

## Projekt (Projects)

| Verktyg | Typ | Gör |
|---|---|---|
| `list_projects` | Läser | Projekten med intäkter, kostnader, resultat, obetalt, inlagt men inte bokfört, budget och prognos (räknat ur bokföringen) |
| `project_summary` | Läser | Ett projekt i detalj: kostnader per slag, täckningsbidrag, betalt och obetalt, prognos och händelserna |
| `save_project` | Ändrar | Lägger upp eller ändrar ett projekt (namn, kund, ansvarig, datum, status, budget). Bokför inget |
| `set_project` | Ändrar | Sätter projekt på en verifikation eller fördelar den i procent. Utkast: raderna ändras. Bokförd: sparas bredvid bokföringen och loggas |
| `bill_project` | Ändrar | Listar ofakturerade godkända timmar och projektutlägg (`dry_run = true`) eller skapar ett kundfakturautkast och märker tidposterna med fakturan |

## Rapporter, budget och nyckeltal (Reports, budget and KPIs)

| Verktyg | Typ | Gör |
|---|---|---|
| `report` | Läser | Resultaträkning för en period eller balansräkning per ett datum |
| `financial_kpis` | Läser | Nyckeltal (soliditet, kassalikviditet, rörelsemarginal, vinstmarginal, rörelsekapital) samt resultat och tillgångar jämfört med föregående år |
| `cashflow_forecast` | Läser | 6 eller 12 månaders kassaflödesprognos utifrån kassa/bank, kundfordringar, leverantörsskulder, återkommande fakturor, moms samt rullande snitt för löner och driftkostnader |
| `budget_report` | Läser | Företagsbudgeten per konto jämfört med bokfört utfall för valt räkenskapsår |
| `save_budget` | Ändrar | Sparar företagsbudgeten per konto (helår eller tolv månader), valfritt med föregående års utfall som start |
| `list_cost_centers` | Läser | Kostnadsställena, om de används, och kontoreglerna med standardkostnadsställe |
| `save_cost_center` | Ändrar | Lägger till, byter namn på eller avslutar ett kostnadsställe (koden går inte att byta om den används) |

## Periodiseringar, anläggningar och bokslut (Accruals, fixed assets and year-end)

| Verktyg | Typ | Gör |
|---|---|---|
| `list_accruals` | Läser | Lista löpande periodiseringsplaner och förfallna månader t.o.m. ett datum |
| `create_accrual` | Ändrar | Skapa en periodiseringsplan (förutbetald/upplupen kostnad eller intäkt över 2 till 60 månader) med valfri inledande omföring |
| `post_accrual_month` | Ändrar | Skapa utkast eller bokför en förfallen periodiseringsmånad (eller alla förfallna t.o.m. ett datum) |
| `list_assets` | Läser | Anläggningsregistret med restvärden och avskrivning som inte är bokförd, och inköp på 1220/1210 som saknar avskrivningsplan |
| `set_depreciation_plan` | Ändrar | Sätter, ändrar eller tar bort avskrivningsplanen på ett inköp på 1220/1210 (utkast eller bokförd). Bokför inget, ändringen loggas |
| `book_depreciation` | Ändrar | Bokför avskrivningarna enligt anläggningsregistret |
| `year_end_readiness` | Läser | Checklistan inför bokslutet, resultat före skatt och föreslagen bolagsskatt |
| `close_year` | Ändrar | Bokslutet: låser året, bara när användaren uttryckligen ber om det |

## Import och export (SIE) (Import and export (SIE))

| Verktyg | Typ | Gör |
|---|---|---|
| `export_sie` | Läser | Räkenskapsårets SIE 4-fil som text. Ändrar inget |
| `import_sie` | Ändrar | Förhandsvisar en SIE-fil, och importerar den med `confirm = true` när användaren uttryckligen ber om det |

## Promptar

| Prompt | Titel |
|---|---|
| `bokfor_utkast` | Bokför mina utkast |
| `oversikt` | Hur går det för företaget? |
