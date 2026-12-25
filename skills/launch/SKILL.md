---
name: launch
description: Pre-launch check for a site or app about to go public for the first time. Covers search and sharing metadata, missing pages, analytics, privacy, and legal gaps to flag. Use when the user is about to launch, go live, or publish.
---

# Launch

Run the app. Reading the code is not a launch check.

1. **Arrive as a brand-new person with nothing:** no account, no balance, no history, on a phone. Go from landing to finishing the main action using only what the pages offer. Trigger every refusal on the way, such as no money, a taken slot, or a wrong password, and see what the person is shown.
2. **Fill it up.** Add a few thousand realistic rows, open every list page, and count the queries each one makes. Use `speed` if one grows with the data.
3. Use `secure-build` on every route, `break-test` on the main action, and `ui-craft` on the main pages.
4. Then check what applies below.

## Works for visitors
- Clear main action on the first screen, on mobile too
- Useful 404 page, form errors, and a confirmation after submitting
- Working contact details, and business details where the law requires them

## Can be found and shared
- Unique title and description per page, share image, favicon
- `robots.txt` and `sitemap.xml`, with staging kept out of search
- Alt text on meaningful images, empty alt on decorative ones

## Can be operated
- Error tracking, analytics, spend alerts, a tested rollback, a restored backup

## Privacy and legal
You are not a lawyer. Flag these for the owner, and do not invent policy text that describes practices you have not confirmed.
- Privacy policy that matches the data the code really collects, including third-party scripts
- Only the data the product needs. Question every form field and tracker that has no use
- Clear consent on forms, with marketing opt-in separate and unticked
- Terms, and refund terms if money changes hands
- Consent before non-essential cookies, where the audience's law requires it
- A takedown process if users can upload content
- Rights to every image and font, and no fake reviews or unsupported claims
- Account deletion that covers backups. Encrypting each user's data with its own key and destroying that key is one approach, provided the keys are not in the same backups

## Report
List **Blocks launch**, **Fix this week**, and **Owner or lawyer decides**. Leave out items that already pass.
