---
title: WebBeds data
icon: bed
description: WebBeds has its own menu, because its hotel list is stored on your server and refreshed every month.
---

![WebBeds logs](webbeds-logs)

## Settings

**WebBeds → Settings** opens the normal [supplier steps](/admin/suppliers/#connect-an-api-supplier): credentials, markup and test mode.

## Import hotels

1. Open **WebBeds → Import**.
2. Copy the **crontab line** and add it to the cron jobs of your server.
3. Press **Start import**. You can leave the page, the server keeps working.

The table shows each city as imported, outdated, failed or not imported yet. You can import one city again at any time. When every city is done for the month, the job rests until the next month.

## Logs

**WebBeds → Logs** keeps every API call, grouped by customer journey: search, details, room block, payment and booking. Failed bookings are marked in red. Card numbers and passwords are hidden. Download a log when WebBeds support asks for it.
