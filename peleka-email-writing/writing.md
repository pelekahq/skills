# Writing the email

## Contents
- Subject line
- Preview text
- Structure
- Offers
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
