---
uid: help-nl-request-priority
title: Verzoekprioriteiten
description: Verzoekprioriteiten
keywords: ['verzoek', 'prioriteit', 'escaleren', 'deadline', 'oranje klok']
author: digitaldiina
date: 12.15.2026
so_version: 12.8
content_type: concept
tier: starter
audience: settings
audience_tooltip: Settings and maintenance
redirect_from: /nl/request/learn/priority/index
boost: 1.5
userflow_index: true
related:
  - Prioriteit maken: /nl/request/admin/priority/create
  - Prioriteiten verwijderen: /nl/request/admin/priority/delete
  - Escalatieniveaus maken: /nl/request/admin/priority/escalation-levels
language: nl
---

Alle verzoeken die in SuperOffice zijn geregistreerd, worden toegewezen aan een prioriteit die het belang van het verzoek weerspiegelt.

De standaardprioriteiten in het systeem zijn **Hoog**, **Gemiddeld** en **Laag**. U kunt echter zowel nieuwe prioriteiten toevoegen als de instellingen van bestaande prioriteiten bewerken.

De prioriteit van een verzoek kan bijvoorbeeld worden bepaald door:

* De persoon
* Het bedrijf
* De postbus
* Een e-mailfilter

Nadat een prioriteit is toegewezen aan een verzoek, kan deze worden gebruikt om een escalatie van het verzoek te beheren.

Bijvoorbeeld: u kunt instellen dat alle verzoeken van een bepaald bedrijf VIP-prioriteit moeten hebben en dat u per e-mail een melding wilt ontvangen wanneer het verzoek niet binnen een bepaalde tijd is gelezen.

## Volgorde van overschrijven

Prioriteiten overschrijven elkaar in deze volgorde:

1. Prioriteit opgegeven voor een e-mailfilter
1. Prioriteit opgegeven voor een persoon
1. Prioriteit opgegeven voor een bedrijf
1. Prioriteit opgegeven voor een postbus
1. Standaardprioriteiten

Door deze volgorde krijgt een verzoek van een persoon met een hoge prioriteit altijd voorrang, zelfs als de postbus een lage prioriteit heeft.

## Escalatie

Voor verzoeken kunt u een onbeperkt aantal prioriteiten definiëren. Voor elke prioriteit kunt u escalatieniveaus instellen, zodat het systeem het verzoek automatisch escaleert als het niet binnen een bepaalde tijd is gelezen of verwerkt.

Bijvoorbeeld: gebruikersondersteuning en SLA-overeenkomsten kunnen vereisen dat een leverancier binnen 2 uur begint met het oplossen van een probleem. U kunt dan instellen dat verzoeken worden geëscaleerd en aan een nieuwe behandelaar worden toegewezen als ze niet binnen de opgegeven tijd zijn verwerkt. U kunt meerdere escalaties instellen en meldingen ontvangen via e-mail of telefoon.

## Deadline-indicatoren {#deadline}

Wanneer een verzoek de deadline overschrijdt, wordt een rode markering op het verzoekpictogram weergegeven. U kunt ook een oranje klok weergeven bij verzoeken waarvan de deadline nadert. U stelt beide indicatoren per prioriteit in.

Prioriteiten met een **Deadline** van 0h 0m tonen nooit de rode markering. Standaard tonen bestaande prioriteiten de rode markering en staat de oranje klok uit.

1. Selecteer in Instellingen en onderhoud **Verzoeken** in de navigator.

1. Selecteer het tabblad **Prioriteiten**.

1. Selecteer de prioriteit.

1. Stel op het tabblad **Eigenschappen** de indicatoren in:

    * **Verstreken deadline rood weergeven:** Schakel deze optie in om de rode markering te tonen wanneer de deadline is verstreken. Schakel de optie uit om de markering te verbergen voor verzoeken met deze prioriteit.
    * **X min. voor het verstrijken van de deadline oranje weergeven:** Geef op hoe lang voor de deadline de oranje klok wordt weergegeven. De tijd wordt alleen geteld binnen de uren die zijn ingesteld onder **Tijdsperiode**.

1. Klik op **Opslaan**.

![Instellingen voor deadline-indicatoren op het tabblad Eigenschappen van een prioriteit -screenshot][img1]

## Toegankelijkheid

Elke prioriteit heeft een toegankelijkheidsinstelling. Als de prioriteit op **Extern** is ingesteld, is deze toegankelijk via het SuperOffice Customer Centre.

Als er meer dan twee externe prioriteiten beschikbaar zijn, kan de klant de prioriteit van zijn verzoek zelf kiezen. Dit kan ertoe leiden dat klanten altijd de hoogste prioriteit selecteren om sneller een antwoord te krijgen. Daarom is het verstandig om de hoogste prioriteiten als **Intern** in te stellen en alleen **Gemiddeld** en **Laag** extern beschikbaar te maken.

[img1]: /media/loc/en/admin/admin-requests-priorities-deadline.png
