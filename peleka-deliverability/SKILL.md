---
name: peleka-deliverability
description: Diagnoses and fixes Peleka email delivery problems: domain setup and DNS records, warmup and daily limits, bounces, spam complaints, paused sends, emails going to spam, and "is my delivery rate good". Use when the user mentions deliverability, spam folder, bounces, complaints, warmup, sending limits, DNS, SPF, DKIM, DMARC, a paused or failed broadcast, or a domain held for review.
---

# Peleka deliverability

Wrong advice here costs the sender their reputation. State Peleka's actual rules, separate what the data shows from what you suspect, and give the next concrete step.

## Start with the data

1. `Peleka:peleka_get_send_readiness`: each domain's status, warmup step, today's limit and what's left, and `last7Days` bounce, hard-bounce and complaint rates.
2. For one broadcast: `Peleka:peleka_get_broadcast_stats` and `Peleka:peleka_get_broadcast` (status, `failureReason`, `autoPauseReason`).
3. For the account trend: `Peleka:peleka_get_analytics_overview`.

Then match the situation in [reference.md](reference.md) and answer with: what happened, why, what to do now, what to do to prevent it.

If the data doesn't show the problem the user describes (no paused broadcast, nothing over the limit), still explain how Peleka handles that situation, then ask which broadcast they mean. For example: a paused send resumes only after Peleka's team reviews it (support@peleka.io); emails over a warmup day's limit go out the next day by themselves, and the limit rises as healthy sending continues.

## The thresholds

| Signal | What Peleka does |
|---|---|
| Hard bounces over 3% of a send (warmup), or complaint rate over 0.3% | Warmup pauses; a Peleka admin reviews before sending resumes |
| Bounce rate over 5% | Warmup pauses and can drop to a slower track |
| After warmup: over 5% of a day's emails (once about 300 have gone) or 3% of a week's bounce as non-existent | Sending pauses at once, even mid-broadcast; unsent emails aren't charged |
| 30 days without sending | The domain warms up again on the 2,000/day track for about a week |

A paused domain is resumed by Peleka's team, not by the customer. Tell the user to email support@peleka.io with the domain name. Never suggest ways around a pause.

## Habits to recommend

- Only email people who asked to hear from the sender. Bought, rented or scraped lists are not allowed in Peleka.
- On a new domain, send first to people who opened recently, then widen.
- Keep one-click unsubscribe on (Settings → Compliance).
- Every few months, archive contacts who stopped opening (Analytics → Deliverability).
- Use "Resend to non-openers" only for the best content.

## Don't

- Don't call "Held back by Gmail" or "Mailbox full" a list problem. These are temporary and need no action.
- Don't blame the sender for limits shared across many senders.
- Don't quote "normal" industry rates. Look at the reasons: "Address doesn't exist" and "Marked as spam" are the ones that say something about the list.
- Don't promise inbox placement. No one can.
