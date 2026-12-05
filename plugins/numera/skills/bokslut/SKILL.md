---
name: bokslut
description: Förbereder bokslutet i Numera med checklistan, avskrivningar, periodiseringar, kontrolluppgifter och SIE-export, och gör bokslutet först när användaren uttryckligen ber om det. Använd när användaren frågar om bokslut, årsskifte, avskrivningar, periodiseringar, K2, NE-bilaga, KU31 eller vill exportera SIE.
---

# Bokslut och årsskifte

## Arbetsgång

1. `get_company`: företagsform, räkenskapsår och om året redan är låst.
2. `year_end_readiness` (med `date` i räkenskapsåret): vad som måste åtgärdas, vad som bör kontrolleras och vad som är klart, resultat före skatt och föreslagen bolagsskatt. Gå igenom punkterna en i taget.
3. **Utkast och frågor.** `list_drafts` och `list_voucher_comments` (obesvarade frågor). Allt i året ska vara bokfört eller borttaget.
4. **Avskrivningar.** `list_assets`: inventarier och maskiner med restvärde och avskrivning som inte är bokförd, och inköp på 1220/1210 som saknar plan. Saknas en plan: `set_depreciation_plan` när användaren har sagt hur många år. Bokför med `book_depreciation` (`through` = räkenskapsårets sista dag) när användaren ber om det.
5. **Periodiseringar.** `list_accruals` med `through` = årets sista dag. Förfallna månader bokförs med `post_accrual_month` (`all_due: true`) när användaren ber om det. Nya periodiseringar: `create_accrual`.
6. **Moms och löner.** Sista momsperioden ska vara deklarerad och avräknad (skillen `moms`). Löner och arbetsgivardeklarationer klara (skillen `lon`). Semesterskulden bokförd.
7. **Aktiebolag med utdelning:** `control_statements` för inkomståret: om KU31 ska lämnas och sista dag. `ab_tax_overview` för 3:12 och periodiseringsfond.
8. **Bokslutet.** Först när allt ovan är klart och användaren uttryckligen ber om det: `close_year` med ett datum i året. Det bokför skatten (aktiebolag), för resultatet till eget kapital och **låser året**. Säg det tydligt innan du gör det.
9. **Till revisor eller byrå:** `export_sie` ger räkenskapsårets SIE 4-fil.

## Regler

- Ett låst år går inte att ändra, inte heller för dig. Rättelser görs i ett öppet år.
- Årsredovisning (K2) för aktiebolag och NE-bilaga för enskild firma görs i Numera under Rapporter, Bokslut. Du lämnar aldrig in något.
- Rekommendera gärna att en redovisningskonsult tittar på bokslutet. Ge inga skatterättsliga bedömningar utöver att peka på regeln.
