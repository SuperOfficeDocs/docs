---
uid: help-no-request-priority
title: Saksprioriteter
description: Saksprioriteter
keywords: ['saksprioritet', 'prioritet', 'eskalering', 'sak', 'tidsfrist', 'oransje klokke']
author: digitaldiina
date: 12.15.2026
so_version: 12.8
content_type: concept
license: serviceessentials
tier: starter
audience: settings
audience_tooltip: Innstillinger og vedlikehold
redirect_from: /no/request/learn/priority/index
boost: 1.5
userflow_index: true
related:
  - Opprett prioritet: /no/request/admin/priority/create
  - Slett prioritet: /no/request/admin/priority/delete
  - Opprett eskaleringsnivåer: /no/request/admin/priority/escalation-levels
language: no
---

Alle saker som registreres i SuperOffice, tilordnes en prioritet som gjenspeiler hvor viktig henvendelsen er.

Standardprioritetene som følger med systemet, er **Høy**, **Medium** og **Lav**. Du kan imidlertid både opprette nye prioriteter og redigere innstillingene for eksisterende prioriteter.

Hvilken prioritet en sak tilordnes, kan bestemmes av for eksempel:

* Personen
* Firmaet
* E-postkassen
* Et e-postfilter

Når en sak er tilordnet en prioritet, kan prioriteten brukes til å styre en eventuell eskalering av saken.

For eksempel: Du kan angi at saker som kommer fra et bestemt firma, skal ha VIP-prioritet, og at du skal varsles per e-post hvis saken ikke er blitt lest innen en bestemt tidsfrist.

## Overstyr rekkefølge

Prioriteter overstyrer hverandre i følgende rekkefølge:

1. Prioritet angitt for et e-postfilter
1. Prioritet angitt for en person
1. Prioritet angitt for et firma
1. Prioritet angitt for en e-postkasse
1. Standardprioriteter

På grunn av denne rekkefølgen vil en sak fra en person med høy prioritet få høy prioritet selv om e-postkassen personen sender til har lav prioritet.

## Eskalering

I SuperOffice kan du definere så mange prioriteter du vil. Til hver prioritet kan du definere [eskaleringsnivåer][3], slik at systemet sender henvendelsen videre i organisasjonen hvis den ikke er blitt lest eller behandlet innen en viss tid.

For eksempel kan brukerstøtte- og SLA-avtaler spesifisere at leverandøren må starte problemløsing innen to timer. Du kan da definere regler som eskalerer saken og omfordeler den til nye saksbehandlere hvis den ikke er lest eller behandlet innen dette tidsrommet. Du kan definere så mange eskaleringsnivåer du vil, og også bli varslet via SMS.

## Tidsfristindikatorer {#deadline}

Når en sak passerer tidsfristen, vises et rødt merke på saksikonet. Du kan også vise en oransje klokke på saker som nærmer seg tidsfristen. Du angir begge indikatorene per prioritet.

Prioriteter med en **Tidsfrist** på 0h 0m viser aldri det røde merket. Som standard viser eksisterende prioriteter det røde merket, og den oransje klokken er slått av.

1. I Innstillinger og vedlikehold velger du **Saker** i navigatoren.

1. Velg fanen **Prioriteter**.

1. Velg prioriteten.

1. I fanen **Egenskaper** angir du indikatorene:

    * **Vis passert tidsfrist som rød:** Merk av for å vise det røde merket når tidsfristen er passert. Fjern avmerkingen for å skjule det for saker med denne prioriteten.
    * **Vis som oransje X min før passert tidsfrist:** Angi hvor lenge før tidsfristen den oransje klokken vises. Tiden telles bare innenfor timene som er angitt under **Tidsramme**.

1. Klikk på **Lagre**.

![Innstillinger for tidsfristindikatorer i fanen Egenskaper for en prioritet -screenshot][img1]

## Tilgjengelighet

Hver prioritet har en tilgjengelighetsegenskap knyttet til seg. Hvis sakens prioritet settes til **Ekstern**, vil prioriteten være synlig i SuperOffice Kundesenter.

Hvis mer enn to prioriteter er eksternt tilgjengelige, kan kunden velge hvilken prioritet som skal gjelde for saken. Dette kan føre til at saken får høyere prioritet enn nødvendig, ettersom kunden ofte vil velge den høyeste tilgjengelige prioriteten for å få raskest mulig svar. Derfor bør de høyeste prioritetene settes til **Intern**, mens **Medium** og **Lav** kan være eksternt tilgjengelige.

[3]: /no/request/admin/priority/escalation-levels

[img1]: /media/loc/en/admin/admin-requests-priorities-deadline.png
