---
name: kolla
description: Kontrollerar bokföringen i Numera utan att ändra något och ger en prioriterad åtgärdslista, gamla utkast, möjliga dubbletter, saldon som ser fel ut och kommande deadlines. Använd när användaren vill veta om bokföringen är i ordning.
---

# Kontrollera bokföringen

Bara läsning. Anropa aldrig `propose_booking` i den här skillen. Det enda som får ändras är en möjlig dubblett som användaren själv säger är riktig (se punkt 4).

## Kontroller

1. `get_company`: företagsform, metod, momsperiod, låst läge, deklarationsdatum och antal utkast.
2. **Numeras kontrollkörning.** `audit` (gärna `min_priority: "medel"` först). Den ger en prioriterad lista med var i Numera varje sak rättas. Bygg vidare på den, upprepa den inte rakt av.
3. **Gamla utkast.** `list_drafts`. Ett utkast vars datum ligger mer än 50 dagar efter månadens slut ska bokföras snarast (bokföringslagen 5 kap. 2 §).
4. **Möjliga dubbletter.** `audit` listar dem med ett `finding_id`. Komplettera med `list_vouchers` för perioden: samma motpart, samma belopp och datum inom några dagar. Säg "möjlig dubblett", inte "dubblett". Säger användaren att båda är riktiga (samma hyra två månader i rad): `dismiss_duplicate` med fyndets `finding_id`, så visas den inte igen. Fråga först och gör det aldrig på eget initiativ. Är den en riktig dubblett rättas den i Numera med en rättelseverifikation.
5. **Saldon som ser fel ut.** `account_balances` för innevarande år:
   - 1930 (företagskontot) i kredit, dvs. negativt saldo på banken.
   - Aktiebolag: 2893 i debet betyder att bolaget har lånat ut pengar till ägaren, vilket normalt är förbjudet (ABL 21 kap.).
   - 1510 och 2440 med gamla poster (fakturametoden): obetalda kund- och leverantörsfakturor.
   - 2650 eller 1630 som inte går ihop med det Numera visar för momsen och skattekontot.
6. **Löner.** Finns lönekonton (7010-7299): `payroll_summary`. Är arbetsgivaravgiften 0 kr för någon med lön är personen född 1937 eller tidigare enligt personnumret. Det är ovanligt: be användaren kontrollera personnumret under Löner (Skatteverkets testnummer 19121212-1212 ger alltid 0 kr). Finns anställda: `personnel_reminders` för det som är försenat eller snart ska göras (provanställning, anställningsbevis, anmälan till Försäkringskassan, semesterår, rapporter som väntar på godkännande).
7. **Numreringen och frågor.** `list_voucher_gaps` för luckor i verifikationsnumreringen och om de är förklarade. `list_voucher_comments` för obesvarade frågor på verifikationer.
8. **Deadlines** från `get_company` (moms, och arbetsgivardeklaration den 12:e om det finns löner).

## Resultat

En åtgärdslista sorterad efter allvar och datum: **Måste göras**, **Bör kontrolleras**, **Bra att veta**. Varje punkt: vad, varför (en mening) och var i Numera det rättas. Avsluta med vad som ser bra ut, så att användaren vet vad som är kontrollerat.

## Regler

- Påstå inget som verktygen inte visar. Skriv "kunde inte kontrolleras" när en kontroll inte går att göra med verktygen.
- Ge ingen juridisk eller skatterättslig bedömning utöver att peka på regeln; hänvisa till redovisningskonsult vid tveksamhet.
