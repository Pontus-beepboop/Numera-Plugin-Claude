---
name: manad
description: Går igenom månadsavslutet i Numera steg för steg, utkast, bankavstämning mot kontoutdraget, obetalda fakturor, löner och kommande deklarationer. Använd när användaren vill stänga en månad eller undrar vad som ska göras i slutet av månaden.
---

# Månadsavslut

Fråga vilken månad det gäller om användaren inte har sagt det (standard: förra månaden).

## Steg

1. `get_company`: metod, momsperiod, låst läge och deadlines. Kör sedan `month_close_status` (med `year` och `month`): Numeras egen checklista för månaden med bankrader som inte är avstämda, saknade kvitton, utkast, förfallna periodiseringar, löner och obesvarade frågor. Bygg vidare på den.
2. **Utkast i månaden.** `list_drafts`, filtrera på månaden. Alla ska bokföras eller tas bort i Numera. Erbjud att bokföra dem (skillen `bokfor`).
3. **Bankavstämning.** `account_balances` med `to` = månadens sista dag och `accounts: "1930"`. Be användaren om saldot på kontoutdraget samma dag. Skiljer det: lista månadens verifikationer på 1930 (`list_vouchers` med `account: 1930`) och hjälp till att hitta skillnaden. Bokför inget, föreslå i stället vad som saknas. Har Numera en bankkoppling: `fetch_bank_transactions` hämtar nya rader, och `list_bank_transactions` visar vad som inte är kopplat.
4. **Obetalda fakturor.** Fakturametoden: saldon på 1510 och 2440. Kontantmetoden: obetalda fakturor ligger som utkast och bokförs när de betalas.
5. **Löner.** (Själva lönekörningen: skillen `lon`.) `payroll_summary` för månaden: bruttolön, skatt, arbetsgivaravgift, om arbetsgivardeklarationen är lämnad och betald, och lönebesked som inte är bokförda. Kör också `personnel_reminders`, `list_staff_reports` och `list_absences` för månaden: frånvaro och timmar som saknas, rapporter från anställda som väntar på godkännande och sådant som har en deadline (provanställning, anställningsbevis, Försäkringskassan). Påminn om arbetsgivardeklarationen den 12:e månaden efter (17:e i januari och augusti), som görs under Löner i Numera. Är arbetsgivaravgiften 0 kr för någon med lön: be användaren kontrollera personnumret (född 1937 eller tidigare ger 0 kr, Skatteverkets testnummer 19121212-1212 också).
6. **Moms.** Slutar momsperioden med månaden: erbjud att förbereda momsdeklarationen (skillen `moms`).
7. **Skattekontot.** Saldo på 1630 jämfört med Skatteverkets skattekonto, om användaren har det.
8. **Periodiseringar och frågor.** `list_accruals` för förfallna månader (bokförs med `post_accrual_month` när användaren ber om det) och `list_voucher_comments` för obesvarade frågor på verifikationer.

## Resultat

En checklista med bockar för det som är klart och tydliga åtgärder för resten, med var i Numera de görs.

## Regler

- Bara läsning, utom om användaren ber om förslag eller ber dig bokföra ("gör klart månaden"); då gäller reglerna i skillen `bokfor`.
- Låst period: förklara att rättelser görs i en öppen period.
