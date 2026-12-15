---
uid: mirroring_requirements
title: Database Mirroring requirements
description: Prerequisites for running the Database Mirroring client on a customer-managed host.
keywords: ['prerequisites', '.NET 10', 'self-contained', 'SQL Server']
author: SuperOffice Product and Engineering
date: 12.04.2026
so_version: 12
content_type: reference
platform: web
deployment: online
language: en
---

The Database Mirroring client runs on a customer-managed host and connects **outbound** to SuperOffice. There is no public endpoint to host, no IIS site, no SuperOffice-issued certificate to install, and no inbound firewall rule to maintain.

A SuperOffice Online subscription that includes the **Database Mirroring** add-on is required. Custom apps that incorporate Database Mirroring need the same subscription.

## Host

* Any Windows host supported by .NET 10.
* **Local administrator rights** for the initial provisioning and Windows Service installation.

Sizing depends on the size of the source database and the throughput required:

| Resource | Minimum | Recommended |
|---|---|---|
| RAM | 4 GB | 8 GB or more |
| Disk space (replica DB excluded) | Modest - the client binary and logs only | |
| Disk space for the replica DB | Plan for it to grow to roughly the size of the source CRM data, plus headroom for indexes | |

## Software

* **No .NET runtime to install.** The client (`SuperOffice.Online.Replication.Client.exe`) is published as a self-contained, single `.exe` with the .NET runtime bundled inside it, so you don't need to install .NET on the host.
* **Microsoft SQL Server** for the replica database. An empty database is recommended for the initial setup. SQL Server Express Edition is sufficient for small tenants; use Standard Edition (or higher) when you need SQL Agent, larger databases, or higher throughput.
* The SQL login used by the client needs **`db_owner`** on the replica database, so it can create and alter tables and maintain the internal `_ReplicationState` table.

The client moved from .NET 8 to .NET 10 in March 2026. .NET 10 is a long-term support (LTS) release, supported by Microsoft until November 2028.

## Network

* **Outbound HTTPS (443)** from the host to the SuperOffice Replication Dispatcher and Service URLs.
* No inbound ports.
* No SuperOffice-issued TLS certificates.

If you operate behind a strict outbound proxy, allow-list the SuperOffice replication endpoints (the exact URLs are shown in the terminal output after `provision` and in the [setup guide][1]).

## Backup

The replica database does not normally need its own backup strategy. The data is a copy of the SuperOffice cloud master and can always be re-synced. The exceptions are any **local additions** you make on top of the replica:

* Custom indexes, views, synonyms, triggers
* Application-specific tables that share the database

Back those up using your normal SQL Server backup process.

## Related

* [Set up the Database Mirroring client][1]
* [Overview][2]
* [SQL Server schema][3]

[1]: ./setup-guide
[2]: ./overview
[3]: ./sql-server-schema
