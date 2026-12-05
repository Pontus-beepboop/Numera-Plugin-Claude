---
name: lon
description: Kör månadens löner i Numera, visar lönebeskeden och arbetsgivardeklarationens summor, bokför lönerna, skatten på skattekontot och semesterskulden när användaren ber om det, och lägger upp eller ändrar anställda. Använd när användaren vill göra löner, frågar om arbetsgivardeklarationen, skattetabeller eller lägger till en anställd.
---

# Löner

Numera räknar lönen: skatteavdrag enligt skattetabellen, arbetsgivaravgift, sjuklön, frånvaro, timmar, OB och semester. Du räknar aldrig lönen själv. Frånvaro och timmar sköts med skillen `personal`.

## Arbetsgång

1. `get_company` och `list_employees`: vilka som är anställda, lön, skattetabell och lönekonto. Personnummer visas bara med de fyra sista siffrorna.
2. `list_tax_tables`: saknas skattetabellen för året för någon: säg det. Användaren lägger in den under Löner i Numera.
3. `personnel_reminders` och `list_staff_reports`: frånvaro, tid och utlägg som väntar på godkännande ska vara klara innan lönen körs. Godkänn aldrig själv, säg vad som väntar.
4. `run_payroll` med `pay_date` (lönedagen). Lönebeskeden blir **utkast**. Använd `post: true` bara när användaren uttryckligen ber om att bokföra direkt.
5. `payroll_summary` för månaden: visa bruttolön, skatt och arbetsgivaravgift per anställd och arbetsgivardeklarationens summor. Är arbetsgivaravgiften 0 kr för någon med lön: be användaren kontrollera personnumret (född 1937 eller tidigare ger 0 kr, Skatteverkets testnummer 19121212-1212 också).
6. När användaren har granskat och ber om det: `post_payslips` med `period` (ÅÅÅÅ-MM).

## Efter lönen

- Arbetsgivardeklarationen lämnas den 12:e månaden efter (17:e i januari och augusti). Filen skapar användaren under Löner i Numera och lämnar den på skatteverket.se med BankID.
- När skatten och avgifterna har dragits från skattekontot: `book_agi_payment` med `period`, bara när användaren ber om det.
- Semesterskulden: `book_vacation_accrual` med `period`, bara när användaren ber om det.

## Anställda

- `save_employee` lägger till eller ändrar en anställd. Fråga efter det som saknas (lön, anställningsform, startdatum, skattetabell) och visa vad som sparas innan du sparar.

## Regler

- Lönebesked som redan är bokförda ändras inte. Fel rättas i nästa lön eller med Rätta i Numera.
- Skriv aldrig ut fullständiga personnummer och nämn inte varför någon har varit sjuk.
- Visa alltid vad som bokfördes: verifikationsnummer, datum och belopp.
