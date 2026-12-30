# Moving from Mailchimp

## Export

In Mailchimp: Audience → All contacts → Export Audience → Export as CSV. It produces a .zip with one CSV per status:

| File name starts with | Import it? | How |
|---|---|---|
| `subscribed` | Yes | Normal import, consent ticked |
| `unsubscribed` | Yes | "Who's in this file?" = People who unsubscribed |
| `cleaned` | Yes | "Who's in this file?" = Addresses that bounced (cleaned) |
| `nonsubscribed` | No | Never opted in to marketing |

Export each Mailchimp audience separately and tag each import with that audience's name.

## Columns

Peleka matches Email Address, First Name, Last Name, Phone Number, TIMEZONE and TAGS automatically.

Birthdays: Mailchimp stores month and day (`03/15`). Before importing, create a Month & day custom field called Birthday under Audience → Fields, then map the Birthday column to it, and use a Date field match automation for birthday emails.

## Merge tags

| Mailchimp | Peleka |
|---|---|
| `*|FNAME|*` | `{{first_name}}` |
| `*|LNAME|*` | `{{last_name}}` |
| `*|EMAIL|*` | `{{email}}` |
| `*|UNSUB|*` | not needed: Peleka adds the unsubscribe link |

Add fallbacks: `{{first_name | default:"there"}}`.

## Differences to mention

- One audience organized with tags and segments, instead of separate audiences.
- Every feature on every plan.
- Two ways to pay: a monthly plan by list size, or pay-as-you-go per email.
