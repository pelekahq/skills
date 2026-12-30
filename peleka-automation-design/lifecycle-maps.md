# Lifecycle maps

Pick the map for the business, then compare with what's already running. Start with the first two or three rows: they reach the most people.

## Contents
- Online stores
- Nonprofits
- Creators and newsletters
- Service businesses
- Flow shapes

## Online stores (Shopify or WooCommerce connected)

| Moment | Flow | Trigger |
|---|---|---|
| Signs up | Welcome, 2-3 emails | New subscriber joined |
| Leaves a cart | Cart recovery, 2 emails | Abandoned cart |
| Order not paid | Payment reminder, 2 emails | Order not paid yet |
| First order | Thank you, then review ask after 7 days | Made a purchase |
| Goes quiet | Win-back after about 90 days | Segment or inactive condition |
| Birthday | One email, optional code | Birthday (needs a Birthday date field) |

## Nonprofits

| Moment | Flow | Trigger |
|---|---|---|
| Signs up | Welcome: who you are, what's coming, one way to help | New subscriber joined or a form |
| Gives or volunteers | Thank you within a day, then impact update later | Tag, form or custom event |
| Hasn't given in a year | Donor win-back | Segment or custom event |
| Event sign-up | Reminder a day before, thank you after | Form submitted or tag |

## Creators and newsletters

| Moment | Flow | Trigger |
|---|---|---|
| Subscribes | Welcome with best past pieces | New subscriber joined |
| Buys a product or course | Onboarding, 3-4 emails | Made a purchase or tag |
| Stops opening | Re-engagement, then archive the quiet | Segment |

## Service businesses

| Moment | Flow | Trigger |
|---|---|---|
| Enquires | Reply-style follow-up, then a nudge | Form submitted |
| Becomes a client | Onboarding: what happens next | Tag |
| Renewal coming | Reminder 30 days before | Date field match (Month & day field) |
| After a job | Review ask | Tag |

## Flow shapes

**Welcome:** email (what to expect) → wait 2 days → email (best content or first offer) → condition: clicked within 3 days → tag `welcomed`.

**Cart recovery:** wait a few hours → email with the cart (`{{cart_url}}`) → wait 1 day → condition: made a purchase within 2 days (yes = end) → last nudge.

**Payment reminder:** wait 1 day → email with `{{order_url}}` → wait 2 days → last reminder.

**Win-back:** condition: inactive 90 days → email → wait 5 days → condition: opened (yes = tag `re-engaged`) → final email that says the list will be tidied.
