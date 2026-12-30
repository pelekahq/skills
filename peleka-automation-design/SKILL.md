---
name: peleka-automation-design
description: Designs and builds Peleka automations that fit the business: welcome series, abandoned cart, post-purchase, payment reminders, win-back, birthdays, renewals, event and donor follow-ups. Checks for overlap with existing automations before building. Use when the user asks to set up, plan, map, fix or improve an automation, flow, sequence, drip or lifecycle emails in Peleka.
---

# Designing Peleka automations

A working automation isn't the goal; one that sends the right email at the right moment without doubling up on other flows is.

## Workflow

```
- [ ] 1. Read what exists
- [ ] 2. Find the gap
- [ ] 3. Map the flow in words
- [ ] 4. Build it switched off
- [ ] 5. Show it, then wait for the owner's yes to turn it on
```

**1. Read what exists.** `Peleka:peleka_list_automations`, then `Peleka:peleka_get_automation` for each that is on. Note triggers, waits and who each one reaches. Check `Peleka:peleka_get_workspace_context` for the business type and whether a store is connected.

**2. Find the gap.** Use the maps in [lifecycle-maps.md](lifecycle-maps.md). Never build a second flow on the same trigger as an active one without saying so; contacts would get both.

**3. Map it in words** for the user: trigger, each wait, each email's job in one line, conditions, and how someone leaves the flow.

**4. Build it** with `Peleka:peleka_build_automation`. It's created switched off. Write each email with the peleka-email-writing skill if it's available.

**5. Turning on** needs `Peleka:peleka_preview_automation_activation` (shows who it would reach and returns a token), the user's clear yes, then `Peleka:peleka_activate_automation` with that token.

## Building blocks

**Triggers:** New subscriber joined · Made a purchase · Abandoned cart · Order not paid yet (store only) · Tag added/removed · Added to/removed from segment · Form submitted · Answers a survey · Birthday · Anniversary · Date field match · Preference updated · Custom event (for example from Stripe or the API).

**Steps:** Send email · Time delay (minutes, hours or days; at most 7 days per step, chain steps for longer) · Condition (opened/clicked previous email, clicked a link, made a purchase, has tag, in segment, open rate above, inactive for N days, custom field) · A/B split · Add/remove tag.

## Rules that change the design

- **Re-enrollment defaults to never.** A contact goes through a flow once unless the setting is changed. Date triggers repeat every year regardless.
- **One date trigger per automation.** For "a week before and on the day", start at the earliest offset and add a 7-day wait.
- **Frequency limit:** flows started by a connected AI app or API key skip contacts who already got 2 marketing emails in 7 days (the owner can change this in Assistant → Guardrails). Order and cart emails don't count toward it. Plan cadence so important emails aren't skipped.
- **Stop when the goal is met:** after a cart or payment email, add a "Made a purchase" condition so buyers leave. Unpaid-order flows stop by themselves once the order is paid.
- **Unsubscribed or suppressed contacts are skipped** at each email step automatically.
- **Test waits are real waits.** If the user wants to test quickly, say clearly that short test waits must be changed back to days before going live.

## Words

Use Peleka's own names: "automation" for a flow, "broadcast" for a one-off send.
