---
title: Payments
icon: credit-card
description: Take card payments and choose which gateways customers see.
---

![Payment gateways](set-payment)

The switch on each card shows or hides the gateway at checkout.

## Set up a gateway

![Stripe settings](set-stripe)

1. Press **Configure**.
2. Copy the keys from your gateway account into the credential fields. For Stripe, these are the publishable key and the secret key.
3. Keep **Test mode** on and make a test booking.
4. Enter the live keys, turn test mode off and save.

!!! danger "Never share your secret key"
    Do not send it by email or chat. If it leaks, make a new one in your gateway account right away.

The money goes straight to your own gateway account. We never hold it.
