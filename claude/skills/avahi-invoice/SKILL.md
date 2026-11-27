---
name: avahi-invoice
description: Prepare and email Marco's semi-monthly Avahi contractor invoice
  to accounts@avahi.ai. Use when the user says to send, prepare or create his
  invoice, or mentions invoices, Monica, accounts, "1st to 15th" or "16th to
  30th". Copies the latest docx in ~/Avahi/invoices, updates number and dates,
  exports to PDF with Word and emails it with Outlook.
---

# Avahi invoice

Invoices are semi-monthly: first half (1st-15th) and second half (16th-end of
month). Files live in `~/Avahi/invoices`. Recipient: `accounts@avahi.ai`
(the mail is addressed to "Monica").

## Rules

- Never send without the user's explicit "send" for this run. Default is a
  draft the user can read. A past approval does not carry over.
- Check for duplicates first: search Sent mail to accounts@avahi.ai (M365
  `outlook_email_search`, `recipient: accounts@avahi.ai`) and stop if that
  period was already sent. On 2026-11-26 the Nov 16-30 invoice had been sent
  minutes before a second request.
- Confirm the period with the user if it is not obvious. Past sends were 2-3
  days before the period end, so a period more than a week ahead is
  suspicious: ask.
- The M365 MCP mail tools cannot attach files. Use Outlook.app via
  AppleScript (`scripts/outlook_mail.applescript`).
- Never overwrite an existing invoice file (the script refuses).

## Steps

1. **Pick the template.** Newest regular invoice docx in the folder, not the
   performance bonus one (`ls -t ~/Avahi/invoices/*.docx`). Both naming
   styles work (`cardoso_Invoice nov26_2.docx`, `cardoso_Invoice_nov_1.docx`).
2. **Create the docx** (always `-I`, per the global untrusted-file rule):

   ```
   python3 -I ~/.claude/skills/avahi-invoice/scripts/make_invoice.py \
     --template "<template.docx>" --year 2026 --month 12 --half first \
     --out-dir ~/Avahi/invoices
   ```

   It sets `Invoice #MMDDYY` (end date), `Date: MM-DD-YYYY` (end date) and
   `Service date <Month> <d>th to <Month> <d>th, <year>`, saves it as
   `cardoso_Invoice <mon><yy>_<1|2>.docx` and prints the subject and body.
   The amount ($2375.00 per half) is left as in the template. If the user's
   rate changed, say so and edit it.
3. **Convert to PDF** with Word (LibreOffice is not installed):

   ```
   osascript ~/.claude/skills/avahi-invoice/scripts/export_pdf.applescript \
     "/abs/in.docx" "/abs/in.pdf"
   ```

   The first run per folder shows Word's "Grant File Access" dialog: select
   the folder, click Grant Access. Check the PDF exists and is non-trivial in
   size (about 30 KB). Tell the user to glance at it.
4. **Email** in draft mode first:

   ```
   osascript ~/.claude/skills/avahi-invoice/scripts/outlook_mail.applescript \
     "/abs/in.pdf" "<subject>" "<body>" draft
   ```

   Only after the user approves, run it with `send`. Afterwards verify with
   `outlook_email_search` that it is in Sent with the attachment.

## Email text (copied from sent mail, 2026-11-12 and 2026-11-26)

Subject, first half (sent 2026-11-12): `Invoice November 1st to 15th`

Subject, second half (sent 2026-11-26): `Invoice November 16 to 30 2026`

Body (the script prints it with the right dates):

```
Dear Monica,
Please find attached the invoice corresponding to November 16th to November 30th, 2026
Best regards,
```

Then the Avahi HTML signature: Marco Antonio Cardoso, Data Scientist Team
Lead, marco.cardoso@avahi.ai, www.avahi.ai, LinkedIn, "Your Cloud and AI
Partner. Built around your business outcomes.", GET IN TOUCH button. If
Outlook does not add the signature itself, append the plain-text lines
(name, title, email, www.avahi.ai) and tell the user.

Performance bonus invoices use a different subject and body (sent
2026-09-17), subject `Performance Bonus Invoice`:

```
Dear Monica,
Please find attached the invoice for my performance bonus of August 28th, 2026.

Best regards
Marco Cardoso
```

The bonus docx (`cardoso_performance_bonus_aug_2026.docx`) has `INVOICE #`,
`DATE:` and a "Performance Bonus" line at $3,000.00. `make_invoice.py` does
not handle it (no Service date line): edit the number and date by hand, same
MMDDYY and MM-DD-YYYY format.

## Known quirks

- The 2026-11-26 invoice docx said "November 15th to November 30th" while the
  email said 16th. The script uses 16th for second halves.
- Subject styles differ between months. Keep the two above unless the user
  asks otherwise.
- The script's file name uses a three-letter month (`mar26`); older files use
  `march26`. Harmless.
