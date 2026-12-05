---
name: moms
description: Förbereder momsdeklarationen i Numera, visar momsen ruta för ruta, deklarationsdatum och vad som ska kontrolleras innan filen skapas, avräknar momsen när användaren ber om det och tar fram OSS-deklarationen för EU-försäljning. Använd när användaren frågar om moms, momsdeklaration, OSS eller vad som ska betalas till Skatteverket.
---

# Momsen inför deklarationen

## Arbetsgång

1. `get_company`: momsregistrering, momsperiod (månad, kvartal eller år), pågående period och sista dag. Är företaget inte momsregistrerat: säg det och avsluta.
2. `vat_report` (med `date` i perioden, standard är den senast avslutade): rutorna i hela kronor, moms att betala eller få tillbaka, sista dag, om momsen redan är avräknad och Numeras kontroller före filen. Utgå från Numeras siffror.
3. `list_drafts`: utkast med datum i perioden ska bokföras först, annars blir deklarationen fel. Erbjud skillen `bokfor`.
4. Kontrollera omvänd moms om kontrollerna pekar på det: `list_vouchers` för perioden med `account: 2614` (och 4535, 4531, 4515). Varje rad på 2614 ska ha en motsvarande rad på 2645.
5. Sammanfatta: belopp att betala eller få tillbaka, sista dag och en kort lista med det som måste göras innan.

## Så lämnas deklarationen

Användaren skapar filen i Numera: **Moms, Skapa fil**. Den laddas upp på skatteverket.se, Lämna momsdeklaration, Lämna via fil, och signeras med BankID. Claude lämnar aldrig in något själv.

Efteråt bokförs momsavräkningen mot 2650. Det gör användaren i Numera, eller du med `settle_vat` (datum i perioden) **bara när användaren ber om det** och perioden är slut. Kör `vat_report` först och åtgärda det som stoppar.

## Försäljning till privatpersoner i andra EU-länder (OSS)

`oss_report` med `year` och `quarter` ger deklarationen i euro per land, momssats och varor eller tjänster. Fakturor i kronor behöver ECB:s eurokurs för kvartalets sista dag (`eur_rate`): fråga efter den, gissa inte. Filen skapar användaren under Inställningar, Import/export.

## Regler

- Momsbelopp och rutor kommer från Numera, aldrig ur minnet.
- En avräknad period är låst. Rättelser görs i en öppen period.
- Vid tveksamhet om en affärshändelse är momspliktig: förklara att det behöver kontrolleras och hänvisa till Skatteverket eller en redovisningskonsult.
