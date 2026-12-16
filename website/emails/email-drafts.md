# Email drafts for the bookshop

(done by Claude Duet acting as Comms & Brand Lead, 16 Dec 2026)

Drafts only. Nothing here has been sent, and nothing will be sent until Mr P sets up the shop accounts and approves each text. Placeholders in [square brackets] are filled by the shop system or by the person replying.

## 1. Thank-you note after an e-book order

Payhip sends its own receipt with the download link. This text goes in the "message to buyers" box for each e-book (Payhip setting, set by Mr P when he opens the account).

> Thank you for buying [book title].
>
> Your download link is in this email. It works for a limited number of downloads and for a limited time, so save the file somewhere safe. If the link stops working before you have the book, reply to this email and we will send a new one.
>
> The book is a fixed-layout EPUB. It opens in Apple Books, Google Play Books and most reading apps on phones and tablets.
>
> Acacia Lantern Publishing

## 2. Reply to a group-price request (schools, churches, bookshops)

Sent by a person, from the company address, after reading the request.

> Subject: Your group price for [book titles]
>
> Hello [name],
>
> Thank you for asking about [number] copies of [book titles] for [organisation].
>
> Printed copies: [price per copy] each, [delivery or collection details], ready in about [time].
> Classroom or church use of the e-book: [price and what it covers].
>
> This price holds until [date]. If you would like to go ahead, reply to this email and we will send an invoice. We do not take payment details by email.
>
> [first name]
> Acacia Lantern Publishing

## 3. Notice the website sends us when a group-price form arrives

Already built into the form code (site/workers/quote/src/handler.js). It goes only to our own address, as plain text, and contains what the visitor typed. It is not sent to the visitor.

## 4. Automatic reply to the visitor

Not built. Sending an automatic email to any address typed into a form can be abused to send mail to strangers. The thank-you page (/bulk/sent/) tells the visitor we will reply by email instead.

## Checks

- No awards, reviews, sales numbers or testimonials.
- No claim of "handmade" or "100% human-made".
- No request for card, bank or ID details by email.
