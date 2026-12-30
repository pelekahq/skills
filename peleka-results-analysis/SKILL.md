---
name: peleka-results-analysis
description: Reads Peleka email results honestly and turns them into decisions: broadcast reports, automation performance, A/B tests, form signups, store revenue and weekly or monthly summaries. Use when the user asks how their emails, broadcasts, automations, forms or subject lines are doing, what's working, why numbers changed, or for a report.
---

# Reading Peleka results

Small lists produce dramatic-looking percentages from tiny numbers. The job is to say what the numbers can support, and no more.

## Where the numbers come from

| Question | Tool |
|---|---|
| Overall trend for a period | `Peleka:peleka_get_analytics_overview` |
| One broadcast in detail | `Peleka:peleka_get_broadcast_stats` |
| Compare many broadcasts | `Peleka:peleka_list_broadcasts` (counts and `openRatePct` per broadcast) |
| Automations | `Peleka:peleka_list_automations`, then `Peleka:peleka_get_automation` |
| Forms | `Peleka:peleka_get_form_analytics` |
| Sending health | `Peleka:peleka_get_send_readiness` (`last7Days` per domain) |

Broadcast numbers never include automation emails. Report automations separately.

## Rules for every answer

1. **Counts before percentages.** Write "6 of 9 opened (67%)", never "67% open rate" on its own.
2. **Too little data is an answer.** Under about 100 delivered emails, or under 10 clicks, say the result can't be judged yet and what would settle it (for example "two more sends to the same group"). `last7Days.enoughData` is false under 100 sends.
3. **Clicks beat opens.** Apple Mail opens emails automatically for many people, so open rates run high. Base decisions on clicks and click-to-open rate (clicks ÷ unique opens). Peleka already leaves out clicks from security scanners.
4. **Compare with this account, not the industry.** Use the sender's own last 5 to 10 broadcasts as the baseline. Don't quote "industry average" or "normal" rates.
5. **Don't estimate.** If a number isn't in the tool results, say it isn't available. Never fill gaps with guesses.
6. **Say when numbers are final.** Delivery results settle over about 14 hours after a send. Results for a send from today can still move.
7. **Money stays in its currency.** Never add amounts in different currencies together. Revenue counts paid orders within 5 days of an open or 30 days of a click, credited to the last email opened or clicked.

## A/B tests

Peleka picks the subject-line winner by opens (clicks break ties). Before calling a winner meaningful, check both variants had at least about 100 deliveries and the gap is more than a few points. Otherwise say "no clear winner; the difference could be chance".

## Report shape

```
What happened: [2-3 sentences with counts]
What stands out: [1-3 points, each with its number]
What to try next: [1-2 specific actions]
What we can't tell yet: [only if something lacked data]
```

Keep it under 200 words unless asked for more: count them, and cut before answering. Read-only: analysis never changes anything in Peleka.

See [examples.md](examples.md) for worked answers.
