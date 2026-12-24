---
title: Suppliers
icon: plug
description: Connect flight and hotel suppliers with your own accounts, and switch each one on or off.
---

![Supplier integrations](suppliers)

## Two kinds of supplier

- **API suppliers** bring live prices, for example Amadeus, Sabre, Duffel, PKFARE, Hotelbeds, WebBeds and Agoda.
- **Manual** entries let you sell the hotels, tours, Umrah packages and visas that you add yourself.

The switch on each card turns a supplier on or off. The labels show whether it is connected, and whether it runs in **Sandbox** (test) or **Live** mode.

## Connect an API supplier

![Enter and test the API credentials](supplier-api)

1. Press **Edit** on the supplier card.
2. **Basic information:** check the name and the module.
3. **API credentials:** type the keys from your supplier and press **Test credentials**. Continue when the test passes.
4. **Financial information:** set your commission and markups.
5. **Development mode:** keep it on while you test. Turn it off for real bookings.
6. **Review and save**, then switch the supplier on.

Some hotel suppliers have one more step to import their hotel data.

!!! note "Your keys are safe"
    Credentials are stored encrypted. The page only shows the encrypted value. To change one, type the new value.

!!! warning "Go live only when both sides are ready"
    Many suppliers ask for a certification before they give live keys. Keep development mode on until you have them.

## Markups

You can set a separate markup for direct customers (**B2C**) and for agents (**B2B**), as a percentage or a fixed amount. The markup is added to the supplier price before the customer sees it.
