---
name: bokfor
description: Går igenom kvitton och fakturor som väntar som utkast i Numera, lägger in bilder och PDF:er som användaren ger dig i chatten, lägger in en komplett kontering med förklaring och bokför när användaren ber om det, och visar sedan allt som bokfördes. Använd när användaren vill bokföra sina utkast, kvitton eller underlag i Numera, skickar ett kvitto i chatten, eller säger t.ex. "gör klart juni".
---

# Bokför utkasten i Numera

Ber användaren dig **bokföra** ("bokför utkasten", "bokför allt", "gör klart juni") konterar du och bokför sedan med `book_vouchers`. Ber användaren bara om **förslag**, eller är det oklart, lägger du utkast som användaren bokför själv. Allt du bokför ska visas för användaren.

## Arbetsgång

1. **Företaget först.** Anropa `get_company`. Notera företagsform (enskild firma eller aktiebolag), momsregistrering, faktura- eller kontantmetoden och om bokföringen är låst. Den informationen styr kontona.
2. **Kvitton i chatten.** Har användaren gett dig en bild eller PDF av ett kvitto eller en faktura: lägg in varje fil med `attach_document` (`data_base64`, `content_type`, `file_name`). Utan `voucher_id` blir det ett nytt utkast som Numera läser av; med `voucher_id` läggs underlaget på ett utkast som saknar underlag (t.ex. en bankrad). Svarar verktyget `duplicate` finns underlaget redan: lägg inte in det igen, säg var det ligger. Högst 5 MB per fil.
3. **Hämta utkasten.** Ligger det mejl i fakturainkorgen (`list_invoice_inbox`): gör utkast av dem med `import_invoice_inbox` först. Sedan `list_drafts` (gärna `only_with_document: true` först). Gruppera dem per motpart, så att alla kvitton från samma butik bokförs likadant.
4. **För varje utkast:**
   1. `get_voucher` med `include_document: true`. Läs underlaget: datum, säljare, totalbelopp, moms per sats, valuta och om det står "reverse charge".
   2. **Hur har bolaget bokfört motparten förut?** `list_vouchers` med motpartens namn som `query`. Följ samma kontering om inget talar emot det.
   3. Behövs ett konto: `search_accounts`. Använd bara konton som finns i Numeras kontoplan.
   4. `propose_booking` med `voucher_id`, alla rader (debet = kredit på öret), `explanation` på enkel svenska (2-4 meningar), `warnings` för det användaren måste kontrollera och `questions` om något avgörande saknas. Sätt `confidence` ärligt.
   5. Om svaret visar fel: rätta och anropa igen. Ge inte upp efter ett fel, men gissa inte heller.
5. **Bokför (bara om användaren bad om det).** `book_vouchers` med id på de utkast som är klara. Bokför inte utkast som har fel, där `confidence` är under 0,7 eller där en fråga är obesvarad: lämna dem som utkast och säg varför.
6. **Rapportera** i en tabell: verifikationsnummer (eller "Utkast"), datum, motpart, belopp, konton och vad användaren behöver kontrollera. Lista först allt som bokfördes, sedan det som ligger kvar som utkast. Säg att ett fel i en bokförd verifikation rättas med knappen Rätta i Numera.

## Auktoritetsordning

1. Företagets inställningar och regler i Numera (instruktionerna som Numeras server skickar).
2. Hur bolaget själv har bokfört samma motpart förut (`list_vouchers`).
3. Först därefter allmän kunskap om BAS-kontoplanen och svensk moms.

## Regler

- **Moms aldrig ur minnet.** Momsbeloppen ska komma från underlaget. Står ingen moms på underlaget, fråga i `questions` i stället för att räkna fram den.
- **Representation, privata köp, utländska tjänster och inventarier** är vanliga fel: lägg en varning och förklara regeln kort.
- Är perioden **låst** (bokslut gjort eller moms avräknad): stoppa, förklara varför och föreslå att användaren rättar i en öppen period i Numera.
- Löner föreslås inte här, de görs under Löner i Numera (Numera stoppar lönekonton i förslag).
- Hitta aldrig på kvitton, belopp eller motparter. Kan underlaget inte läsas: säg det och hoppa över utkastet.
- Skapa nya utkast (utan `voucher_id`) bara när användaren uttryckligen ber om det eller ger dig ett underlag i chatten (`attach_document`).
- Ber användaren att en motpart alltid ska bokföras på ett visst sätt: spara det med `save_counterparty_rule`. Slå aldrig på automatisk bokföring.
- Ett fel i en bokförd verifikation rättas med `correct_voucher` (rättelseverifikation) när användaren ber om det, aldrig genom att ändra den.
- Lägg aldrig på underlag på en bokförd verifikation utan att användaren bett om det; det loggas i behandlingshistoriken.
