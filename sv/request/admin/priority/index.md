---
uid: help-sv-request-priority
title: Ärendeprioriteter
description: Ärendeprioriteter
keywords: ['ärendeprioritet', 'prioritet', 'eskalering', 'ärende', 'tidsfrist', 'orange klocka']
author: digitaldiina
date: 12.15.2026
so_version: 12.8
content_type: concept
tier: starter
audience: settings
audience_tooltip: Settings and maintenance
redirect_from: /sv/request/learn/priority/index
boost: 1.5
userflow_index: true
related:
  - Skapa prioritet: /sv/request/admin/priority/create
  - Ta bort prioriteter: /sv/request/admin/priority/delete
  - Skapa eskaleringsnivåer: /sv/request/admin/priority/escalation-levels
language: sv
---

Alla ärenden som registreras i SuperOffice tilldelas en prioritet som återspeglar hur viktigt ärendet är.

De standardprioriteter som finns i systemet är **Hög**, **Medel** och **Låg**. Men du kan både lägga till nya prioriteter och ändra inställningarna för befintliga prioriteter.

Den prioritet som ett visst fall tilldelas kan t.ex. bero på:

* Kontakten
* Företaget
* E-postlådan
* Ett e-postfilter

När ett ärende har fått en prioritet kan den användas för att styra eventuell eskalering av ärendet.

Till exempel kan du ange att ärenden från ett visst företag ska ha VIP-prioritet och att du ska meddelas via e-post om ärendet inte har lästs inom en viss tidsfrist.

## Prioritetsordning

Prioriteter åsidosätter andra prioriteter i följande ordning:

1. Prioritet specificerad för ett e-postfilter
1. Prioritet specificerad för en kontakt
1. Prioritet specificerad för ett företag
1. Prioritet specificerad för en e-postinkorg
1. Standardprioriteter

På grund av denna ordning kommer ett ärende från en kontakt med hög prioritet att få hög prioritet även om den e-postlåda som personen skickar ärendet till har låg prioritet.

## Eskalering

I SuperOffice-ärenden kan du definiera så många prioriteter du vill. För varje prioritet kan du definiera olika eskaleringsnivåer, så att ärendet vidarebefordras inom organisationen om det inte har lästs eller behandlats inom en viss tid.

Till exempel specificerar support- och SLA-avtal att leverantören måste påbörja felsökning inom t.ex. 2 timmar. Du kan sedan definiera åtgärder som gör att ärendet eskaleras och tilldelas till nya ärendehandläggare om det inte har lästs eller behandlats inom denna tid. Du kan definiera så många åtgärder du vill och även meddelas via mobiltelefon.

## Tidsfristindikatorer {#deadline}

När ett ärende passerar sin tidsfrist visas en röd markering på ärendeikonen. Du kan också visa en orange klocka på ärenden som närmar sig sin tidsfrist. Du ställer in båda indikatorerna per prioritet.

Prioriteter med en **Tidsfrist** på 0h 0m visar aldrig den röda markeringen. Som standard visar befintliga prioriteter den röda markeringen, och den orange klockan är avstängd.

1. I Inställningar och underhåll väljer du **Ärenden** i navigatorn.

1. Välj fliken **Prioriteter**.

1. Välj prioriteten.

1. På fliken **Egenskaper** ställer du in indikatorerna:

    * **Visa passerad tidsfrist som röd:** Markera för att visa den röda markeringen när tidsfristen har passerats. Avmarkera för att dölja den för ärenden med denna prioritet.
    * **Visa som orange X min innan tidsfristen passeras:** Ange hur lång tid före tidsfristen den orange klockan visas. Tiden räknas bara inom de timmar som anges under **Tidsram**.

1. Klicka på **Spara**.

![Inställningar för tidsfristindikatorer på fliken Egenskaper för en prioritet -screenshot][img1]

## Tillgänglighet

Varje prioritet har en tillgänglighetsegenskap kopplad till sig. Om ärendets prioritet är inställd på **Externt**, blir prioriteten tillgänglig via SuperOffice Customer Centre.

Om fler än två prioriteter är tillgängliga externt kan kunden välja vilken prioritet som ska gälla för ärendet. Detta kan leda till att ärendet får en högre prioritet än nödvändigt, eftersom kunden vill få ett svar så snabbt som möjligt och sannolikt väljer den högsta möjliga prioriteten. Därför bör de högsta prioriteterna ställas in som **Internt**, medan **Medel** och **Låg** görs tillgängliga externt.

[img1]: /media/loc/en/admin/admin-requests-priorities-deadline.png
