"""Central business facts, pricing, brands, integrations, and Google Reviews config."""

BUSINESS = {
    "name": "USFix Appliance Repair",
    "legal_short": "USFix Appliance Repair",
    "site": "https://usfixservices.com",
    "phone_display": "(360) 836-0409",
    "phone_tel": "+13608360409",
    "email": "usfixrepair@gmail.com",
    "city": "Vancouver",
    "region": "WA",
    "country": "US",
    "service_line": "Serving Vancouver, WA & Clark County",
    "hours": [
        ("Monday", "07:00", "18:00"),
        ("Tuesday", "07:00", "18:00"),
        ("Wednesday", "07:00", "18:00"),
        ("Thursday", "07:00", "18:00"),
        ("Friday", "07:00", "18:00"),
        ("Saturday", "09:00", "16:00"),
    ],
    "hours_text": "Monday–Friday 7:00 AM–6:00 PM, Saturday 9:00 AM–4:00 PM. Sunday closed.",
    "hours_short": "Mon–Fri 7 AM–6 PM · Sat 9 AM–4 PM",
    "maps": "https://maps.app.goo.gl/Eobbapd2PSBbs83U6",
    "facebook": "https://www.facebook.com/usfixappliancerepair/",
    "instagram": "https://www.instagram.com/usfixappliance/",
    "price_range": "$$",
    "diagnostic_fee": 99,
    "diagnostic_tagline": "$99 Diagnostic Fee — Applied Toward Your Approved Repair",
    "diagnostic_note": "The $99 diagnostic fee covers the service call, on-site inspection, testing, and upfront repair estimate for any supported residential appliance, including luxury and built-in brands. It is applied toward your approved repair and is not the total repair price.",
    "warranty": "USFix Appliance Repair provides a limited warranty on labor and on parts supplied for your specific repair. Coverage terms are explained clearly before work begins.",
    "availability": "Same-day or next-day appointments may be available depending on the schedule, service address, and appliance.",
    "ga4": "G-9TWV7M6K7K",
    "booking_url": "https://book.housecallpro.com/book/USFix-Appliance-Repair/a7887f5e7b9549af998fcdce1373dd1c?v2=true",
    "booking_script": "https://online-booking.housecallpro.com/script.js?token=a7887f5e7b9549af998fcdce1373dd1c&orgName=USFix-Appliance-Repair",
    "booking_token": "a7887f5e7b9549af998fcdce1373dd1c",
    "booking_org": "USFix-Appliance-Repair",
    "lead_url": "https://book.housecallpro.com/lead-form/USFix-Appliance-Repair/09d48ba63c374844aab3884e54e669f4",
    "lead_token": "09d48ba63c374844aab3884e54e669f4",
    "logo": "/images/logo-original_213713b6.png",
    "last_updated": "2026-12-18",
    # Google reviews. Leave these empty until the owner copies verified data
    # from the live Google Business Profile. Never invent a rating or a quote.
    # review_rating: number such as 4.9
    # review_count: integer
    # REVIEWS entries: author, rating, date, text, and optional service/area keys
    "review_rating": None,
    "review_count": None,
}

# Verified Google Business Profile reviews.
# Each entry should be copied verbatim from Google Business Profile with:
# {
#     "author": "Reviewer Name",
#     "rating": 5,
#     "date": "2026-11-15",
#     "text": "Verbatim customer review text from Google Business Profile.",
#     "service": "refrigerator",  # optional: matches appliance or luxury brand key
#     "area": "vancouver",        # optional: matches area key
# }
REVIEWS: list[dict] = []

# Confirmed supported residential appliance brands.
BRANDS = [
    {"name": "Sub-Zero", "slug": "sub-zero-appliance-repair", "tier": "luxury", "appliances": ["refrigerator", "freezer", "built-in refrigerator"]},
    {"name": "Wolf", "slug": "wolf-appliance-repair", "tier": "luxury", "appliances": ["oven", "range", "cooktop"]},
    {"name": "Viking", "slug": "viking-appliance-repair", "tier": "luxury", "appliances": ["refrigerator", "freezer", "oven", "range", "cooktop", "dishwasher"]},
    {"name": "Thermador", "slug": "thermador-appliance-repair", "tier": "luxury", "appliances": ["refrigerator", "freezer", "oven", "range", "cooktop", "dishwasher"]},
    {"name": "GE Monogram", "slug": "ge-monogram-appliance-repair", "tier": "luxury", "appliances": ["refrigerator", "freezer", "oven", "range", "cooktop", "dishwasher"]},
    {"name": "JennAir", "slug": "jenn-air-appliance-repair", "tier": "luxury", "appliances": ["oven", "range"]},
    {"name": "Whirlpool", "slug": "whirlpool-appliance-repair", "tier": "major", "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "Maytag", "slug": "maytag-appliance-repair", "tier": "major", "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range"]},
    {"name": "KitchenAid", "slug": "kitchenaid-appliance-repair", "tier": "major", "appliances": ["refrigerator", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "GE Appliances", "slug": "ge-appliance-repair", "tier": "major", "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "Samsung", "slug": "samsung-appliance-repair", "tier": "major", "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "LG", "slug": "lg-appliance-repair", "tier": "major", "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "Bosch", "slug": "bosch-appliance-repair", "tier": "major", "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "Frigidaire", "slug": "frigidaire-appliance-repair", "tier": "major", "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "Electrolux", "slug": "electrolux-appliance-repair", "tier": "major", "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range"]},
    {"name": "Kenmore", "slug": "kenmore-appliance-repair", "tier": "major", "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range"]},
    {"name": "Speed Queen", "slug": "speed-queen-appliance-repair", "tier": "major", "appliances": ["washer", "dryer"]},
    {"name": "Amana", "slug": "amana-appliance-repair", "tier": "major", "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "range"]},
    {"name": "Hotpoint", "slug": "hotpoint-appliance-repair", "tier": "major", "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range"]},
    {"name": "Haier", "slug": "haier-appliance-repair", "tier": "major", "appliances": ["refrigerator", "freezer", "washer", "dryer"]},
    {"name": "Thor Kitchen", "slug": "thor-kitchen-appliance-repair", "tier": "major", "appliances": ["oven", "range", "cooktop", "dishwasher"]},
    {"name": "Miele", "slug": "miele-appliance-repair", "tier": "high-end", "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "Fisher & Paykel", "slug": "fisher-paykel-appliance-repair", "tier": "high-end", "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "Dacor", "slug": "dacor-appliance-repair", "tier": "high-end", "appliances": ["refrigerator", "dishwasher", "oven", "range", "cooktop"]},
    {"name": "Liebherr", "slug": "liebherr-appliance-repair", "tier": "high-end", "appliances": ["refrigerator", "freezer"]},
]
