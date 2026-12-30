---
name: peleka-email-writing
description: Writes and builds marketing emails in Peleka (broadcasts, automation emails, templates) that match the sender's brand and render correctly. Use whenever the user asks to write, draft, design, rewrite or improve any email meant for their contacts or customers (thank-you, newsletter, announcement, offer, update, welcome, invitation), even if they don't mention Peleka, or to turn notes into a broadcast. Build it as a Peleka draft rather than only writing it in the chat.
---

# Writing emails in Peleka

The Peleka connector's tools build real drafts. This skill is about doing it well: on-brand, readable on phones, and with nothing broken when it reaches real people.

## Workflow

Copy this checklist and work through it:

```
- [ ] 1. Read the brand and history
- [ ] 2. Agree the brief
- [ ] 3. Pick how to build it
- [ ] 4. Write it
- [ ] 5. Check it against the rules below
- [ ] 6. Show the real preview
- [ ] 7. Stop: the owner decides on sending
```

**1. Read first.** Call `Peleka:peleka_get_workspace_context` (brand name, colors, logo, industry, footer address, recent subject lines) and `Peleka:peleka_list_senders` (verified From addresses). Read 2 or 3 recent broadcasts with `Peleka:peleka_get_broadcast` to learn how this sender writes: greeting, length, sign-off, how they talk about offers. If a store is connected and the email mentions products, get real names, prices and links from `Peleka:peleka_search_products`. Never invent a product, price, date or discount.

**2. Draft first, ask second.** A draft sends nothing, so when the request gives enough to write a good email (a thank-you, an update, a note), write it now and list your assumptions under the preview. Ask before writing only for facts you can't invent: product details, prices, dates, the link the button goes to. Don't ask about things you can read.

**3. Pick how to build it:**

| Need | Use |
|---|---|
| A designed email fast | `Peleka:peleka_list_email_templates`, then `Peleka:peleka_create_broadcast_from_template` |
| Designed pieces (hero, offer card, testimonials, footer) | `Peleka:peleka_list_layouts`, then `Peleka:peleka_insert_layout`. A `locked` section changes only through `Peleka:peleka_update_broadcast_slots` |
| A plain, personal email (founders, nonprofits, creators) | `Peleka:peleka_create_broadcast` with `bodyText`, plus `buttonText`/`buttonUrl` |
| The user wants to compare tones | `Peleka:peleka_create_email_session` (up to 3 variants: bold, warm, minimal) |
| Change an existing draft (a headline, a button, a photo, a new section) | `Peleka:peleka_get_broadcast` for the block ids, then `Peleka:peleka_edit_broadcast_blocks`. It keeps the rest of the email, so templates and sections keep their design. Art blocks (type `canvas`) change through `artElement`. Never rebuild a designed email with `Peleka:peleka_update_broadcast` to change one part |

Plain emails often do better for small senders than heavy designs. Choose design only when the content is visual (products, events, photos).

**4. Write.** See [writing.md](writing.md) for subject lines, preview text, structure and examples.

**5. Check every rule below before saving.**

**6. Show the real preview.** Call `Peleka:peleka_get_broadcast_preview_html` and show the returned HTML unchanged (for example as an artifact). Don't retype it into your own layout: that hides real rendering problems.

**7. Stop.** Creating a draft never sends anything. Offer a test with `Peleka:peleka_test_send_broadcast` to the user's own address. Sending or scheduling to the list needs the user's clear yes, after `Peleka:peleka_preview_broadcast_action` has shown them the audience size.

## Rules Peleka enforces or depends on

- **Footer and unsubscribe are added for you.** Don't write your own unsubscribe line or postal address into the body. The footer uses the workspace's address.
- **At most 1 em dash and 1 exclamation mark** across the subject and body together. The tools reject more. Use commas, colons or full stops.
- **Merge tags:** `{{first_name}}`, `{{last_name}}`, `{{email}}`, `{{company}}`, `{{workspace_name}}`, `{{subscribed_at}}`. Always give names a fallback: `{{first_name | default:"there"}}`. An unknown tag shows up as literal text, so spell them exactly.
- **Store-only tags:** `{{cart_url}}` works only in abandoned-cart flows and `{{order_url}}` only in unpaid-order flows.
- **Calls to action are buttons** (`buttonText` + `buttonUrl`), not styled links. Peleka removes color, underline and size from links inside text, so they all show in the email's link style. If the user asks for a colored or styled text link, tell them this and offer a button (it can be any color) or a plain link instead. Don't promise a style Peleka will remove.
- **Codes go in the highlight box:** put `{{highlight}}` in `bodyText` where the box belongs and the code in `highlightText`. Never make a code a button.
- **Every link is real.** No `example.com`, `#`, or "link here" placeholders. If you don't know the URL, ask.
- **Images:** use files from `Peleka:peleka_list_assets` or add one with `Peleka:peleka_upload_asset`. Describe each image for people who can't see it. Never use photos showing other companies' brands.
- **Phones first.** Most readers are on a phone. Columns stack on phones unless told not to. Keep paragraphs to 1 to 3 sentences.

## Words

Write in the sender's voice, not Peleka's. When talking to the user about the product, use Peleka's own names: "broadcast", "automation", "contact". In examples, say "nonprofits" and never name a religious group.
