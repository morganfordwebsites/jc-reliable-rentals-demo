# JC Reliable Rentals — website build

Static site (no framework, no build step). Open `index.html` in a browser, or upload the
whole folder to any host (Netlify, Vercel, cPanel, S3). 3.8 MB total.

## Pages
- index.html — home (mkrentacar.com layout: hero, quick-book, type cards, offers rail,
  five category sections, why-choose, brand blocks, pricing, how-it-works, documents,
  locations, reviews, social, guides, FAQ, CTA, booking form)
- fleet.html — all 18 cars with category filters
- prices.html — full rate sheet, monthly plans, rent-to-own
- about.html — story, values, service area
- faq.html — 6 groups / 26 questions
- contact.html — contact cards, booking form, hours, delivery areas
- blog.html — 3 rental guides

## Brand facts baked in (edit in build.py -> B, then run `python3 build.py`)
- Phone / text: (330) 957-3558   Lot line: (216) 677-6502
- Address: 15901 Broadway Ave, Maple Heights, OH 44137
- Hours: Mon–Fri 8–7, Sat 9–1, Sun by appointment
- Google: 4.8 stars, 530+ reviews
- Instagram @jcreliablerentals, @stay_true365 · TikTok @stay_true365 · Facebook Jewel Battle
- Deposit $150 refundable · 21+ · no major credit check · maintenance included

## Before launch
1. Replace placeholder car photos in assets/img (currently Wikimedia Commons CC BY/CC BY-SA
   placeholders). Keep the same filenames and nothing else needs changing.
2. Confirm the document/policy wording on the home page and FAQ matches her actual policy.
3. Point the booking forms at a real inbox or booking tool (currently they open WhatsApp
   pre-filled to (330) 957-3558).
4. Add Google Analytics / Meta pixel if she runs ads.
