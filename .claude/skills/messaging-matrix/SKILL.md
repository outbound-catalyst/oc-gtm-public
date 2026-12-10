---
name: messaging-matrix
description: Build a messaging matrix (segment by persona) from the best-customer evidence: the job they hire you for, the angle, and the proof. Use when the user asks for messaging, value props per segment, or copy at scale.
---

# Messaging matrix

Same product, a different job in each segment. Build the matrix once, and every email, ad and call script pulls from the same row.

## Inputs

- `out/best-customers.md` (from `best-customers`): pains, impact, triggers and roles per segment.
- Ask for proof points the user is allowed to use: named results, numbers, customer names. Never invent proof.

## Build

One row per segment and persona, with these columns:

| Column | What goes in |
|---|---|
| Segment | From the Tier 1 rules |
| Persona | Champion or economic buyer role from the evidence |
| Job to be done | What they hire you for, in their words if the data has them |
| Trigger | The event that makes it urgent now |
| Angle | What the message leads with |
| Proof | A result from a similar customer. Blank if none allowed. |
| Ask | One easy thing to reply to. No "15 minutes of your time". |

Mark any cell not backed by the data as `assumption`.

## Output

Write `out/messaging-matrix.md`. If asked, draft one short first email per row:

- under 80 words, in plain language
- greeting in the recipient's language, body in the language the user chooses
- the ask comes first, the proof comes from the same segment
- no em dashes, no time-asking CTA

Drafts only. Sending stays with a person.
