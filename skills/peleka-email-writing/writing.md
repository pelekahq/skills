# Writing the email

## Contents
- Subject line
- Preview text
- Structure
- Offers
- Changelogs and product updates
- Examples

## Subject line
- Aim for under 50 characters, so it isn't cut off on phones.
- Say what's inside, specifically: "Your spring order ships Monday" beats "Big news!"
- Don't reuse a subject from the last several broadcasts (`peleka_get_workspace_context` lists them).
- No fake "Re:" or "Fwd:", no ALL CAPS, no "Free!!!".
- A first name in the subject is optional; it needs a fallback.

## Preview text
- 40 to 90 characters. It adds to the subject; it never repeats it.
- If you leave it empty, inboxes show the first line of the body, which is often "View in browser" or a greeting. Always set it.

## Structure
1. One opening line that says why this email, now.
2. The useful part: what's new, what it means for the reader.
3. One main call to action, as a button. A second, quieter link is fine; three competing buttons are not.
4. A short sign-off in the sender's voice (a person's name if they usually sign).

Keep most emails under 200 words. Newsletters can be longer if each section has a clear heading.

## Offers
- State the offer, the end date and any conditions in plain words.
- Check the discount limit before offering one: broadcasts started by a connected AI app may offer at most what Assistant → Guardrails allows (20% if it's empty). Peleka refuses to send over the limit.
- Real urgency only. If there's no end date, don't invent one.

## Changelogs and product updates
What shipped comes from outside Peleka: release notes, an issue tracker, a changelog page or the user's own notes. Read it from there (another connector, a page, or what the user pastes). Peleka has no record of what changed in someone's product.
- Keep only what customers will notice. Leave out internal work, refactors and dependency updates. For security fixes, say "Fixed a problem with…" and nothing that explains how to misuse it.
- Write each item as what the reader can now do, in one or two plain sentences: "You can now export contacts as a CSV" beats "Added CSV export endpoint".
- Group items under **New**, **Improved** and **Fixed**, and leave out a group with nothing in it. Lead with the item most readers will care about.
- One link per item, to where they'd use it or read more. Use the real link from the source; if there isn't one, leave it out rather than guessing.
- Never add a feature, date, number or plan name that isn't in the source. If an item is unclear, list it for the user instead of writing it up.
- Nothing customer-facing shipped: say so and don't write an email. A thin changelog teaches people to skip the next one.
- Start from a Product Update template (`peleka_list_email_templates`) or the user's last changelog, so each week looks the same.
- Subject: the main change, not "Weekly update #12". Example: `You can now schedule by time zone`.
- It goes out as a draft and a test send. Send or schedule it only when the user says so.

## Examples

**Brief:** small coffee roaster, new single-origin bean, 30 subscribers last opened about weekly.

Subject: `New in: Huila, Colombia`
Preview: `Sweet, bright and roasted on Tuesday. 40 bags this round.`
Body:
```
Hi {{first_name | default:"there"}},

Our newest coffee comes from a small farm in Huila. It tastes of red apple and brown sugar, and it's lovely as a pour-over.

We roasted 40 bags on Tuesday. When they're gone, they're gone until next season.
```
Button: `Get a bag` → the product link from `peleka_search_products`.
Sign-off: `Maria, at the roastery`

**Brief:** nonprofit, volunteer day, needs sign-ups by Friday.

Subject: `Can you help on Saturday the 14th?`
Preview: `Two hours at the community garden. Sign up by Friday.`
Button: `Sign up to help` → their real sign-up form link (ask if unknown).

**Brief:** software tool, weekly changelog; from the release notes: time-zone scheduling, faster contact search, a fixed CSV export bug, a database upgrade.

Subject: `You can now schedule by time zone`
Preview: `Plus faster contact search and a fix for CSV exports.`
Body:
```
Hi {{first_name | default:"there"}},

Here's what changed this week.

New
You can now send a broadcast at 9am in each contact's own time zone. [How it works]

Improved
Searching contacts is about twice as fast on large lists.

Fixed
CSV exports no longer drop the last row.
```
The database upgrade is left out: customers won't notice it. "About twice as fast" is used only because the release notes say so.
