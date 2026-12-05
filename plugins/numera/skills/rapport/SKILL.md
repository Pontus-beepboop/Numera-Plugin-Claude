---
name: rapport
description: Tar fram resultaträkning, balansräkning, nyckeltal, kassaflödesprognos, budget mot utfall, projektens resultat och skatteöversikt för aktiebolagsägare i Numera och förklarar dem på enkel svenska. Använd när användaren vill se en rapport, till exempel "visa resultaträkningen för Q4", fråga hur det går, om pengarna räcker eller hur ett projekt går.
---

# Rapporter och nyckeltal

Bara läsning. Siffrorna kommer alltid från Numera.

## Vilket verktyg?

| Användaren vill | Verktyg |
|---|---|
| Resultaträkning för en period (månad, kvartal, år) | `report` med `type: "resultat"`, `from` och `to` |
| Balansräkning per ett datum | `report` med `type: "balans"` och `date` |
| Saldo på enstaka konton | `account_balances` |
| Soliditet, kassalikviditet, marginaler, jämfört med förra året | `financial_kpis` |
| Räcker pengarna? | `cashflow_forecast` (6 eller 12 månader) |
| Budget mot utfall | `budget_report`. Ny eller ändrad budget: `save_budget` när användaren ber om det |
| Projektens resultat | `list_projects`, och `project_summary` för ett projekt |
| Kostnadsställen | `list_cost_centers` |
| Lön eller utdelning, 3:12, periodiseringsfond (aktiebolag) | `ab_tax_overview` |

Kvartal: Q1 är januari till mars, Q2 april till juni, Q3 juli till september, Q4 oktober till december, om räkenskapsåret följer kalenderåret. Annars: fråga eller utgå från räkenskapsåret i `get_company`.

## Så presenterar du

1. Börja med svaret i en mening: vinst eller förlust, och den viktigaste förändringen.
2. Visa rapporten som en kort tabell med avsnitten och summorna, inte varje konto om användaren inte ber om det.
3. Förklara två eller tre saker som sticker ut, på enkel svenska.
4. Påpeka att bara bokförda verifikationer räknas: finns utkast i perioden (`list_drafts`) kan siffrorna ändras.

## Regler

- Räkna inte om Numeras summor. Behövs en jämförelse: hämta båda perioderna från Numera.
- Ge ingen skatteplanering som kräver en redovisningskonsult. Beskriv vad siffrorna visar och hänvisa vidare.
- Säg tydligt om bokföringen är i testläge.
