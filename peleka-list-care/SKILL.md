---
name: peleka-list-care
description: Keeps a Peleka audience healthy and consented: adding or updating contacts with the right status and consent, tags and segments, suppressions, unsubscribes, re-engaging or archiving quiet contacts, and privacy requests. Use when the user asks to add one or a few contacts, or to clean, tag, segment, archive or unsubscribe contacts (importing a file of contacts belongs to the migration skill), asks about consent, GDPR, opt-in, suppression lists, or why someone isn't getting emails.
---

# Caring for a Peleka list

Every Peleka rule about contacts protects the same thing: emails go only to people who asked for them. Follow the rules below exactly, and say "this is general guidance, not legal advice" when the user asks a legal question.

## Contact statuses

| Status | Gets marketing emails | Counts toward the plan |
|---|---|---|
| subscribed | yes | yes |
| transactional (customer, no marketing consent) | no, only account and order emails | no |
| unsubscribed | no | no |
| bounced, complained, cleaned | no, ever | no |
| archived | no | no |

Look one up with `Peleka:peleka_get_contact` and `Peleka:peleka_get_contact_events`. Never put an email address in a link or a URL.

## Adding contacts

- **One or a few:** `Peleka:peleka_upsert_contact`. Set consent to true **only** if the person agreed to marketing emails (a signup, a ticked box, a clear yes). Without consent they're added as transactional. Never set consent true to "make sure they get the email". If you don't know whether they agreed, ask the user: the tool refuses a new contact without an answer. Put where they agreed in `consentText`.
- **A file of contacts:** don't loop through it one by one. Send the user to Audience → Import, which checks typos, records each person's consent, and asks where the list came from.
- **Bought, rented or scraped lists aren't allowed.** If the user describes one, say so plainly and don't add them.
- An existing contact's status never changes from an upsert, except a transactional contact who now gives consent becomes subscribed.

## Organizing

- **Tags** mark facts (`vip`, `volunteer`, `webinar-2026`): `Peleka:peleka_add_tag`, `Peleka:peleka_bulk_tag_contacts`.
- **Segments** are rules that update themselves (opened in 30 days, spent over a set amount): `Peleka:peleka_create_segment`; check the size first with `Peleka:peleka_estimate_segment_size`.
- Prefer one audience with tags over many separate lists.

## Quiet contacts

Sending to people who stopped opening hurts delivery for everyone else on the list.

1. Find and count them. Build a segment with `Peleka:peleka_create_segment`: `days_since_last_open` gt 120 OR `email_opened` 'false', AND `subscribedAt` before 120 days (so new contacts who haven't been emailed yet aren't caught). Check the count with `Peleka:peleka_estimate_segment_size` first. If the account has sent too few emails to judge, say so instead.
2. Offer one re-engagement email or a short automation first.
3. Archive those who still don't respond. Archiving is done by the owner (Analytics → Deliverability, or the audience list). Always show the count and get a clear yes before suggesting the owner archives.

## Suppressions and opt-outs

- `Peleka:peleka_list_suppressed_emails` shows blocked addresses. Addresses that complained can't be unblocked by anyone.
- Unsubscribing a contact on request is fine with the user's yes. Never re-subscribe someone who unsubscribed; they must sign up again themselves.

## Privacy requests

Data export (access request) and Erase all data (right to be forgotten) are on the contact's page in the dashboard, for the owner to run. Erasing is permanent and blocks the address for good. Explain both; don't attempt them.
