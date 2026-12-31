---
name: peleka-migration
description: "Plans and guides a move to Peleka from another email platform such as Mailchimp, Klaviyo, MailerLite, Kit, Brevo or Constant Contact: exporting contacts and opt-outs, importing with consent, merge tag changes, domain setup, rebuilding forms and automations, and switching over without double emails. Use when the user mentions moving, switching or migrating to Peleka, or wants to import or upload a file of contacts (CSV, spreadsheet, export) from anywhere."
---

# Moving to Peleka

A good move keeps three things intact: who agreed to emails, who opted out, and the sender's reputation. Work through the plan in order and confirm each step before the next.

**Just a file of contacts, not a platform move?** Skip to step 3: ask where the people came from and whether they agreed to marketing emails, then send the user to Audience → Import. Don't add them one by one through the connector.

## The plan

```
- [ ] 1. Inventory the old account
- [ ] 2. Export subscribers and opt-outs separately
- [ ] 3. Import into Peleka (owner does it in the dashboard)
- [ ] 4. Add and verify the sending domain
- [ ] 5. Rebuild forms, automations and templates
- [ ] 6. Test, then switch over
```

**1. Inventory.** Ask how many contacts and lists or audiences, which automations run, which signup forms are live, whether a store is connected, and the date of the last send. Peleka's team helps plan bigger moves for free: support@peleka.io.

**2. Export.** Every platform separates subscribed people from opted-out ones. Export them as separate files. For Mailchimp, see [mailchimp.md](mailchimp.md). For other platforms, look for a contacts or audience export and a separate unsubscribed or suppressed export; don't guess menu names, tell the user to search the old platform's help for "export contacts" if unsure.

**3. Import** happens in Audience → Import (not through the connector), because it records consent and checks addresses:
- Subscribed file: normal import; "Where did these contacts come from?" = another email platform; tick Confirm subscriber consent.
- Opt-out files: "Who's in this file?" = People who unsubscribed, or Addresses that bounced (cleaned). Importing these stops an old spreadsheet re-adding them later. Opted-out contacts don't count toward the plan.
- Several lists: one import each, with a tag per list.
- Customers who never agreed to marketing: don't import them as subscribers. If a store is connected, Peleka brings in customers and their checkout consent by itself.

**4. Domain.** Settings → Domains. If they sent regularly from that domain, answer "Yes, regularly": Peleka checks the domain's DNS for an existing email setup and may skip warmup. Keep the old platform's DNS records until Peleka shows Verified.

**5. Rebuild.** Forms, automations and templates don't transfer. Rebuild the automations that matter most first (welcome, cart, the ones that earn money), using the peleka-automation-design skill if available. Rewrite merge tags into Peleka's form: `{{first_name}}`, `{{last_name}}`, with fallbacks like `{{first_name | default:"there"}}`.

**6. Switch over.** Always end the plan with this step, naming the old platform. Send a test to the user's own address, then the first broadcast to recent openers. Only then turn off the old platform's forms and automations, so nobody gets two emails or signs up in the wrong place.

## Don't

- Don't import an opt-out file the normal way: those people would become subscribers.
- Don't add contacts one by one through the connector to get around the import.
- Don't promise that numbers (open rates, revenue) will match the old platform; tracking differs.
