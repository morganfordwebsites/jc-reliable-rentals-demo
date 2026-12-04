#!/usr/bin/env python3
"""Static build for the JC Reliable Rentals site (mkrentacar-style layout, her credentials)."""
import os, html, json, datetime, re, hashlib

ASSET_V = hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets/css/style.css"), "rb").read()).hexdigest()[:8]

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- business data
B = {
    "name": "JC Reliable Rentals",
    "short": "JC Reliable",
    "tagline": "Cleveland Car Rental",
    "phone": "(330) 957-3558",
    "phone_raw": "+13309573558",
    "lot_phone": "(216) 677-6502",
    "lot_phone_raw": "+12166776502",
    "whatsapp": "13309573558",
    "email": "rentals@jcreliablerentals.com",
    "address": "15901 Broadway Ave, Maple Heights, OH 44137",
    "city": "Maple Heights",
    "state": "OH",
    "rating": "4.8",
    "reviews": "530",
    "deposit": "$150",
    "min_age": "21",
    "hours": [
        ("Monday – Friday", "8:00 AM – 7:00 PM"),
        ("Saturday", "9:00 AM – 1:00 PM"),
        ("Sunday", "By appointment"),
    ],
    "ig": "https://www.instagram.com/jcreliablerentals/",
    "ig2": "https://www.instagram.com/stay_true365/",
    "tiktok": "https://www.tiktok.com/@stay_true365",
    "facebook": "https://www.facebook.com/jewel.battle.2025/",
    "maps": "https://maps.google.com/?q=15901+Broadway+Ave,+Maple+Heights,+OH+44137",
}

CATS = [
    ("economy", "Economy & Mid-Size", "5 vehicles", "from $50/day", "equinox"),
    ("fullsize", "Full-Size Sedans", "3 vehicles", "from $60/day", "camry"),
    ("suv", "SUVs & Crossovers", "3 vehicles", "from $70/day", "grandcherokee"),
    ("pickup", "Pickup Trucks", "2 vehicles", "from $70/day", "f150"),
    ("luxury", "Luxury & EV", "3 vehicles", "from $95/day", "c300"),
    ("exotic", "Exotics", "2 vehicles", "from $299/day", "corvette"),
]

CARS = [
    # slug, year, name, cat, seats, trans, fuel, daily, weekly, monthly, badge, blurb
    ("equinox", 2021, "Chevrolet Equinox LT", "economy", 5, "Automatic", "Gas", "$50", "$300", "$900", "Most booked",
     "The workhorse of the fleet. Roomy enough for a family, cheap enough to run all week on a gig schedule."),
    ("corolla", 2021, "Toyota Corolla LE", "economy", 5, "Automatic", "Gas", "$50", "$300", "$900", "",
     "The car you never have to think about. Sips fuel, parks anywhere, and holds its value on the highway."),
    ("civic", 2022, "Honda Civic LX", "economy", 5, "Automatic", "Gas", "$55", "$330", "$980", "",
     "Sharp, quiet, and easy on gas. A favourite with drivers doing daily rideshare shifts."),
    ("altima", 2024, "Nissan Altima SR", "economy", 5, "Automatic", "Gas", "$55", "$320", "$950", "New to fleet",
     "Late-model mid-size with the tech you want: backup camera, Apple CarPlay, and a smooth ride."),
    ("malibu", 2016, "Chevrolet Malibu LTZ", "economy", 5, "Automatic", "Gas", "$45", "$275", "$825", "Best value",
     "Our budget pick. Same clean interior and full inspection as everything else, at the lowest weekly rate."),

    ("camry", 2025, "Toyota Camry XSE", "fullsize", 5, "Automatic", "Hybrid", "$60", "$350", "$1,050", "New to fleet",
     "Full-size comfort with hybrid fuel economy. The long-trip and airport-run favourite."),
    ("sonata", 2024, "Hyundai Sonata SEL", "fullsize", 5, "Automatic", "Gas", "$60", "$350", "$1,050", "",
     "Big trunk, big back seat, and enough tech to keep a full car happy on a long drive."),
    ("impala", 2018, "Chevrolet Impala Premier", "fullsize", 5, "Automatic", "Gas", "$60", "$350", "$1,000", "",
     "Old-school full-size comfort. Plenty of room for passengers, luggage, or both."),

    ("grandcherokee", 2023, "Jeep Grand Cherokee L", "suv", 6, "Automatic", "Gas", "$70", "$400", "$1,200", "Family pick",
     "Three rows and real winter capability. Built for Cleveland snow and a full house."),
    ("explorer", 2020, "Ford Explorer XLT", "suv", 7, "Automatic", "Gas", "$70", "$400", "$1,200", "",
     "Seven seats, a big cargo bay, and confident highway manners for road trips."),
    ("traverse", 2022, "Chevrolet Traverse RS", "suv", 7, "Automatic", "Gas", "$75", "$430", "$1,300", "",
     "The most cargo room in the fleet. Airport pickups, moves, and family visits."),

    ("f150", 2019, "Ford F-150 Lariat", "pickup", 5, "Automatic", "Gas", "$70", "$400", "$1,200", "Work ready",
     "Crew cab with a full bed. Haul, tow, or move without renting a trailer."),
    ("silverado", 2024, "Chevrolet Silverado 1500", "pickup", 5, "Automatic", "Gas", "$80", "$460", "$1,400", "",
     "Newer body, four-wheel drive, and a bed liner. The contractor special."),

    ("c300", 2020, "Mercedes-Benz C 300 AMG Line", "luxury", 5, "Automatic", "Gas", "$120", "$650", "$1,900", "Date night",
     "AMG Line trim, night package, and a cabin that still smells new. Weddings and photoshoots welcome."),
    ("model3", 2019, "Tesla Model 3 Long Range", "luxury", 5, "Automatic", "Electric", "$95", "$520", "$1,550", "Gig friendly",
     "Dual motor, long range, and free charging stops nearby. The rideshare upgrade."),
    ("modely", 2020, "Tesla Model Y", "luxury", 5, "Automatic", "Electric", "$110", "$600", "$1,800", "",
     "Model 3 practicality with SUV space. Autopilot, glass roof, and a huge trunk."),

    ("corvette", 2021, "Chevrolet Corvette Stingray", "exotic", 2, "Automatic", "Gas", "$299", "$1,600", "$4,800", "Head turner",
     "Mid-engine C8. Special occasions, proposals, and the photos people actually save."),
    ("urus", 2019, "Lamborghini Urus", "exotic", 5, "Automatic", "Gas", "$899", "$4,500", "On request", "By request",
     "Super-SUV. Available for events, shoots, and weekend occasions with prior arrangement."),
]

BRANDS = ["Chevrolet", "Toyota", "Honda", "Nissan", "Hyundai", "Ford", "Jeep",
          "Tesla", "Mercedes-Benz", "Lamborghini", "Ram", "Kia"]

REVIEWS = [
    ("Ashley C.", "Google review · Maple Heights", 5,
     "I've been renting from JC Reliable for the past few weeks and my experience has been nothing short of great. The process has been smooth, the service reliable, and they made everything easy. Shoutout to David for the customer service."),
    ("Martha M.", "Google review", 5,
     "Excellent experience renting this car. Smooth and hassle-free from start to finish, the vehicle was clean and well maintained, and exactly as described. I would definitely rent from them again."),
    ("D. Wright", "Google review", 5,
     "They gave me a good price and the place is excellent. Good communication the whole way through and no games with the paperwork."),
    ("T. Monroe", "Google review", 5,
     "I love the staff, very professional and service with a smile. Easy process from the call to picking the car up."),
    ("J. Carter", "Google review", 5,
     "Great experience renting cars from this company. Weekly rate was fair and the car was ready when they said it would be."),
]

FAQS = [
    ("Rates & Payment", "rates", [
        ("How much does it cost to rent a car in Cleveland?",
         "Daily rates start at $45 for our budget mid-size and $50 for the standard mid-size cars, $60 for full-size sedans, $70 for SUVs and pickups, and $95 and up for luxury and EV models. Weekly rates start at $250 and monthly plans start at $825. Every rate is the out-the-door price for the rental period, not a teaser rate."),
        ("What is the deposit and is it refundable?",
         "A $150 refundable deposit holds the car and is returned to you when the vehicle comes back in the same condition it left in, on time and with the agreed fuel level. Luxury and exotic bookings may carry a higher deposit, which we confirm in writing before you pay anything."),
        ("Do you run a credit check?",
         "No major credit check. We verify identity, a valid driver's license, and the ability to cover the rental. That is why drivers who have been turned down elsewhere still get approved here."),
        ("How do I pay?",
         "Cash, debit, and all major credit cards are accepted at pickup. Weekly and monthly plans can be paid on the same schedule as the rental period."),
    ]),
    ("Eligibility & Documents", "eligibility", [
        ("What is the minimum age to rent?",
         "21 with a valid driver's license. Drivers under 25 may pay a young driver surcharge, which we tell you about before the booking is confirmed."),
        ("What do I need to bring?",
         "A valid driver's license, a second form of ID or proof of address, and a payment method for the rental and refundable deposit. If you are renting on a gig schedule we may ask to see your app profile or a recent payout as proof of income."),
        ("Can I rent with a debit card or cash?",
         "Yes. We do not require a major credit card. Cash and debit are both accepted, and the refundable deposit still applies."),
        ("Can someone else drive the car?",
         "Only drivers listed and approved on the rental agreement may drive. Adding an additional driver is free at booking, but unlisted drivers are not covered."),
    ]),
    ("Mileage, Fuel & Tolls", "mileage", [
        ("Is there a mileage limit?",
         "Local daily and weekly rentals include generous mileage. Long-distance trips, rideshare use, and out-of-state travel need to be declared at booking so we can put the right plan on the agreement."),
        ("How does fuel work?",
         "The car leaves with a set fuel or charge level and comes back at the same level. If it comes back lower we refuel it and deduct the cost from the deposit receipt."),
        ("Who pays tolls and tickets?",
         "The renter is responsible for tolls, parking tickets, and camera citations issued during the rental period. We pass those through at cost with the notice attached."),
        ("Can I use the car for rideshare or delivery apps?",
         "Yes. Our weekly and monthly plans are gig-driver friendly, and several cars in the fleet are approved for Uber, Lyft, DoorDash, and Amazon Flex. Tell us at booking so we assign the right vehicle and coverage."),
    ]),
    ("Delivery & Pickup", "delivery", [
        ("Where do I pick the car up?",
         "Our main lot is at 15901 Broadway Ave, Maple Heights, OH 44137, with a second handover point in Akron. We also deliver across Greater Cleveland, including Cleveland Heights, Bedford Heights, Garfield Heights, Warrensville Heights, Parma, and Euclid."),
        ("Is delivery free?",
         "Local delivery in and around Maple Heights and Cleveland is included on weekly and monthly rentals. Further out, or same-hour delivery, carries a small fee that we quote before you book."),
        ("How fast can I get a car?",
         "Usually the same day. Call or text (330) 957-3558 with your license and dates and we will tell you what is on the lot right now. If the car you want is out, we will offer the closest alternative."),
    ]),
    ("Insurance & Support", "insurance", [
        ("Is insurance included?",
         "Coverage is available on every rental for an additional daily fee, and it can be added at pickup. If you want to use your own policy we will need the declarations page and your insurer's rental coverage confirmation."),
        ("What happens if the car breaks down?",
         "Call us first. Routine maintenance is included on weekly and monthly plans, and if a car is off the road for a mechanical issue we swap you into another vehicle so you are not left without transport."),
        ("What if I return the car late?",
         "Tell us before the return time and we will extend the booking if the car is available. Unannounced late returns are charged at the daily rate for each additional day."),
    ]),
    ("Long-Term & Business", "longterm", [
        ("Do you offer monthly rentals?",
         "Yes. Monthly plans start at $825 for a mid-size and include maintenance. Monthly is the cheapest way to run a car if you are between vehicles, working a gig schedule, or waiting on a repair."),
        ("What is rent-to-own?",
         "Selected cars can be rented toward ownership. Part of each weekly payment builds credit toward the purchase price, and the terms are written into your agreement up front. Ask which cars are currently available on the program."),
        ("Do you work with businesses?",
         "Yes. We supply temporary vehicles for local businesses, insurance replacements, and fleet gaps, with monthly invoicing available."),
        ("Can I extend my rental?",
         "Yes, subject to availability. Text (330) 957-3558 before your return date and we will hold the car for you."),
    ]),
]

LOCATIONS = [
    ("Maple Heights", "Main lot · 15901 Broadway Ave", "Maple Heights is home base. Walk in, or call ahead and we will have the car pulled up and ready."),
    ("Cleveland", "Delivery & pickup", "West side, east side, downtown. Delivery to your door on weekly and monthly rentals."),
    ("Akron", "Second handover point", "Summit County pickups and returns by appointment, seven days a week."),
    ("Cleveland Heights", "Delivery available", "Minutes from the lot. Same-day handover most weekdays."),
    ("Bedford Heights", "Delivery available", "Short delivery window and easy returns."),
    ("Garfield Heights", "Delivery available", "Close enough for same-day swaps if your car needs service."),
    ("Warrensville Heights", "Delivery available", "Popular with gig drivers working the east side."),
    ("Parma", "Delivery available", "West side deliveries scheduled daily."),
    ("Euclid", "Delivery available", "North-east deliveries with a small trip fee."),
]

POSTS = [
    ("renting", "Rental guide", "How to rent a car in Cleveland with no credit check",
     "Most national chains want a credit card and a clean history. Here is what actually matters when you rent from a local Cleveland operator, and how to get approved the same day.",
     "equinox",
     """<p>If a national rental counter has turned you down, it is usually not about your driving. It is about the card. Airport brands rely on a hard credit hold, and that shuts out a lot of working people in Cleveland who need a car this week.</p>
<p>A local operator works differently. We check three things: a valid driver's license, a second form of identification or proof of address, and a payment method that covers the rental plus the refundable deposit. No major credit check, no $500 hold on a card you do not have.</p>
<h3>What to bring</h3>
<p>Your license, a piece of mail or a bill with your name and address, and your payment method. If you are renting on a gig schedule, have your app profile or a recent payout ready, because that is the cleanest proof of income there is.</p>
<h3>What it costs</h3>
<p>Mid-size cars start at $50 a day or $300 a week, full-size at $60 a day or $350 a week, and SUVs and pickups at $70 a day or $400 a week. The refundable deposit is $150. Monthly plans start at $825 and include maintenance.</p>
<h3>The part people miss</h3>
<p>Tell us how you are using the car. A week of DoorDash and a week of school runs need different vehicles and different coverage. Being upfront at booking is the difference between a smooth rental and a surprise at return.</p>"""),
    ("gig", "Gig drivers", "Renting a car for Uber, Lyft, or DoorDash in Cleveland",
     "Weekly rentals are how most gig drivers in Cleveland get on the road without a car payment. Here is what to check before you sign for the week.",
     "model3",
     """<p>A weekly rental is the cheapest way into gig work if you do not have a car you can put 40 hours a week on. You are not taking on a loan, you are not buying insurance on a vehicle you do not own, and you can stop at the end of the week.</p>
<h3>Check the mileage terms first</h3>
<p>Gig driving is high mileage. Ask what the local mileage allowance is and what happens past it, before you drive off. A rate that looks cheap per week gets expensive at $0.25 a mile over the cap.</p>
<h3>Confirm the car is app-approved</h3>
<p>Uber and Lyft both have vehicle requirements by year and by city. Tell the rental company you are driving for an app so you get a car that will pass the inspection, not one that gets rejected two days into the week.</p>
<h3>Budget for fuel, not just the rate</h3>
<p>A mid-size at $250 to $300 a week is the standard entry point in Cleveland. Add fuel, and add the deposit if it is your first rental. The cars that pay for themselves fastest are the ones that hold 30 miles to the gallon on city loops.</p>
<h3>Keep the car clean</h3>
<p>Passenger ratings punish a dirty interior faster than anything else. A five minute wipe-down at the end of each shift is worth more than any upgrade.</p>"""),
    ("winter", "Local tips", "Driving a rental through a Cleveland winter",
     "Snow, salt, and potholes are hard on any car. What to ask for before the first freeze, and how to return a rental without a damage argument.",
     "grandcherokee",
     """<p>Cleveland winters are the reason a lot of people rent an SUV instead of a sedan for three months of the year. If you are one of them, sort the details out before the first snow, not after.</p>
<h3>Ask about tires, not just four-wheel drive</h3>
<p>Four-wheel drive helps you move. Tires help you stop. Ask what is on the car and whether all-season or winter rubber is fitted. On a rear-wheel-drive sedan, a set of good all-seasons matters more than the badge.</p>
<h3>Photograph the car before you leave</h3>
<p>Walk around it and take a short video, including the roof and the lower panels. Salt hides scratches and rock chips, and a two minute video at pickup settles almost every damage question at return.</p>
<h3>Rinse the salt off</h3>
<p>Once a week at a touchless wash keeps the brake lines and the paint alive. It also makes the return inspection quick.</p>
<h3>What to do if something goes wrong</h3>
<p>Call before you do anything else. Routine maintenance is included on weekly and monthly plans, and a reputable local operator will swap you into another car rather than leave you stranded in February.</p>"""),
]


# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(s, quote=True)


def head(title, desc, page):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0A0A0B">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23FFC107'/%3E%3Ctext x='32' y='43' font-family='Montserrat,Arial' font-size='26' font-weight='800' text-anchor='middle' fill='%230A0A0B'%3EJC%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Roboto:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={ASSET_V}">
</head>
<body data-page="{page}">
"""


IC = {
    "star": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="m12 2 2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.3 5.9 20.6l1.4-6.8L2.2 9.1l6.9-.8z"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m4 12.5 5 5L20 6.5"/></svg>',
    "seat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M6 4h8a3 3 0 0 1 3 3v6H6z"/><path d="M6 13v5a2 2 0 0 0 2 2h8"/><path d="M9 17h6"/></svg>',
    "gear": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M6 4v16M12 4v16M18 4v10"/><path d="M3 7h6M9 7h6M15 14h6"/></svg>',
    "fuel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 21V5a2 2 0 0 1 2-2h5a2 2 0 0 1 2 2v16"/><path d="M3 21h11M13 9h3a3 3 0 0 1 3 3v6a2 2 0 0 0 4 0V9l-3-3"/><path d="M6 7h5"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-3.5 8-10V5l-8-3-8 3v7c0 6.5 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "card": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><rect x="2" y="5" width="20" height="14" rx="3"/><path d="M2 10h20M6 15h4"/></svg>',
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 17h14M3 17v-4l2-5h14l2 5v4"/><path d="M3 13h18"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/></svg>',
    "truck": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2 17V6h11v11"/><path d="M13 9h4l4 4v4"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/></svg>',
    "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 4 14h6l-1 8 9-12h-6z"/></svg>',
    "headset": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="2" y="14" width="4" height="6" rx="2"/><rect x="18" y="14" width="4" height="6" rx="2"/><path d="M20 20a3 3 0 0 1-3 3h-3"/></svg>',
    "wrench": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3a5 5 0 0 0-4.6 7L3 17.4V21h3.6l7.4-7.4A5 5 0 1 0 15 3z"/></svg>',
    "key": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="8" cy="8" r="4"/><path d="m11 11 9 9M17 17l2-2M14 14l2-2"/></svg>',
    "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor" stroke="none"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 5.8a5.3 5.3 0 0 1-3.2-1.1v9.6a5.6 5.6 0 1 1-4.8-5.5v2.8a2.8 2.8 0 1 0 2 2.7V2h2.7a5.3 5.3 0 0 0 .2 2 5.3 5.3 0 0 0 3.1 2.6z"/></svg>',
    "fb": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 9V7.4c0-.8.2-1.4 1.4-1.4H17V3.2c-.3 0-1.3-.2-2.4-.2-2.4 0-4 1.5-4 4.2V9H8v3h2.6v9h3.3v-9H16l.4-3z"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm0 18a8 8 0 0 1-4.1-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1 1 12 20zm4.5-5.8c-.2-.1-1.4-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.5 6.5 0 0 1-3.2-2.8c-.1-.2 0-.4.1-.5l.5-.6c.1-.2.1-.3 0-.5l-.7-1.6c-.2-.4-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.4-.3.3-.9 1-.9 2.2s.9 2.5 1 2.6a8.6 8.6 0 0 0 3.4 3c1.6.6 2 .6 2.6.5.4-.1 1.3-.5 1.5-1s.2-1 .2-1.1z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><rect x="2" y="4" width="20" height="16" rx="3"/><path d="m3 6 9 7 9-7"/></svg>',
}


def topbar():
    return f"""<div class="topbar">
  <div class="container topbar__inner">
    <div class="topbar__left">
      <span class="topbar__item">{IC['star']} <span class="topbar__stars">★★★★★</span> {B['rating']} on Google · {B['reviews']}+ reviews</span>
      <span class="topbar__item">{IC['pin']} Maple Heights &amp; Akron, OH · Delivery across Greater Cleveland</span>
    </div>
    <div class="topbar__socials">
      <a href="{B['ig']}" target="_blank" rel="noopener" aria-label="Instagram">{IC['ig']}</a>
      <a href="{B['tiktok']}" target="_blank" rel="noopener" aria-label="TikTok">{IC['tiktok']}</a>
      <a href="{B['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{IC['fb']}</a>
    </div>
  </div>
</div>"""


NAV = [
    ("index.html", "Home", None),
    ("fleet.html", "Our Fleet", [("fleet.html", "All Cars", "18 vehicles")] + [(f"fleet.html#{c[0]}", c[1], c[2]) for c in CATS]),
    ("prices.html", "Prices", [("prices.html", "Daily, Weekly & Monthly", "from $45/day"), ("prices.html#monthly", "Monthly Rentals", "from $825"), ("prices.html#renttoown", "Rent-to-Own", "ask us")]),
    ("about.html", "About", None),
    ("blog.html", "Guides", None),
    ("faq.html", "FAQ", None),
    ("contact.html", "Contact", None),
]


def header(page):
    items = []
    for href, label, children in NAV:
        active = " is-active" if href == page else ""
        if children:
            dd = "dropdown--wide" if len(children) > 4 else ""
            links = "".join(
                f'<a href="{h}">{esc(t)}<span>{esc(s)}</span></a>' for h, t, s in children
            )
            items.append(f"""<div class="nav__item">
        <a class="nav__link{active}" href="{href}">{esc(label)}
          <svg viewBox="0 0 12 8" fill="currentColor"><path d="M6 8 0 0h12z"/></svg>
        </a>
        <div class="dropdown {dd}">{links}</div>
      </div>""")
        else:
            items.append(f'<div class="nav__item"><a class="nav__link{active}" href="{href}">{esc(label)}</a></div>')

    mob = "".join(f'<li><a href="{h}">{esc(t)}</a></li>' for h, t, _ in NAV)
    return f"""<header class="header">
  <div class="container header__inner">
    <a class="logo" href="index.html">
      <span class="logo__mark">JC</span>
      <span class="logo__text">
        <span class="logo__name">JC Reliable Rentals</span>
        <span class="logo__tag">Cleveland · Maple Heights</span>
      </span>
    </a>
    <nav class="nav" aria-label="Main">
      {''.join(items)}
    </nav>
    <div class="header__actions">
      <div class="header__phone">
        {IC['phone']}
        <div><small>Call or text</small><strong>{B['phone']}</strong></div>
      </div>
      <a class="btn btn--gold btn--sm" href="#" data-book="">Book now</a>
      <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mobileNav"><span></span><span></span><span></span></button>
    </div>
  </div>
  <div class="mobile-nav" id="mobileNav">
    <ul>{mob}</ul>
    <a class="btn btn--gold" href="#" data-book="">Book a car</a>
  </div>
</header>"""


def footer():
    car_links = "".join(f'<li><a href="fleet.html#{c[0]}">{esc(c[1])}</a></li>' for c in CATS)
    hours = "".join(f'<li><span>{esc(d)}</span> <span style="float:right;color:#C6C6CC">{esc(h)}</span></li>' for d, h in B["hours"])
    return f"""<footer class="footer">
  <div class="container">
    <div class="footer__top">
      <div class="footer__brand">
        <a class="logo" href="index.html">
          <span class="logo__mark">JC</span>
          <span class="logo__text"><span class="logo__name">JC Reliable Rentals</span><span class="logo__tag">Cleveland · Maple Heights</span></span>
        </a>
        <p>Clean, dependable cars rented by people who actually answer the phone. Daily, weekly and monthly rates, a {B['deposit']} refundable deposit, and no major credit check. Serving Cleveland, Maple Heights, Akron and Greater Northeast Ohio.</p>
        <div class="socials">
          <a href="{B['ig']}" target="_blank" rel="noopener" aria-label="Instagram">{IC['ig']}</a>
          <a href="{B['tiktok']}" target="_blank" rel="noopener" aria-label="TikTok">{IC['tiktok']}</a>
          <a href="{B['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{IC['fb']}</a>
          <a href="https://wa.me/{B['whatsapp']}" target="_blank" rel="noopener" aria-label="WhatsApp">{IC['wa']}</a>
        </div>
      </div>
      <div>
        <h5>Our cars</h5>
        <ul>{car_links}<li><a href="prices.html">Rental prices</a></li><li><a href="fleet.html">All vehicles</a></li></ul>
      </div>
      <div>
        <h5>Company</h5>
        <ul>
          <li><a href="about.html">About us</a></li>
          <li><a href="faq.html">FAQ</a></li>
          <li><a href="blog.html">Rental guides</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="prices.html#renttoown">Rent-to-own</a></li>
          <li><a href="contact.html#delivery">Delivery areas</a></li>
        </ul>
      </div>
      <div>
        <h5>Bookings &amp; support</h5>
        <ul class="footer__contact">
          <li>{IC['phone']}<div><a href="tel:{B['phone_raw']}"><b>{B['phone']}</b></a><span>Call or text · fastest way to book</span></div></li>
          <li>{IC['phone']}<div><a href="tel:{B['lot_phone_raw']}"><b>{B['lot_phone']}</b></a><span>Maple Heights lot</span></div></li>
          <li>{IC['pin']}<div><b>15901 Broadway Ave</b><span>Maple Heights, OH 44137</span></div></li>
          <li>{IC['clock']}<div><b>Mon–Fri 8–7 · Sat 9–1</b><span>Sunday by appointment</span></div></li>
        </ul>
      </div>
    </div>
    <div class="footer__bottom">
      <span>© <span data-year>2026</span> {B['name']}. All rights reserved.</span>
      <div class="footer__bottom-links">
        <a href="contact.html">Contact</a>
        <a href="faq.html">Rental policy</a>
        <a href="prices.html">Rates</a>
        <a href="about.html">About</a>
      </div>
    </div>
    <p class="credits">Vehicle photography for this preview is licensed from Wikimedia Commons contributors (CC BY / CC BY-SA) and is used as placeholder imagery until the fleet is photographed. Replace with your own vehicle photos before launch.</p>
  </div>
</footer>"""


def floating():
    return f"""<div class="floating">
  <a class="wa" href="https://wa.me/{B['whatsapp']}" target="_blank" rel="noopener" aria-label="WhatsApp us">{IC['wa']}</a>
  <a class="call" href="tel:{B['phone_raw']}" aria-label="Call us">{IC['phone']}</a>
</div>
<div class="mobile-callbar">
  <a href="tel:{B['phone_raw']}">{IC['phone']} Call</a>
  <a href="#" data-book="">Book a car</a>
</div>"""


def modal():
    opts = "".join(f'<option>{esc(c[1])}</option>' for c in CATS)
    return f"""<div class="modal" id="bookModal" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
  <div class="modal__box">
    <div class="modal__head">
      <div>
        <h3 id="modalTitle">Reserve a car</h3>
        <p class="modal__sub">Send your details and we will confirm availability, usually within the hour.</p>
      </div>
      <button class="modal__close" data-close aria-label="Close">✕</button>
    </div>
    <form class="form-grid" data-request-form>
      <div class="field field--full"><label for="m_car">Vehicle</label><input id="m_car" name="car" placeholder="Any available car"></div>
      <div class="field"><label for="m_name">Full name</label><input id="m_name" name="name" required placeholder="Your name"></div>
      <div class="field"><label for="m_phone">Phone</label><input id="m_phone" name="phone" required inputmode="tel" placeholder="(216) 000-0000"></div>
      <div class="field"><label for="m_pickup">Pickup date</label><input id="m_pickup" name="pickup" type="date"></div>
      <div class="field"><label for="m_return">Return date</label><input id="m_return" name="return" type="date"></div>
      <div class="field field--full"><label for="m_loc">Pickup location</label>
        <select id="m_loc" name="location">
          <option>Maple Heights lot</option><option>Cleveland delivery</option><option>Akron</option><option>Other (tell us below)</option>
        </select>
      </div>
      <div class="field field--full"><label for="m_notes">Anything else</label><input id="m_notes" name="notes" placeholder="Gig driver, need an SUV, delivery address…"></div>
      <div class="field field--full">
        <button class="btn btn--gold btn--wide" type="submit">Send booking request</button>
        <p class="form-note">Opens WhatsApp with your details ready to send to {B['phone']}. No payment is taken here.</p>
        <p class="form-status"></p>
      </div>
    </form>
  </div>
</div>"""


def shell(page, title, desc, body, active=None):
    out = (head(title, desc, page) + topbar() + header(active or page) + body
           + footer() + floating() + modal()
           + '<script src="assets/js/main.js?v={ASSET_V}"></script>\n</body>\n</html>\n')
    out = out.replace("{ASSET_V}", ASSET_V)
    # every inline icon carries its own width/height so it can never render at 300x150
    out = re.sub(r'<svg\b(?![^>]*?\swidth=")', '<svg width="18" height="18"', out)
    return out


def car_card(car, reveal=True):
    slug, year, name, cat, seats, trans, fuel, daily, weekly, monthly, badge, blurb = car
    catname = next(c[1] for c in CATS if c[0] == cat)
    badge_html = f'<span class="car__badge">{esc(badge)}</span>' if badge else ""
    cls = "car reveal" if reveal else "car"
    return f"""<article class="{cls}" data-cat="{cat}">
  <div class="car__media">
    {badge_html}
    <img src="assets/img/{slug}.jpg" alt="{esc(str(year))} {esc(name)} available for rent in Cleveland" loading="lazy">
  </div>
  <div class="car__body">
    <span class="car__type">{esc(catname)}</span>
    <h3>{esc(str(year))} {esc(name)}</h3>
    <div class="car__specs">
      <span>{IC['seat']} {seats} seats</span>
      <span>{IC['gear']} {esc(trans)}</span>
      <span>{IC['fuel']} {esc(fuel)}</span>
    </div>
    <div class="car__rate">
      <div>
        <div class="car__price"><span data-price data-daily="{daily}" data-weekly="{weekly}" data-monthly="{monthly}">{daily}</span><small data-rate-label>/day</small></div>
        <div class="car__week">Weekly <b>{weekly}</b></div>
      </div>
      <div class="ptabs" data-ptabs>
        <button class="is-on" data-mode="daily">Day</button>
        <button data-mode="weekly">Week</button>
        <button data-mode="monthly">Month</button>
      </div>
    </div>
    <button class="btn btn--ghost btn--wide btn--sm" data-book="{esc(str(year))} {esc(name)}">Reserve this car</button>
  </div>
</article>"""


def type_card(cat):
    key, label, count, price, img = cat
    return f"""<a class="type-card reveal" href="fleet.html#{key}">
  <img src="assets/img/{img}.jpg" alt="{esc(label)} for rent in Cleveland" loading="lazy">
  <b>{esc(label)}</b>
  <span>{esc(count)}</span>
  <i>{esc(price)}</i>
</a>"""


def section_head(eyebrow, title, sub="", link=None, link_label="View all"):
    l = f'<a class="link-arrow" href="{link}">{link_label} {IC["arrow"]}</a>' if link else ""
    s = f"<p>{sub}</p>" if sub else ""
    return f"""<div class="section-head reveal">
  <div class="section-head__text"><span class="eyebrow">{esc(eyebrow)}</span><h2>{title}</h2>{s}</div>
  {l}
</div>"""


# ---------------------------------------------------------------- HOME
def home_body():
    # hero
    hero = f"""<section class="hero">
  <div class="hero__media"><img src="assets/img/hero.jpg" alt="Rental car ready for pickup in Cleveland, Ohio"></div>
  <div class="container hero__inner">
    <div class="hero__content">
      <span class="hero__pill"><b>Local</b> Cleveland &amp; Maple Heights · since 2021</span>
      <h1>Car Rental in<br><em>Cleveland</em> &amp; Maple Heights</h1>
      <p class="hero__lead">Clean, dependable cars from <strong>$50 a day</strong> with a <strong>{B['deposit']} refundable deposit</strong> and no major credit check. Daily, weekly and monthly rates, gig-driver friendly plans, and delivery across Greater Cleveland.</p>
      <div class="hero__locations">
        <a class="loc-chip is-active" href="#fleet">{IC['pin']} Maple Heights</a>
        <a class="loc-chip" href="#fleet">{IC['pin']} Cleveland</a>
        <a class="loc-chip" href="#fleet">{IC['pin']} Akron</a>
        <a class="loc-chip" href="#delivery">{IC['car']} Delivery available</a>
      </div>
      <div class="hero__cta">
        <a class="btn btn--gold" href="#fleet">View the fleet {IC['arrow']}</a>
        <a class="btn btn--ghost" href="tel:{B['phone_raw']}">{IC['phone']} {B['phone']}</a>
      </div>
      <div class="hero__stats">
        <div class="stat">{IC['star']}<div><b>{B['rating']} rating</b><span>{B['reviews']}+ Google reviews</span></div></div>
        <div class="stat">{IC['shield']}<div><b>{B['deposit']} deposit</b><span>Refundable, no credit check</span></div></div>
        <div class="stat">{IC['car']}<div><b>{B['min_age']}+ drivers</b><span>Valid license required</span></div></div>
        <div class="stat">{IC['headset']}<div><b>Same-day</b><span>Call or text to book</span></div></div>
      </div>
    </div>
  </div>
</section>"""

    quick = f"""<section class="quickbook">
  <div class="container">
    <div class="quickbook__card">
      <div class="quickbook__title"><h3>Need a car today?</h3><span>Tell us what you need and we will text you back with what is on the lot.</span></div>
      <form class="quickbook__fields" data-request-form>
        <div class="field"><label for="q_name">Your name</label><input id="q_name" name="name" required placeholder="First and last"></div>
        <div class="field"><label for="q_phone">Phone</label><input id="q_phone" name="phone" required inputmode="tel" placeholder="(216) 000-0000"></div>
        <div class="field"><label for="q_type">Vehicle type</label>
          <select id="q_type" name="car_type"><option>Any available car</option><option>Economy / mid-size</option><option>Full-size sedan</option><option>SUV</option><option>Pickup truck</option><option>Luxury / Tesla</option><option>Exotic</option></select>
        </div>
        <div class="field"><label for="q_pickup">Pickup date</label><input id="q_pickup" name="pickup" type="date"></div>
      </form>
      <div style="display:flex;gap:10px;align-items:flex-end">
        <button class="btn btn--gold" data-book="" style="height:48px">Check availability</button>
      </div>
    </div>
  </div>
</section>"""

    marquee = f"""<div class="marquee" aria-hidden="true">
  <div class="marquee__track">
    <div class="marquee__set">{''.join(f'<span>{esc(b)}</span>' for b in BRANDS)}</div>
    <div class="marquee__set">{''.join(f'<span>{esc(b)}</span>' for b in BRANDS)}</div>
  </div>
</div>"""

    types = f"""<section class="section" id="fleet">
  <div class="container">
    {section_head("What we rent", "Pick a car type", "Six categories, eighteen cars on the lot and on the road. Every vehicle is inspected, cleaned and fuelled before it leaves.", "fleet.html", "All 18 vehicles")}
    <div class="types">{''.join(type_card(c) for c in CATS)}</div>
  </div>
</section>"""

    # offers rail
    offers = [CARS[0], CARS[4], CARS[13], CARS[15], CARS[11]]
    offers_html = "".join(car_card(c, reveal=False) for c in offers)
    offers_sec = f"""<section class="section section--panel">
  <div class="container">
    {section_head("This week", "Cars available now", "The lot changes daily. These are the vehicles most likely to be free this week, with the weekly rate shown up front.")}
    <div class="rail">{offers_html}</div>
  </div>
</section>"""

    # category sections
    def cat_section(key, title, copy, picks):
        cards = "".join(car_card(c) for c in picks)
        return f"""<section class="section section--tight" id="cat-{key}">
  <div class="container">
    {section_head("Cleveland fleet", title, copy, f"fleet.html#{key}", "See all")}
    <div class="grid-cars">{cards}</div>
  </div>
</section>"""

    catsecs = (
        cat_section("economy", "Rent an economy or mid-size car",
                    "The bread and butter of the fleet. Cheap to run, easy to park, and the fastest category to get approved in.",
                    [c for c in CARS if c[3] == "economy"][:3])
        + cat_section("suv", "Rent an SUV for the family",
                    "Three rows, winter-ready, and enough cargo space for an airport run or a move.",
                    [c for c in CARS if c[3] == "suv"])
        + cat_section("pickup", "Rent a pickup truck by the day",
                    "Crew cabs with full beds. Haul, tow or move without borrowing a trailer.",
                    [c for c in CARS if c[3] == "pickup"])
        + cat_section("luxury", "Rent a luxury car or Tesla",
                    "Weddings, photoshoots, a weekend you want to remember, or the rideshare upgrade that pays for itself in fuel.",
                    [c for c in CARS if c[3] == "luxury"])
        + cat_section("exotic", "Rent an exotic for the occasion",
                    "Mid-engine C8 and a Urus, booked by the day with prior arrangement and a higher deposit.",
                    [c for c in CARS if c[3] == "exotic"])
    )

    features = [
        ("star", f"{B['rating']} on Google", f"{B['reviews']}+ reviews from Cleveland renters who came back for a second week."),
        ("shield", f"{B['deposit']} refundable deposit", "No $500 card hold, no surprise charges. Deposit back when the car comes back."),
        ("card", "No major credit check", "Approved on license, ID and payment method. Bad credit is not a disqualifier."),
        ("bolt", "Gig-driver friendly", "Uber, Lyft, DoorDash and Flex approved cars with weekly rates built for the mileage."),
        ("wrench", "Maintenance included", "Oil, tires and routine service are on us for every weekly and monthly rental."),
        ("car", "Delivered to your door", "Maple Heights, Cleveland, Akron and most of Northeast Ohio, often the same day."),
        ("key", "Rent-to-own available", "Selected cars build credit toward purchase. Ask which ones are on the program."),
        ("headset", "Real people, fast", "One number, answered by the people who own the cars. No call centre."),
    ]
    feat_html = "".join(
        f"""<div class="feature reveal"><div class="feature__icon">{IC[i]}</div><h4>{esc(t)}</h4><p>{esc(d)}</p></div>"""
        for i, t, d in features
    )
    why = f"""<section class="section section--panel">
  <div class="container">
    {section_head("Why rent from us", f"Why choose {B['name']}", "A local operator with a real lot, real insurance and a phone number that gets answered.")}
    <div class="features">{feat_html}</div>
  </div>
</section>"""

    brand_copy = [
        ("Rent a Chevrolet in Cleveland", "The backbone of the fleet. Equinox, Malibu, Traverse and Silverado cover everything from a week of DoorDash to a family of seven on a road trip. Parts are cheap, every shop in Cuyahoga County knows them, and that keeps your rate down."),
        ("Rent a Toyota or Honda", "Camry and Corolla are the two cars we hand to people who are about to put 1,500 miles on a rental in a month. Fuel economy, resale-grade reliability, and a back seat adults can actually sit in."),
        ("Rent a Tesla Model 3 or Model Y", "Electric, quiet, and cheaper per mile than anything else on the lot. Popular with rideshare drivers working the city loop, and with anyone who wants to try one for a week before buying."),
        ("Rent a Jeep or Ford SUV", "Grand Cherokee L and Explorer for winter, for a full house, or for the airport run with four suitcases. Four-wheel drive and heated seats, in season."),
        ("Rent a Mercedes or a Lamborghini", "C 300 AMG Line for the wedding, the Urus and the Corvette C8 for the shoot, the proposal or the weekend that needs a photograph. Booked by the day, with a deposit that reflects the car."),
        ("Rent a pickup for the weekend", "F-150 and Silverado 1500 crew cabs. Moving, landscaping, a marketplace furniture run, or a tow you have been putting off for a month."),
    ]
    brands_sec = f"""<section class="section">
  <div class="container">
    {section_head("By make", "Car rental brands in Cleveland", "What is on the lot, and who each car is really for.")}
    <div class="seo-grid">{''.join(f'<div class="seo-card reveal"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in brand_copy)}</div>
  </div>
</section>"""

    price_sec = f"""<section class="section section--panel" id="prices">
  <div class="container">
    {section_head("Rates", "Car rental prices in Cleveland", "Every rate below is the out-the-door price for the rental period. No teaser rates, no booking fee added at the counter.", "prices.html", "Full rate sheet")}
    <div class="price-grid">
      <div class="price-card reveal">
        <div class="price-card__head"><span>Economy &amp; mid-size</span><h3>From $50 a day</h3><p>Equinox, Corolla, Civic, Altima, Malibu. The cheapest way to stay mobile.</p></div>
        <div class="price-card__rows">
          <div class="price-row"><span>Daily</span><b>$45 – $55 <i>/day</i></b></div>
          <div class="price-row"><span>Weekly</span><b>$275 – $330 <i>/week</i></b></div>
          <div class="price-row"><span>Monthly</span><b>$825 – $980 <i>/month</i></b></div>
          <div class="price-row"><span>Refundable deposit</span><b>{B['deposit']}</b></div>
        </div>
        <div class="price-card__foot"><a class="btn btn--ghost btn--wide btn--sm" href="fleet.html#economy">See these cars</a></div>
      </div>
      <div class="price-card price-card--feature reveal">
        <div class="price-card__head"><span>Most popular</span><h3>Full-size, SUV &amp; truck</h3><p>Camry, Sonata, Grand Cherokee, Explorer, F-150. Space, comfort and winter grip.</p></div>
        <div class="price-card__rows">
          <div class="price-row"><span>Daily</span><b>$60 – $80 <i>/day</i></b></div>
          <div class="price-row"><span>Weekly</span><b>$350 – $460 <i>/week</i></b></div>
          <div class="price-row"><span>Monthly</span><b>$1,050 – $1,400 <i>/month</i></b></div>
          <div class="price-row"><span>Refundable deposit</span><b>{B['deposit']}</b></div>
        </div>
        <div class="price-card__foot"><a class="btn btn--gold btn--wide btn--sm" href="fleet.html#suv">See these cars</a></div>
      </div>
      <div class="price-card reveal">
        <div class="price-card__head"><span>Luxury &amp; exotic</span><h3>From $95 a day</h3><p>Model 3, Model Y, C 300 AMG, Corvette C8, Urus. Occasions and upgrades.</p></div>
        <div class="price-card__rows">
          <div class="price-row"><span>Luxury daily</span><b>$95 – $120 <i>/day</i></b></div>
          <div class="price-row"><span>Luxury weekly</span><b>$520 – $650 <i>/week</i></b></div>
          <div class="price-row"><span>Exotic daily</span><b>$299 – $899 <i>/day</i></b></div>
          <div class="price-row"><span>Deposit</span><b>Higher · quoted</b></div>
        </div>
        <div class="price-card__foot"><a class="btn btn--ghost btn--wide btn--sm" href="fleet.html#luxury">See these cars</a></div>
      </div>
    </div>
  </div>
</section>"""

    steps = [("Pick your car", "Browse the fleet or just tell us the budget. We will point you at what is actually free."),
             ("Send your details", "License, dates and pickup location. Text a photo of the license and we can start straight away."),
             ("Get approved same day", f"No major credit check. {B['deposit']} refundable deposit holds the car."),
             ("Pick up and drive", "Collect at the Maple Heights lot or have it delivered to your door, fuelled and cleaned.")]
    steps_html = "".join(f'<div class="step reveal"><h4>{esc(t)}</h4><p>{esc(d)}</p></div>' for t, d in steps)
    how = f"""<section class="section">
  <div class="container">
    {section_head("How it works", "Four steps to a set of keys", "")}
    <div class="steps">{steps_html}</div>
  </div>
</section>"""

    docs = f"""<section class="section section--tight" id="delivery">
  <div class="container">
    {section_head("Before you book", "What to bring", "Two lists, depending on where you are coming from.")}
    <div class="docs">
      <div class="doc reveal">
        <h3>Visiting from out of state</h3>
        <p>Here for work, a family visit or a repair. Everything below is enough to drive away the same day.</p>
        <ul>
          <li>{IC['check']}<span>A valid driver's license from your home state or country</span></li>
          <li>{IC['check']}<span>A second ID or a piece of mail with your name on it</span></li>
          <li>{IC['check']}<span>A debit or credit card, or cash for the rental and the refundable deposit</span></li>
          <li>{IC['check']}<span>Your insurer's rental coverage page if you want to use your own policy</span></li>
          <li>{IC['check']}<span>Return flight or hotel details if you want delivery to the airport area</span></li>
        </ul>
      </div>
      <div class="doc reveal">
        <h3>Living in Cleveland</h3>
        <p>Weekly and monthly rentals for people between cars, working a gig schedule, or waiting on a repair.</p>
        <ul>
          <li>{IC['check']}<span>A valid Ohio driver's license, {B['min_age']} or older</span></li>
          <li>{IC['check']}<span>Proof of address if your license is out of date</span></li>
          <li>{IC['check']}<span>Your gig app profile or a recent payout for weekly plans</span></li>
          <li>{IC['check']}<span>{B['deposit']} refundable deposit, returned when the car comes back clean</span></li>
          <li>{IC['check']}<span>A card or cash for the rental period you are booking</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>"""

    locs = "".join(
        f"""<a class="loc-card reveal" href="contact.html"><div><b>{esc(n)}</b><span>{esc(s)}</span></div>{IC['arrow']}</a>"""
        for n, s, _ in LOCATIONS
    )
    loc_sec = f"""<section class="section section--panel">
  <div class="container">
    {section_head("Where we deliver", "Popular rental locations", "Pick up at the lot on Broadway Avenue, or we bring the car to you.", "contact.html", "Delivery details")}
    <div class="loc-grid">{locs}</div>
  </div>
</section>"""

    revs = "".join(
        f"""<div class="review"><div class="stars">{'★'*r}</div><p>“{esc(t)}”</p><div class="review__who"><i>{esc(n[0])}</i><div><b>{esc(n)}</b><span>{esc(w)}</span></div></div></div>"""
        for n, w, r, t in REVIEWS
    )
    social = f"""<div class="social-grid">
      <a class="social-card reveal" href="{B['ig']}" target="_blank" rel="noopener"><span class="social-card__icon">{IC['ig']}</span><div><b>@jcreliablerentals</b><span>Instagram · fleet drops &amp; offers</span></div></a>
      <a class="social-card reveal" href="{B['tiktok']}" target="_blank" rel="noopener"><span class="social-card__icon">{IC['tiktok']}</span><div><b>@stay_true365</b><span>TikTok · behind the lot</span></div></a>
      <a class="social-card reveal" href="{B['facebook']}" target="_blank" rel="noopener"><span class="social-card__icon">{IC['fb']}</span><div><b>JC Reliable Rentals</b><span>Facebook · customer posts</span></div></a>
    </div>"""
    reviews_sec = f"""<section class="section">
  <div class="container">
    {section_head("Reviews", "What Cleveland renters say", "")}
    <div class="reviews">
      <div class="rating-box reveal">
        <b>{B['rating']}</b>
        <div class="stars">★★★★★</div>
        <p>{B['reviews']}+ Google reviews</p>
        <a class="btn btn--ghost btn--sm" href="{B['maps']}" target="_blank" rel="noopener">Read on Google</a>
      </div>
      <div class="review-rail">{revs}</div>
    </div>
    <div style="margin-top:52px">
      {section_head("Follow the fleet", "Follow us on social media", "New arrivals, weekend specials and the occasional customer handover.")}
      {social}
    </div>
  </div>
</section>"""

    posts = "".join(
        f"""<article class="post reveal">
      <a class="post__media" href="blog.html#{p[0]}"><img src="assets/img/{p[4]}.jpg" alt="{esc(p[2])}" loading="lazy"></a>
      <div class="post__body"><span class="post__tag">{esc(p[1])}</span><h3><a href="blog.html#{p[0]}">{esc(p[2])}</a></h3><p>{esc(p[3])}</p><a class="link-arrow" href="blog.html#{p[0]}">Read more {IC['arrow']}</a></div>
    </article>"""
        for p in POSTS
    )
    blog_sec = f"""<section class="section section--panel">
  <div class="container">
    {section_head("Guides", "Everything about renting in Cleveland", "Straight answers to the questions we get on the phone every week.", "blog.html", "All guides")}
    <div class="blog-grid">{posts}</div>
  </div>
</section>"""

    # FAQ (first 3 groups)
    def faq_groups(groups):
        tabs = "".join(f'<button class="{"is-on" if i==0 else ""}" data-panel="{g[1]}">{esc(g[0])}</button>' for i, g in enumerate(groups))
        panels = ""
        for i, (label, key, items) in enumerate(groups):
            qs = "".join(
                f"""<div class="faq-item"><button class="faq-q">{esc(q)}<i>+</i></button><div class="faq-a"><p>{esc(a)}</p></div></div>"""
                for q, a in items
            )
            panels += f'<div class="faq-panel {"is-on" if i==0 else ""}" id="{key}">{qs}</div>'
        return f'<div class="faq-wrap"><div class="faq-tabs">{tabs}</div><div>{panels}</div></div>'

    faq_sec = f"""<section class="section">
  <div class="container">
    {section_head("FAQ", "Frequently asked questions", "If it is not here, text us. We answer faster than we email.", "faq.html", "All questions")}
    {faq_groups(FAQS[:3])}
  </div>
</section>"""

    cta = f"""<section class="section section--tight">
  <div class="container">
    <div class="cta-band reveal">
      <div class="cta-band__inner">
        <div>
          <h2>Book your car now</h2>
          <p>Call or text {B['phone']} with your dates. If the car you want is out, we will tell you what is on the lot today.</p>
        </div>
        <div class="cta-band__actions">
          <a class="btn btn--gold" href="tel:{B['phone_raw']}">{IC['phone']} Call {B['phone']}</a>
          <a class="btn btn--ghost" href="https://wa.me/{B['whatsapp']}" target="_blank" rel="noopener">{IC['wa']} WhatsApp</a>
        </div>
      </div>
    </div>
  </div>
</section>"""

    book = f"""<section class="section" id="book">
  <div class="container booking">
    <div class="booking__copy reveal">
      <span class="eyebrow">Reservation</span>
      <h2>Tell us the dates.<br>We will tell you what is free.</h2>
      <p>Send a request and we come back with the exact car, the out-the-door price and the deposit. Nothing is charged online, and nothing is held until you confirm.</p>
      <ul class="booking__list">
        <li>{IC['check']}<span>Same-day approval on a valid license and a payment method</span></li>
        <li>{IC['check']}<span>{B['deposit']} refundable deposit, no major credit check</span></li>
        <li>{IC['check']}<span>Pickup in Maple Heights or delivery across Greater Cleveland</span></li>
        <li>{IC['check']}<span>Weekly and monthly plans include maintenance</span></li>
      </ul>
    </div>
    <div class="form-card reveal">
      <h3>Reserve a car</h3>
      <p>Usually answered within the hour, seven days a week.</p>
      <form class="form-grid" data-request-form>
        <div class="field"><label for="b_name">Full name</label><input id="b_name" name="name" required placeholder="Your name"></div>
        <div class="field"><label for="b_phone">Phone</label><input id="b_phone" name="phone" required inputmode="tel" placeholder="(216) 000-0000"></div>
        <div class="field"><label for="b_email">Email</label><input id="b_email" name="email" type="email" placeholder="you@email.com"></div>
        <div class="field"><label for="b_type">Vehicle type</label>
          <select id="b_type" name="car_type"><option>Any available car</option><option>Economy / mid-size</option><option>Full-size sedan</option><option>SUV</option><option>Pickup truck</option><option>Luxury / Tesla</option><option>Exotic</option></select>
        </div>
        <div class="field"><label for="b_pickup">Pickup date</label><input id="b_pickup" name="pickup" type="date"></div>
        <div class="field"><label for="b_return">Return date</label><input id="b_return" name="return" type="date"></div>
        <div class="field field--full"><label for="b_notes">Notes</label><input id="b_notes" name="notes" placeholder="Gig driver, delivery address, anything we should know"></div>
        <div class="field field--full">
          <button class="btn btn--gold btn--wide" type="submit">Send booking request</button>
          <p class="form-note">Opens WhatsApp with your details ready to send to {B['phone']}. You can also call or text that number directly.</p>
          <p class="form-status"></p>
        </div>
      </form>
    </div>
  </div>
</section>"""

    return (hero + quick + marquee + types + offers_sec + catsecs + why + brands_sec
            + price_sec + how + docs + loc_sec + reviews_sec + blog_sec + faq_sec + cta + book)


# ---------------------------------------------------------------- FLEET
def fleet_body():
    cats = "".join(
        f"""<section class="section section--tight" id="{c[0]}">
  <div class="container">
    {section_head("Fleet", esc(c[1]), f"{c[2]} · {c[3]}")}
    <div class="grid-cars">{''.join(car_card(x) for x in CARS if x[3] == c[0])}</div>
  </div>
</section>"""
        for c in CATS
    )
    filters = "".join(f'<button class="{"is-on" if i==0 else ""}" data-filter="{k}">{esc(l)}</button>' for i, (k, l) in enumerate([("all", "All 18 cars")] + [(c[0], c[1]) for c in CATS]))
    hero = f"""<section class="page-hero">
  <div class="page-hero__media"><img src="assets/img/hero.jpg" alt=""></div>
  <div class="container page-hero__inner">
    <div class="crumbs"><a href="index.html">Home</a> <span>/</span> <span>Our fleet</span></div>
    <span class="eyebrow">18 vehicles</span>
    <h1>The fleet</h1>
    <p>Mid-size, full-size, SUVs, pickups, Teslas and two cars for the occasions that need one. Every vehicle is inspected, cleaned and fuelled before pickup.</p>
  </div>
</section>"""
    grid = f"""<section class="section">
  <div class="container">
    <div class="filterbar" data-filters>{filters}</div>
    <div class="grid-cars">{''.join(car_card(x) for x in CARS)}</div>
    <p style="margin-top:28px;font-size:13px;color:#8A8A90">Rates shown are daily rates. Weekly and monthly pricing is on each card and on the <a href="prices.html" style="color:#FFC107">rate sheet</a>. Deposit is {B['deposit']} and refundable.</p>
  </div>
</section>"""
    return hero + grid


# ---------------------------------------------------------------- PRICES
def prices_body():
    hero = f"""<section class="page-hero">
  <div class="page-hero__media"><img src="assets/img/camry.jpg" alt=""></div>
  <div class="container page-hero__inner">
    <div class="crumbs"><a href="index.html">Home</a> <span>/</span> <span>Prices</span></div>
    <span class="eyebrow">Rate sheet</span>
    <h1>Daily, weekly &amp; monthly rates</h1>
    <p>Published rates, out the door. The {B['deposit']} refundable deposit is separate and comes back when the car does.</p>
  </div>
</section>"""

    rows = ""
    for c in CATS:
        cars = [x for x in CARS if x[3] == c[0]]
        lows = [x[7] for x in cars]
        body = "".join(
            f"""<div class="price-row"><span>{esc(str(x[1]))} {esc(x[2])}</span><b>{esc(x[7])} <i>/day</i> · {esc(x[8])} <i>/wk</i> · {esc(x[9])} <i>/mo</i></b></div>"""
            for x in cars
        )
        rows += f"""<div class="price-card reveal" id="{c[0]}">
      <div class="price-card__head"><span>{esc(c[1])}</span><h3>{esc(c[3])}</h3><p>{esc(c[2])} on the fleet.</p></div>
      <div class="price-card__rows">{body}</div>
      <div class="price-card__foot"><a class="btn btn--ghost btn--wide btn--sm" href="fleet.html#{c[0]}">View cars</a></div>
    </div>"""

    table = f"""<section class="section">
  <div class="container">
    {section_head("Every car", "Full rate sheet", "Daily, weekly and monthly pricing for all 18 vehicles.")}
    <div class="price-grid">{rows}</div>
  </div>
</section>"""

    monthly = f"""<section class="section section--panel" id="monthly">
  <div class="container">
    {section_head("Long term", "Monthly car rental in Cleveland", "The cheapest way to run a car if you are between vehicles, working a gig schedule, or waiting on a repair. Maintenance included.")}
    <div class="docs">
      <div class="doc reveal">
        <h3>What is included</h3>
        <p>One payment a month, no car payment, no loan, no long contract.</p>
        <ul>
          <li>{IC['check']}<span>Routine maintenance, oil and tyres</span></li>
          <li>{IC['check']}<span>Monthly rate locked for the term you book</span></li>
          <li>{IC['check']}<span>Swap into another car if yours needs service</span></li>
          <li>{IC['check']}<span>Add or remove a listed driver at no cost</span></li>
          <li>{IC['check']}<span>Gig use approved on selected vehicles</span></li>
        </ul>
      </div>
      <div class="doc reveal">
        <h3>Monthly pricing</h3>
        <p>Starting rates. Final price depends on the car and the mileage plan.</p>
        <ul>
          <li>{IC['check']}<span>Economy &amp; mid-size: <b style="color:#fff">$825 – $980 / month</b></span></li>
          <li>{IC['check']}<span>Full-size sedan: <b style="color:#fff">$1,000 – $1,050 / month</b></span></li>
          <li>{IC['check']}<span>SUV: <b style="color:#fff">$1,200 – $1,300 / month</b></span></li>
          <li>{IC['check']}<span>Pickup truck: <b style="color:#fff">$1,200 – $1,400 / month</b></span></li>
          <li>{IC['check']}<span>Luxury &amp; EV: <b style="color:#fff">$1,550 – $1,900 / month</b></span></li>
        </ul>
      </div>
    </div>
  </div>
</section>"""

    rto = f"""<section class="section" id="renttoown">
  <div class="container booking">
    <div class="booking__copy reveal">
      <span class="eyebrow">Rent-to-own</span>
      <h2>Rent it. Then own it.</h2>
      <p>Selected cars in the fleet can be rented toward ownership. Part of every weekly payment builds credit toward the purchase price, the terms are written into the agreement before you start, and you can stop at the end of any week.</p>
      <ul class="booking__list">
        <li>{IC['check']}<span>No bank loan and no major credit check</span></li>
        <li>{IC['check']}<span>Weekly payments build toward the purchase price</span></li>
        <li>{IC['check']}<span>Maintenance included while you are renting toward it</span></li>
        <li>{IC['check']}<span>Terms confirmed in writing before the first payment</span></li>
      </ul>
    </div>
    <div class="form-card reveal">
      <h3>Ask about rent-to-own</h3>
      <p>Tell us your budget and we will send the cars currently on the program.</p>
      <form class="form-grid" data-request-form>
        <div class="field field--full"><label for="r_name">Full name</label><input id="r_name" name="name" required placeholder="Your name"></div>
        <div class="field field--full"><label for="r_phone">Phone</label><input id="r_phone" name="phone" required inputmode="tel" placeholder="(216) 000-0000"></div>
        <div class="field field--full"><label for="r_notes">Weekly budget</label><input id="r_notes" name="notes" placeholder="e.g. $250 a week, need an SUV"></div>
        <div class="field field--full"><button class="btn btn--gold btn--wide" type="submit">Send enquiry</button><p class="form-status"></p></div>
      </form>
    </div>
  </div>
</section>"""

    notes = f"""<section class="section section--tight">
  <div class="container">
    <div class="seo-grid">
      <div class="seo-card reveal"><h3>What the rate includes</h3><p>Rental period, standard cleaning, and routine maintenance on weekly and monthly plans. Insurance is available for a daily fee and can be added at pickup.</p></div>
      <div class="seo-card reveal"><h3>What it does not include</h3><p>Fuel or charge beyond the level the car left with, tolls, parking and citations issued during your rental, and any young-driver surcharge for drivers under 25.</p></div>
      <div class="seo-card reveal"><h3>The deposit</h3><p>{B['deposit']}, refundable, returned when the car comes back clean, on time and at the agreed fuel level. Luxury and exotic bookings carry a higher deposit, quoted in writing first.</p></div>
      <div class="seo-card reveal"><h3>Payment</h3><p>Cash, debit and all major credit cards. Weekly and monthly plans can be paid on the same schedule as the rental period. No major credit check on any plan.</p></div>
    </div>
  </div>
</section>"""
    return hero + table + monthly + rto + notes


# ---------------------------------------------------------------- ABOUT
def about_body():
    hero = f"""<section class="page-hero">
  <div class="page-hero__media"><img src="assets/img/traverse.jpg" alt=""></div>
  <div class="container page-hero__inner">
    <div class="crumbs"><a href="index.html">Home</a> <span>/</span> <span>About</span></div>
    <span class="eyebrow">Local operator</span>
    <h1>About {B['name']}</h1>
    <p>A Cleveland rental company built for the people the airport counters turn away.</p>
  </div>
</section>"""

    story = f"""<section class="section">
  <div class="container booking">
    <div class="booking__copy reveal">
      <span class="eyebrow">Our story</span>
      <h2>Started with one car and a phone number.</h2>
      <p>{B['name']} grew out of a simple problem: people in Cleveland needed a car for a week and could not get one. Not because they could not drive, and not because they could not pay, but because the national brands wanted a credit card and a credit score they did not have.</p>
      <p style="margin-top:14px">So we started renting our own cars to people we knew, then to people they knew. Today the lot sits on Broadway Avenue in Maple Heights, the fleet runs from a $45 mid-size to a Corvette, and the phone is still answered by the people who own the cars.</p>
      <p style="margin-top:14px">{B['rating']} stars across {B['reviews']}+ Google reviews, most of them mentioning the same two things: the process was easy, and the car was clean. That is the whole business.</p>
      <ul class="booking__list">
        <li>{IC['check']}<span>Local lot at 15901 Broadway Ave, Maple Heights</span></li>
        <li>{IC['check']}<span>Second handover point in Akron</span></li>
        <li>{IC['check']}<span>Delivery across Greater Cleveland</span></li>
      </ul>
    </div>
    <div class="reveal">
      <img src="assets/img/explorer.jpg" alt="JC Reliable Rentals vehicle" style="border-radius:20px;border:1px solid var(--line)">
      <div class="features features--2" style="margin-top:16px">
        <div class="feature"><div class="feature__icon">{IC['star']}</div><h4>{B['rating']} rating</h4><p>{B['reviews']}+ Google reviews</p></div>
        <div class="feature"><div class="feature__icon">{IC['car']}</div><h4>18 vehicles</h4><p>Six categories, one lot</p></div>
        <div class="feature"><div class="feature__icon">{IC['pin']}</div><h4>2 locations</h4><p>Maple Heights &amp; Akron</p></div>
        <div class="feature"><div class="feature__icon">{IC['headset']}</div><h4>Same-day</h4><p>Approval and pickup</p></div>
      </div>
    </div>
  </div>
</section>"""

    values = f"""<section class="section section--panel">
  <div class="container">
    {section_head("How we work", "Three things we do not compromise on", "")}
    <div class="features features--3">
      <div class="feature reveal"><div class="feature__icon">{IC['shield']}</div><h4>Straight pricing</h4><p>The rate you are quoted is the rate you pay. No booking fee invented at the counter, no cleaning charge for a normal week of use.</p></div>
      <div class="feature reveal"><div class="feature__icon">{IC['wrench']}</div><h4>Clean, serviced cars</h4><p>Every car is inspected between rentals and serviced on schedule. If something fails, we swap you into another car rather than leave you waiting.</p></div>
      <div class="feature reveal"><div class="feature__icon">{IC['headset']}</div><h4>Answered phones</h4><p>One number, answered by the people who own the cars. No call centre, no hold music, no script.</p></div>
    </div>
  </div>
</section>"""

    team = f"""<section class="section">
  <div class="container booking">
    <div class="booking__copy reveal">
      <span class="eyebrow">The people</span>
      <h2>You will deal with us directly.</h2>
      <p>{B['name']} is owned and run locally. Bookings, handovers and returns are handled by the same small team, which is why the reviews keep naming the same people.</p>
      <p style="margin-top:14px">If something is wrong with the car, call. If you need an extra week, text. If you are not sure what to rent, ask and we will tell you what is actually on the lot rather than what is on a website.</p>
      <div class="hero__cta">
        <a class="btn btn--gold" href="tel:{B['phone_raw']}">{IC['phone']} {B['phone']}</a>
        <a class="btn btn--ghost" href="{B['ig']}" target="_blank" rel="noopener">{IC['ig']} @jcreliablerentals</a>
      </div>
    </div>
    <div class="social-grid social-grid--1">
      <a class="social-card reveal" href="{B['ig']}" target="_blank" rel="noopener"><span class="social-card__icon">{IC['ig']}</span><div><b>@jcreliablerentals</b><span>Official page · fleet drops &amp; offers</span></div></a>
      <a class="social-card reveal" href="{B['ig2']}" target="_blank" rel="noopener"><span class="social-card__icon">{IC['ig']}</span><div><b>@stay_true365</b><span>Owner's page · behind the lot</span></div></a>
      <a class="social-card reveal" href="{B['tiktok']}" target="_blank" rel="noopener"><span class="social-card__icon">{IC['tiktok']}</span><div><b>@stay_true365 on TikTok</b><span>Walkarounds &amp; customer handovers</span></div></a>
      <a class="social-card reveal" href="{B['facebook']}" target="_blank" rel="noopener"><span class="social-card__icon">{IC['fb']}</span><div><b>JC Reliable Rentals on Facebook</b><span>Reviews &amp; community posts</span></div></a>
    </div>
  </div>
</section>"""

    areas = "".join(f'<a class="loc-card reveal" href="contact.html"><div><b>{esc(n)}</b><span>{esc(s)}</span></div>{IC["arrow"]}</a>' for n, s, _ in LOCATIONS)
    area_sec = f"""<section class="section section--panel">
  <div class="container">
    {section_head("Service area", "Where we rent", "Pickup at the lot or delivery to your door.")}
    <div class="loc-grid">{areas}</div>
  </div>
</section>"""
    return hero + story + values + team + area_sec


# ---------------------------------------------------------------- FAQ page
def faq_body():
    tabs = "".join(f'<button class="{"is-on" if i==0 else ""}" data-panel="{g[1]}">{esc(g[0])}</button>' for i, g in enumerate(FAQS))
    panels = ""
    for i, (label, key, items) in enumerate(FAQS):
        qs = "".join(
            f"""<div class="faq-item"><button class="faq-q">{esc(q)}<i>+</i></button><div class="faq-a"><p>{esc(a)}</p></div></div>"""
            for q, a in items
        )
        panels += f'<div class="faq-panel {"is-on" if i==0 else ""}" id="{key}"><h3 style="font-size:17px;margin-bottom:6px">{esc(label)}</h3>{qs}</div>'
    hero = f"""<section class="page-hero">
  <div class="page-hero__media"><img src="assets/img/equinox.jpg" alt=""></div>
  <div class="container page-hero__inner">
    <div class="crumbs"><a href="index.html">Home</a> <span>/</span> <span>FAQ</span></div>
    <span class="eyebrow">Answers</span>
    <h1>Frequently asked questions</h1>
    <p>Rates, eligibility, mileage, delivery, insurance and long-term rentals. If your question is not here, text {B['phone']}.</p>
  </div>
</section>"""
    body = f"""<section class="section">
  <div class="container">
    <div class="faq-wrap">
      <div class="faq-tabs">{tabs}</div>
      <div>{panels}</div>
    </div>
  </div>
</section>"""
    return hero + body


# ---------------------------------------------------------------- CONTACT
def contact_body():
    hero = f"""<section class="page-hero">
  <div class="page-hero__media"><img src="assets/img/silverado.jpg" alt=""></div>
  <div class="container page-hero__inner">
    <div class="crumbs"><a href="index.html">Home</a> <span>/</span> <span>Contact</span></div>
    <span class="eyebrow">Get in touch</span>
    <h1>Contact &amp; booking</h1>
    <p>Call or text {B['phone']} for the fastest answer. The lot is open Monday to Friday 8 to 7, Saturday 9 to 1.</p>
  </div>
</section>"""

    cards = f"""<section class="section section--tight">
  <div class="container">
    <div class="seo-grid seo-grid--3">
      <a class="seo-card reveal" href="tel:{B['phone_raw']}"><div class="feature__icon">{IC['phone']}</div><h3>{B['phone']}</h3><p>Call or text. Fastest way to book, and the number that answers seven days a week.</p></a>
      <a class="seo-card reveal" href="tel:{B['lot_phone_raw']}"><div class="feature__icon">{IC['phone']}</div><h3>{B['lot_phone']}</h3><p>The Maple Heights lot line, for pickup questions and returns.</p></a>
      <a class="seo-card reveal" href="{B['maps']}" target="_blank" rel="noopener"><div class="feature__icon">{IC['pin']}</div><h3>15901 Broadway Ave</h3><p>Maple Heights, OH 44137. Open Mon–Fri 8–7, Sat 9–1, Sunday by appointment.</p></a>
    </div>
  </div>
</section>"""

    form = f"""<section class="section">
  <div class="container booking">
    <div class="booking__copy reveal">
      <span class="eyebrow">Reservation</span>
      <h2>Send a booking request</h2>
      <p>Fill this in and we will come back with the exact car and the out-the-door price. Nothing is charged online and nothing is held until you confirm.</p>
      <ul class="booking__list">
        <li>{IC['check']}<span>Same-day approval on a valid license and a payment method</span></li>
        <li>{IC['check']}<span>{B['deposit']} refundable deposit, no major credit check</span></li>
        <li>{IC['check']}<span>Delivery across Greater Cleveland, often the same day</span></li>
      </ul>
      <div class="hero__cta">
        <a class="btn btn--gold" href="https://wa.me/{B['whatsapp']}" target="_blank" rel="noopener">{IC['wa']} WhatsApp us</a>
        <a class="btn btn--ghost" href="tel:{B['phone_raw']}">{IC['phone']} Call now</a>
      </div>
    </div>
    <div class="form-card reveal">
      <h3>Booking request</h3>
      <p>Usually answered within the hour, seven days a week.</p>
      <form class="form-grid" data-request-form>
        <div class="field"><label for="c_name">Full name</label><input id="c_name" name="name" required placeholder="Your name"></div>
        <div class="field"><label for="c_phone">Phone</label><input id="c_phone" name="phone" required inputmode="tel" placeholder="(216) 000-0000"></div>
        <div class="field"><label for="c_email">Email</label><input id="c_email" name="email" type="email" placeholder="you@email.com"></div>
        <div class="field"><label for="c_type">Vehicle type</label>
          <select id="c_type" name="car_type"><option>Any available car</option><option>Economy / mid-size</option><option>Full-size sedan</option><option>SUV</option><option>Pickup truck</option><option>Luxury / Tesla</option><option>Exotic</option></select>
        </div>
        <div class="field"><label for="c_pickup">Pickup date</label><input id="c_pickup" name="pickup" type="date"></div>
        <div class="field"><label for="c_return">Return date</label><input id="c_return" name="return" type="date"></div>
        <div class="field field--full"><label for="c_loc">Pickup location</label>
          <select id="c_loc" name="location"><option>Maple Heights lot</option><option>Cleveland delivery</option><option>Akron</option><option>Other (tell us below)</option></select>
        </div>
        <div class="field field--full"><label for="c_notes">Notes</label><input id="c_notes" name="notes" placeholder="Gig driver, delivery address, anything we should know"></div>
        <div class="field field--full"><button class="btn btn--gold btn--wide" type="submit">Send request</button><p class="form-note">Opens WhatsApp with your details ready to send to {B['phone']}.</p><p class="form-status"></p></div>
      </form>
    </div>
  </div>
</section>"""

    info = f"""<section class="section section--panel" id="delivery">
  <div class="container">
    {section_head("Visit or delivery", "Locations &amp; hours", "")}
    <div class="docs">
      <div class="doc reveal">
        <h3>Maple Heights lot</h3>
        <p>15901 Broadway Ave, Maple Heights, OH 44137</p>
        <ul>
          {''.join(f'<li>{IC["clock"]}<span>{esc(d)}: <b style="color:#fff">{esc(h)}</b></span></li>' for d, h in B['hours'])}
          <li>{IC['phone']}<span>Lot line <b style="color:#fff">{B['lot_phone']}</b></span></li>
        </ul>
      </div>
      <div class="doc reveal">
        <h3>Delivery areas</h3>
        <p>Included on weekly and monthly rentals around Maple Heights and Cleveland.</p>
        <ul>
          {''.join(f'<li>{IC["pin"]}<span>{esc(n)} · {esc(s)}</span></li>' for n, s, _ in LOCATIONS[:6])}
        </ul>
      </div>
    </div>
  </div>
</section>"""
    return hero + cards + form + info


# ---------------------------------------------------------------- BLOG
def blog_body():
    hero = f"""<section class="page-hero">
  <div class="page-hero__media"><img src="assets/img/grandcherokee.jpg" alt=""></div>
  <div class="container page-hero__inner">
    <div class="crumbs"><a href="index.html">Home</a> <span>/</span> <span>Guides</span></div>
    <span class="eyebrow">Rental guides</span>
    <h1>Renting a car in Cleveland</h1>
    <p>Straight answers to the questions we get on the phone every week, written by the people who hand over the keys.</p>
  </div>
</section>"""

    cards = "".join(
        f"""<article class="post reveal"><a class="post__media" href="#{p[0]}"><img src="assets/img/{p[4]}.jpg" alt="{esc(p[2])}" loading="lazy"></a><div class="post__body"><span class="post__tag">{esc(p[1])}</span><h3><a href="#{p[0]}">{esc(p[2])}</a></h3><p>{esc(p[3])}</p><a class="link-arrow" href="#{p[0]}">Read {IC['arrow']}</a></div></article>"""
        for p in POSTS
    )
    grid = f'<section class="section section--tight"><div class="container"><div class="blog-grid">{cards}</div></div></section>'

    articles = ""
    for slug, tag, title, blurb, img, content in POSTS:
        articles += f"""<article class="section section--tight" id="{slug}" style="border-top:1px solid var(--line)">
  <div class="container" style="max-width:820px">
    <span class="eyebrow">{esc(tag)}</span>
    <h2 style="font-size:clamp(24px,3vw,34px)">{esc(title)}</h2>
    <img src="assets/img/{img}.jpg" alt="{esc(title)}" style="border-radius:16px;border:1px solid var(--line);margin:24px 0 28px">
    <div class="article" style="font-size:15px;line-height:1.8;color:#C6C6CC">{content}</div>
    <a class="link-arrow" href="#" data-book="" style="margin-top:26px">Book a car {IC['arrow']}</a>
  </div>
</article>"""
    return hero + grid + articles


# ---------------------------------------------------------------- write
PAGES = [
    ("index.html", "Car Rental Cleveland & Maple Heights | JC Reliable Rentals",
     "Clean, dependable car rental in Cleveland and Maple Heights OH. Daily from $50, weekly from $250, $150 refundable deposit, no major credit check. Call or text (330) 957-3558.",
     home_body),
    ("fleet.html", "Our Fleet | Car Rental Cleveland OH | JC Reliable Rentals",
     "18 vehicles: mid-size, full-size, SUV, pickup, Tesla, Mercedes and exotic. Daily, weekly and monthly rates with a $150 refundable deposit.",
     fleet_body),
    ("prices.html", "Car Rental Prices Cleveland | Daily, Weekly & Monthly | JC Reliable",
     "Published rates: from $45/day, $250/week, $825/month. $150 refundable deposit, no major credit check, maintenance included on long-term plans.",
     prices_body),
    ("about.html", "About JC Reliable Rentals | Cleveland Car Rental",
     "A local Cleveland rental operator on Broadway Ave in Maple Heights. 4.8 stars, 530+ Google reviews, no major credit check.",
     about_body),
    ("faq.html", "Car Rental FAQ Cleveland | JC Reliable Rentals",
     "Rates, eligibility, mileage, delivery, insurance and long-term rentals answered.",
     faq_body),
    ("contact.html", "Contact & Booking | JC Reliable Rentals Cleveland",
     "Call or text (330) 957-3558. Lot at 15901 Broadway Ave, Maple Heights OH 44137. Delivery across Greater Cleveland.",
     contact_body),
    ("blog.html", "Car Rental Guides Cleveland | JC Reliable Rentals",
     "How to rent with no credit check, gig driving on a weekly rental, and driving a rental through a Cleveland winter.",
     blog_body),
]

for fname, title, desc, fn in PAGES:
    page = fname.replace(".html", "")
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(shell(page, title, desc, fn()))
    print("wrote", fname)
print("done")
