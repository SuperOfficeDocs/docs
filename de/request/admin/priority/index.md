---
uid: help-de-request-priority
title: Anfrageprioritäten
description: Anfrageprioritäten
keywords: ['Anfragepriorität', 'Priorität', 'Eskalation', 'Anfrage', 'Frist', 'orange Uhr']
author: digitaldiina
date: 12.15.2026
so_version: 12.8
content_type: concept
license: serviceessentials
tier: starter
audience: settings
audience_tooltip: Einstellungen und Verwaltung
redirect_from: /de/request/learn/priority/index
boost: 1.5
userflow_index: true
related:
  - /de/request/admin/priority/create
  - Prioritäten löschen: /de/request/admin/priority/delete
  - Eskalationsstufen erstellen: /de/request/admin/priority/escalation-levels
language: de
---

Allen in SuperOffice erfassten Anfragen wird eine Priorität zugewiesen, die die Wichtigkeit der Anfrage widerspiegelt.

Standardmäßig stehen im System die Prioritäten **Hoch**, **Mittel** und **Niedrig** zur Verfügung. Sie können jedoch sowohl neue Prioritäten hinzufügen als auch die Einstellungen vorhandener Prioritäten bearbeiten.

Die Priorität, die einer Anfrage zugewiesen wird, kann auf Grundlage der folgenden Faktoren bestimmt werden:

* Die Person
* Die Firma
* Das Postfach
* Ein E-Mail-Filter

Nachdem einer Anfrage eine Priorität zugewiesen wurde, kann diese zur Steuerung einer Eskalation der Anfrage verwendet werden.

Zum Beispiel: Sie können festlegen, dass die Anfragen einer bestimmten Firma eine **VIP-Priorität** erhalten und dass Sie per E-Mail benachrichtigt werden, falls die Anfrage nicht bis zu einer bestimmten Frist gelesen wurde.

## Reihenfolge der Prioritätsüberschreibung

Prioritäten setzen andere Prioritäten in folgender Reihenfolge außer Kraft:

1. Priorität für einen E-Mail-Filter
1. Priorität für eine Person
1. Priorität für eine Firma
1. Priorität für ein E-Mail-Postfach
1. Standardprioritäten

Aufgrund dieser Reihenfolge wird der Anfrage einer Person mit hoher Priorität auch dann eine hohe Priorität zugewiesen, wenn das Postfach, an das die E-Mail gesendet wird, eine niedrige Priorität hat.

## Eskalation

Sie können beliebig viele Prioritäten für Anfragen definieren. Für jede Priorität können Eskalationsstufen festgelegt werden, sodass das System eine Anfrage automatisch weiterleitet, falls sie nicht innerhalb eines bestimmten Zeitraums gelesen oder bearbeitet wurde.

Zum Beispiel können **Kundensupport- und Servicelevel-Vereinbarungen (SLA)** festlegen, dass ein Anbieter innerhalb von zwei Stunden mit der Fehlerbehebung beginnen muss. Sie können dann Regeln erstellen, die eine Eskalation der Anfrage auslösen und sie an einen anderen Bearbeiter weiterleiten, wenn sie nicht innerhalb der festgelegten Zeit bearbeitet wurde. Zusätzlich können Benachrichtigungen an Mobiltelefone gesendet werden.

## Fristanzeigen {#deadline}

Wenn eine Anfrage ihre Frist überschreitet, wird auf dem Anfragesymbol eine rote Markierung angezeigt. Sie können außerdem eine orange Uhr für Anfragen anzeigen, deren Frist bald abläuft. Beide Anzeigen legen Sie pro Priorität fest.

Prioritäten mit einer **Frist** von 0h 0m zeigen nie die rote Markierung an. Standardmäßig zeigen vorhandene Prioritäten die rote Markierung an, und die orange Uhr ist deaktiviert.

1. Wählen Sie in Einstellungen und Verwaltung **Anfragen** im Navigator aus.

1. Wählen Sie die Registerkarte **Prioritäten** aus.

1. Wählen Sie die Priorität aus.

1. Legen Sie auf der Registerkarte **Eigenschaften** die Anzeigen fest:

    * **Überschrittene Frist rot anzeigen:** Aktivieren Sie die Option, um die rote Markierung anzuzeigen, wenn die Frist überschritten ist. Deaktivieren Sie sie, um die Markierung für Anfragen mit dieser Priorität auszublenden.
    * **X Min. vor Ablauf der Frist orange anzeigen:** Geben Sie an, wie lange vor Ablauf der Frist die orange Uhr angezeigt wird. Die Zeit wird nur innerhalb der Stunden gezählt, die unter **Zeitrahmen** festgelegt sind.

1. Klicken Sie auf **Speichern**.

![Einstellungen für Fristanzeigen auf der Registerkarte Eigenschaften einer Priorität -screenshot][img1]

## Zugänglichkeit

Jeder Priorität ist eine **Zugänglichkeitsoption** zugewiesen. Falls die Priorität einer Anfrage auf **Extern** gesetzt ist, kann sie über das **SuperOffice Kundenzentrum** ausgewählt werden.

Falls mehr als zwei Prioritäten extern verfügbar sind, kann der Kunde die gewünschte Priorität für seine Anfrage auswählen. Dadurch kann es vorkommen, dass Kunden ihren Anfragen eine unnötig hohe Priorität zuweisen, um eine schnellere Antwort zu erhalten. Um dies zu vermeiden, sollten die höchsten Prioritäten auf **Intern** gesetzt werden, während **Mittel** und **Niedrig** extern verfügbar sind.

[img1]: /media/loc/en/admin/admin-requests-priorities-deadline.png
