---
name: email
description: "Writes email to people who already know the business: the newsletter, follow-ups after a signup, booking or quote, and notes to past customers, as drafts in the owner's Gmail or Klaviyo. Use for a newsletter, a follow-up sequence, or an email to customers or the list. Not for cold email (cold-email)."
---

# Email

These emails go to people who signed up, booked, asked for a quote or
bought. They go out from the owner's own account, never ours, and only to
people who agreed to hear from the business. Put a way to stop getting
them in every email.

## The emails

The goal is an email this reader opens, reads and acts on. Each one gives
them something they are glad to have and one thing to do, in the owner's
voice and on brand (`brand/voice.md`; the `writing` skill for the words).
Find what only this business could send them now. Use what is known to
raise opens and clicks, and choose the approach that fits this email;
look it up when unsure. Every email in a sequence has its own reason to
exist, and no two read alike.

- **Newsletter:** only when there is something new worth their time.
- **Follow-ups** start the moment the signup, booking or quote happens and
  stop when they buy, book or reply. Replies go to the owner's inbox;
  draft an answer to each.
- **Past customers:** the reminder they would want, or news worth their
  time.

## Files

`emails/YYYY-MM-DD-<slug>/email.md`: frontmatter `kind: newsletter |
follow-up | customers`, `audience` and `status`, then each email's
subject, preview line and body (a follow-up sequence lists when each one
goes). Facts only from `public/` and `brand/`. Review once
(the `tropes` skill), then show `email.md` as a deliverable
(`create-deliverables`, in the `work` skill).

## Drafts and sending

- **Klaviyo:** a newsletter goes in as a campaign, and a follow-up sequence
  as a flow, through the `klaviyo` connection. The owner sends or turns it
  on.
- **Gmail:** a note to a few customers goes as one draft each through the
  owner's `google` connection (`POST /gmail/v1/users/me/drafts`), sent only
  when the owner says.
- **Neither connected:** the files are the drafts. Say so, and the owner
  pastes them.
