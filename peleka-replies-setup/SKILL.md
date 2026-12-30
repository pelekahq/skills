---
name: peleka-replies-setup
description: Sets up and runs replies in Peleka: turning a website, FAQ, policies or past answers into Knowledge entries, choosing the hand-off list, and answering contacts' replies through the connector only when Knowledge covers them. Use when the user asks about replies, Knowledge, auto-replies, answering customers, the hand-off list, or letting an AI app answer replies in Peleka, and whenever a customer or contact has written back: questions, complaints, refund or money-back requests, angry messages, unsubscribe requests.
---

# Replies and Knowledge in Peleka

When contacts reply to an email, the reply comes into Peleka (Replies). Answers can come from the team, from Peleka's assistant, or from a connected AI app. Both AI options answer only from Knowledge, so good Knowledge decides everything.

## Part 1: Build Knowledge

Knowledge lives in Replies → Knowledge. The connector can read it (`Peleka:peleka_get_knowledge`) but not write it, so draft entries for the owner to paste in.

What Knowledge holds:
- **Questions and answers:** one question, one complete answer.
- **Pages** (up to 25 web pages, re-read weekly) and **files** (up to 25 PDFs or Word files, text only).
- **Brand voice** and **words to avoid**.
- **Discount limit:** the most any AI answer may offer. Empty means Peleka's assistant offers none.
- **Hand-off topics:** subjects always passed to a person.

How to draft entries:
1. Ask for the sources: website pages (shipping, returns, FAQ, about), policies, and 10 to 20 real questions customers asked before.
2. Write one entry per question, in the words customers use: "When will my order arrive?" not "Shipping policy".
3. Answers state facts only from the sources: times, prices, conditions. If a source doesn't say, leave it out and list it as a gap for the owner.
4. Keep each answer under 80 words, in the brand's voice.
5. Suggest hand-off topics for anything that needs judgment (wholesale, press, custom orders, damaged items). Refunds, legal threats and complaints are always handed off whatever the list says.

Turning on automatic answers needs at least one Knowledge entry and a confirmed hand-off list.

## Part 2: Answer replies (connected AI apps)

This works only when Replies → Knowledge → "Who answers replies" is set to "Your connected AI" (it needs at least one Knowledge entry and a confirmed hand-off list). Otherwise the tools can read replies but not answer: say so, and tell the owner exactly where to switch it.

For each waiting reply (`Peleka:peleka_list_replies`):
1. Read the whole thread: `Peleka:peleka_get_reply_thread`.
2. If Knowledge clearly answers it, reply with `Peleka:peleka_answer_reply`: short, friendly, in the contact's language.
3. Otherwise hand it off with `Peleka:peleka_hand_off_reply` and a one-line reason.
4. If no answer is needed ("thanks!"), use `Peleka:peleka_mark_reply_done`.

Peleka checks every answer: amounts, percentages, links and codes must appear in Knowledge or store data, or the answer is refused. Never promise a refund, a person calling back, or anything Knowledge doesn't say.

Unanswered replies go to the owner after the wait set in Knowledge (default 4 hours), so check more often than that.

## Opt-outs

If someone asks to stop emails, hand it off with the reason "asks to unsubscribe". The owner confirms with one click. If they ask for fewer emails or only some topics, hand off too; never decide it alone.
