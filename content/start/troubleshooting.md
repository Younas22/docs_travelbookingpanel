---
title: Common issues
icon: life-ring
description: Quick answers to the problems people meet most.
---

| Problem | Try this |
| --- | --- |
| Error 500 | Check the database values in `.env` and that `storage` is writable. Read `storage/logs/laravel.log`. |
| No styles or images | The domain must point to the main project folder, not to `public`. |
| Uploaded documents do not open | Run `php artisan storage:link`. |
| Settings changed but the site looks the same | Run `php artisan optimize:clear` and reload the page. |
| Customers get no emails | Send a test in [Email settings](/admin/settings-email/). The sender email must be on your verified domain. |
| No flights or hotels in the results | Check that the supplier is switched on and its [credentials test](/admin/suppliers/#connect-an-api-supplier) passes. |
| Payment page fails | Check that test mode matches your keys in [Payments](/admin/settings-payment/). |
| An agent sees "Access denied" | Switch on the module under the agent's [permissions](/admin/agents/#permissions). |

Still stuck? [Message us on WhatsApp](https://wa.me/923207560200) with a screenshot and the time it happened.
