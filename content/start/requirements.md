---
title: Requirements
icon: server
description: What your server needs before you install the platform.
---

## Server

| Item | Needed |
| --- | --- |
| PHP | 8.2 or newer |
| Database | MySQL 5.7 or newer, or MariaDB |
| Web server | Apache with `mod_rewrite` (normal on cPanel hosting) |
| Storage | 1 GB free, more if you upload many photos |
| Memory | 512 MB or more |
| SSL | Required for payments and logins |
| Domain | Your own, for example `youragency.com` |

## Accounts you may need

- A **supplier account** for live flights or hotels, for example Amadeus, Sabre, Duffel, Hotelbeds or WebBeds. You get the credentials from the supplier. API access is not part of the license.
- A **payment gateway account**, for example Stripe or PayPal.
- A **Resend account** to send emails from your domain.
- A **CurrencyLayer key** if you want exchange rates to update by themselves.

!!! note "You can start without suppliers"
    Tours, Umrah packages and hotels that you add by hand can be sold without any supplier API.
