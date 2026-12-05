---
name: faktura
description: Skapar fakturor, offerter, proformafakturor och orderbekräftelser i Numera från det användaren berättar, gör offerter till fakturor, följer upp kundsvar, betalningar och förfallna fakturor och sköter kund- och artikelregistret och återkommande fakturor. Använd när användaren vill fakturera, skapa en offert, se vad som är obetalt, skicka påminnelser eller registrera en betalning.
---

# Fakturor, offerter och kunder

## Ny faktura eller offert

1. Anropa `get_company` för företagsform, metod och om företaget är momsregistrerat.
2. Hitta kunden med `list_customers`. Finns den inte: fråga efter namn, organisationsnummer och e-post. Slå gärna upp organisationsnumret med `lookup_company`. Skapa kunden med `create_customer` först när användaren har sagt ja. Ändringar på en befintlig kund görs med `update_customer`.
3. Finns varan eller tjänsten i artikelregistret (`list_articles`): använd dess pris, enhet, moms och konto. Ny artikel som ska återanvändas: `save_article` när användaren ber om det.
4. Skapa utkastet med `create_invoice_draft`: en rad per vara eller tjänst, med antal, enhet, à-pris utan moms och momssats. Välj sort (faktura, offert, proformafaktura eller orderbekräftelse). Fråga om något avgörande saknas. Utkastet får inget nummer och bokförs inte.
5. Visa utkastet kort: kund, rader, summa med och utan moms, förfallodag eller giltighetstid.
6. Gör fakturan klar med `issue_invoice` **bara när användaren ber om det** ("gör den klar", "skicka den"). Den får då nummer och OCR och bokförs med fakturametoden (med kontantmetoden bokförs den när den är betald).
7. Anropa `invoice_send_options` och säg hur den kan skickas och vad Numera föreslår:
   - E-faktura och e-post: e-fakturan går in i kundens ekonomisystem och kunden får samma faktura som PDF i mejlen.
   - E-faktura (Peppol): kommuner, regioner och myndigheter tar bara emot e-faktura.
   - E-post från Numera.
   - Ladda ner som PDF och skicka själv.
8. Avsluta med att användaren skickar den själv: öppna fakturan under Fakturor i Numera och välj **Skicka fakturan**.

## Offerter

- `quote_responses` hämtar kundernas svar på offertlänkarna (godkänd, avböjd eller öppen) och uppdaterar statusen.
- En godkänd offert, proformafaktura eller orderbekräftelse blir ett fakturautkast med `quote_to_invoice`. Fortsätt sedan från steg 5 ovan.

## Obetalt och betalningar

- `list_invoices` med `status: "obetalda"` eller `"forfallna"` visar vad kunderna är skyldiga.
- Har kunden betalat: `register_payment` med fakturans `document_id`, datum och belopp (utan belopp betalas allt som är kvar, ett mindre belopp blir en delbetalning). Är betalningen redan en rad på banken: koppla hellre raden med `match_bank_transaction`.
- Påminnelser: kör alltid `batch_remind_overdue` med `dry_run: true` först, visa listan och skapa påminnelserna först när användaren sagt ja. Användaren skickar mejlen i Numera.
- Fel i en utfärdad faktura rättas med en kreditfaktura (`create_credit_note`, hel eller delvis), aldrig genom att ändra den.
- `payment_details` visar betalningsuppgifterna på fakturorna (bankgiro, IBAN, Swish) och det som ser fel ut. Uppgifterna ändrar användaren själv.

## Återkommande fakturor

- `list_recurring_invoices` visar mallarna. `save_recurring_invoice` lägger till eller ändrar en mall när användaren ber om det.
- `run_recurring_invoices` skapar månadens förfallna fakturor som utkast. Använd `issue: true` bara när användaren uttryckligen vill att de görs klara och bokförs direkt.

## Principer

- Du skickar aldrig en faktura, och du utfärdar eller bokför bara när användaren ber om det.
- Priser och belopp kommer från användaren eller Numeras artikelregister, gissa inte.
- Personnummer på privatkunder visas bara med de fyra sista siffrorna. Skriv aldrig ut fler.
