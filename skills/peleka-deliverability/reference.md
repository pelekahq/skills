# Deliverability reference

## Contents
- Domain setup
- Verification states
- Warmup tracks
- Why an email didn't arrive
- Situations and answers

## Domain setup

Senders must use a domain they've verified in Peleka. Free-mail addresses (`@gmail.com`, `@yahoo.com` and similar) can't be senders: they fail their own DMARC when sent through any platform.

Three records are needed (Settings → Domains shows the exact values, including the DKIM selector; copy from there):

| Type | Host | Purpose |
|---|---|---|
| CNAME | `<selector>._domainkey.<domain>` | DKIM signing |
| CNAME | `plesp.<domain>` → `mailfrom.peleka.io` | Custom MAIL FROM (bounce) domain, covers SPF |
| TXT | `_dmarc.<domain>` | DMARC policy |

DMARC isn't required to verify but should be added. Registrars with Domain Connect get a one-click button; on Cloudflare, manual records are more reliable.

## Verification states

- **Pending:** Peleka checks DNS every 10 minutes for up to 72 hours. Up to 48 hours is normal.
- **Verified:** ready.
- **Failed:** names the missing records. Fix them and press Retry.
- **Held for review:** a risk check is still running; usually cleared within one business day. Longer: support@peleka.io.

## Warmup tracks

| Owner's answer when adding the domain | Daily limit | Full volume |
|---|---|---|
| Yes, regularly (checked: domain a year old plus an existing email setup in DNS) | none | at once |
| Occasionally | 2,000, then 10,000 | about 8 days |
| Brand-new sending domain | 500, then 2,000, then 5,000 | about 15 days |

The limit rises with sending, not just days: each step needs about a quarter of its limit sent with healthy rates. Emails over the day's limit go out the next day automatically.

## Why an email didn't arrive

| Reason in the report | Action |
|---|---|
| Mailbox full | None. Peleka stops after 7 full-mailbox emails in a row (15 for people who usually open) |
| Couldn't be delivered (temporary) | None |
| Held back by Gmail | None; not about these addresses |
| Address doesn't exist | Peleka stops sending. Update the contact if a new address is known |
| Typo in the address | Fix it; the report suggests the likely address |
| Marked as spam | Peleka stops sending |
| Not sent | Use Retry on the broadcast (only people who missed it get it) |

## Situations and answers

**"My emails go to spam."** Check readiness first. If rates are healthy and DNS is verified, the usual causes are: sending to people who didn't expect it, a From name readers don't recognize, long gaps between sends, or image-only emails. Suggest one change at a time and a test to the user's own Gmail and Outlook.

**"Why is my send stuck / partly sent?"** Probably the daily warmup limit: the rest goes tomorrow. Show today's limit and remaining from readiness.

**"Many bounces after an import."** Old or mistyped addresses. Ask where the list came from and when it was last emailed. Suggest emailing recent openers first; don't resend to the bounced addresses.
