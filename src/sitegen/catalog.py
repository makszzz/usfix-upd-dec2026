"""Appliances, service areas, and indexable local appliance-city combinations."""

from __future__ import annotations

AREAS = [
    {
        "key": "vancouver",
        "name": "Vancouver",
        "slug": None,
        "kind": "city",
        "county": "Clark County",
        "primary": True,
        "image": "IMG_1667_8a87f9dd",
        "alt": "Built-in Sub-Zero refrigerator and Wolf range during residential service in Vancouver, WA",
        "summary": "Vancouver is the home market for USFix Appliance Repair. Visits are scheduled in your home across the city. Please call before you need service — we are not a walk-in parts counter.",
        "detail": "From historic homes near Hough and Arnada to modern kitchens in Fisher's Landing, Cascade Park, and East Vancouver, our technicians diagnose standard and luxury household appliances on site and provide an upfront estimate before any approved repair begins.",
        "housing": "Vancouver neighborhoods span mid-century homes with classic freestanding laundry rooms and newer East Vancouver kitchens equipped with built-in French-door refrigerators, double wall ovens, and pro-style gas ranges.",
    },
    {
        "key": "camas",
        "name": "Camas",
        "slug": "appliance-repair-camas-wa",
        "kind": "city",
        "county": "Clark County",
        "primary": True,
        "image": "usfix-dishwasher-pump",
        "alt": "Dishwasher sump and pump exposed during a residential service visit",
        "summary": "USFix Appliance Repair schedules in-home visits across Camas, including Prune Hill, Lacamas Shores, Grass Valley, and downtown Camas.",
        "detail": "Camas appointments cover refrigerators, freezers, washers, dryers, dishwashers, ovens, ranges, stoves, and cooktops. Everyday brands and high-end appliances use the same flat $99 diagnostic fee, applied toward an approved repair.",
        "housing": "Service in Camas is in the home. Built-in appliances are handled with floor protection so cabinets and finished floors stay intact.",
    },
    {
        "key": "washougal",
        "name": "Washougal",
        "slug": "appliance-repair-washougal-wa",
        "kind": "city",
        "county": "Clark County",
        "primary": True,
        "image": "usfix-dishwasher-side",
        "alt": "Built-in stainless dishwasher pulled onto a protective floor mat for residential repair",
        "summary": "Washougal homeowners rely on USFix Appliance Repair for scheduled in-home service along the eastern Clark County corridor from Washougal River neighborhoods to hillside homes east of Camas.",
        "detail": "Our technicians dispatch directly from Vancouver with diagnostic tools and commonly needed replacement components. Whether you need a refrigerator, washer, dryer, dishwasher, or luxury kitchen range diagnosed, our flat $99 diagnostic fee applies toward your approved repair.",
        "housing": "Washougal homes include established river-valley properties and hillside custom builds with dedicated upright freezers, high-capacity laundry pairs, and upgraded stainless kitchen packages.",
    },
    {
        "key": "battle-ground",
        "name": "Battle Ground",
        "slug": "appliance-repair-battle-ground-wa",
        "kind": "city",
        "county": "Clark County",
        "primary": True,
        "image": "usfix-dryer-drum-service",
        "alt": "Technician inspecting a stainless steel residential dryer drum and blower assembly",
        "summary": "USFix Appliance Repair dispatches residential technicians north from Vancouver to Battle Ground neighborhoods, subdivisions, and surrounding rural-residential properties.",
        "detail": "Battle Ground visits cover refrigerators, freezers, laundry, dishwashers, and cooking appliances. We diagnose the fault on site, explain repair versus replacement, and apply the $99 diagnostic fee toward an approved repair.",
        "housing": "Appointments are in the home, including houses on larger lots north of Vancouver. Tell us the appliance and the address when you book.",
    },
    {
        "key": "ridgefield",
        "name": "Ridgefield",
        "slug": "appliance-repair-ridgefield-wa",
        "kind": "city",
        "county": "Clark County",
        "primary": True,
        "image": "usfix-washer-front-service",
        "alt": "Front-load washer opened for a residential diagnostic visit",
        "summary": "USFix Appliance Repair provides scheduled in-home diagnostics and repair throughout Ridgefield, from downtown to newer neighborhoods along the north I-5 corridor.",
        "detail": "Ridgefield visits cover kitchen and laundry appliances at the flat $99 diagnostic fee, applied toward an approved repair. We confirm the arrival window after you book.",
        "housing": "The same refrigerator, laundry, dishwasher, and cooking service is available in Ridgefield homes. We do not describe what any particular neighborhood owns.",
    },
    {
        "key": "la-center",
        "name": "La Center",
        "slug": "appliance-repair-la-center-wa",
        "kind": "city",
        "county": "Clark County",
        "primary": True,
        "image": "usfix-wall-oven-lift",
        "alt": "Built-in double wall oven safely positioned on a rolling lift during residential repair",
        "summary": "Homeowners in La Center can schedule full-service residential appliance repair with USFix Appliance Repair, dispatched along our north Clark County route from Vancouver.",
        "detail": "We service refrigerators, standalone freezers, washers, dryers, dishwashers, ovens, ranges, stoves, cooktops, and luxury brands across La Center. Appointments are confirmed by our Vancouver office with clear arrival windows and our flat $99 diagnostic fee applied toward approved repairs.",
        "housing": "La Center residences range from town neighborhoods near the East Fork Lewis River to acreage homes that rely heavily on dependable deep freezers, electric and propane/gas ranges, and durable washers.",
    },
    {
        "key": "hazel-dell",
        "name": "Hazel Dell",
        "slug": "appliance-repair-hazel-dell-wa",
        "kind": "community",
        "county": "Clark County",
        "primary": True,
        "image": "usfix-washer-front-service",
        "alt": "Technician servicing a front-load stacked residential washer",
        "summary": "Hazel Dell sits just north of Vancouver along the I-5 and Highway 99 corridor, allowing convenient scheduling for residential kitchen and laundry appliance repairs.",
        "detail": "We work on everyday household brands like Whirlpool, GE, LG, Samsung, Maytag, Bosch, Frigidaire, Kenmore, and Speed Queen as well as luxury brands throughout Hazel Dell. Every repair starts with a thorough on-site diagnosis and an upfront price before work begins.",
        "housing": "Hazel Dell features established ranch homes, remodeled kitchens, and townhomes where compact stacked laundry pairs, built-in dishwashers, and freestanding gas or electric ranges see daily use.",
    },
    {
        "key": "salmon-creek",
        "name": "Salmon Creek",
        "slug": "appliance-repair-salmon-creek-wa",
        "kind": "community",
        "county": "Clark County",
        "primary": True,
        "image": "usfix-fridge-kitchenaid",
        "alt": "Stainless steel multi-door French-door refrigerator on a protective mat during service",
        "summary": "USFix Appliance Repair serves Salmon Creek homes between Hazel Dell and Ridgefield with scheduled diagnostics and repair for standard and luxury residential appliances.",
        "detail": "From multi-door refrigerators and quiet Bosch or KitchenAid dishwashers to stacked front-load washers and pro-style gas ranges, our technicians test components accurately on site and apply the flat $99 diagnostic fee toward any approved repair.",
        "housing": "Salmon Creek neighborhoods include well-kept family subdivisions and hillside homes with remodeled kitchens, built-in ovens, high-efficiency front-load laundry rooms, and premium refrigeration.",
    },
    {
        "key": "orchards",
        "name": "Orchards",
        "slug": "appliance-repair-orchards-wa",
        "kind": "community",
        "county": "Clark County",
        "primary": True,
        "image": "usfix-lg-gas-range",
        "alt": "Stainless steel double-oven gas range being diagnosed in a residential kitchen",
        "summary": "Orchards, in northeast Vancouver near SR 503, is part of our regular Clark County service area for scheduled in-home appliance repair.",
        "detail": "Orchards homeowners call USFix for fast, straightforward diagnostics on refrigerators, washers, dryers, dishwashers, ovens, ranges, stoves, and cooktops. Our flat $99 diagnostic fee covers every supported brand and is credited toward your approved repair.",
        "housing": "Orchards neighborhoods contain a high concentration of family single-family homes and newer developments equipped with French-door refrigerators, slide-in gas or electric ranges, and top- or front-load laundry pairs.",
    },
    # Additional Clark & Cowlitz County communities with preserved indexed pages
    {
        "key": "felida",
        "name": "Felida",
        "slug": "appliance-repair-felida-wa",
        "kind": "community",
        "county": "Clark County",
        "primary": False,
        "image": "usfix-dryer-drum-service",
        "alt": "Dryer drum and blower inspected during a residential service visit",
        "summary": "USFix Appliance Repair serves Felida in northwest Clark County, between Salmon Creek and Ridgefield, by scheduled in-home appointment.",
        "detail": "Felida service covers the same residential appliances as the rest of Clark County, at the flat $99 diagnostic fee applied toward an approved repair.",
        "housing": "Visits are in the home. We schedule from the address and the appliance, not from a storefront in Felida.",
    },
    {
        "key": "brush-prairie",
        "name": "Brush Prairie",
        "slug": "appliance-repair-brush-prairie-wa",
        "kind": "community",
        "county": "Clark County",
        "primary": False,
        "image": "usfix-cooktop-gas-flames",
        "alt": "Five-burner stainless gas cooktop serviced and tested with even blue flames",
        "summary": "Brush Prairie homeowners in northeast Clark County can schedule residential appliance repair with USFix Appliance Repair, dispatched from Vancouver.",
        "detail": "Tell our office your appliance type and address when booking so we can coordinate your visit along our northeast Clark County route. Every supported brand uses our flat $99 diagnostic fee, applied toward an approved repair.",
        "housing": "Brush Prairie properties span newer suburban neighborhoods and larger acreage homes with full kitchens, utility-room freezers, and heavy-use washers and dryers.",
    },
    {
        "key": "hockinson",
        "name": "Hockinson",
        "slug": "appliance-repair-hockinson-wa",
        "kind": "community",
        "county": "Clark County",
        "primary": False,
        "image": "usfix-range-radiant-elem",
        "alt": "Electric range surface element exposed during residential service",
        "summary": "USFix Appliance Repair schedules in-home service for Hockinson in northeast Clark County.",
        "detail": "Hockinson appointments cover everyday kitchen and laundry appliances and high-end models we service. Same-day or next-day visits may be available depending on the route, and the $99 diagnostic fee applies toward approved repairs.",
        "housing": "Service is in the home. Bring the appliance type and the address when you call or book online.",
    },
    {
        "key": "five-corners",
        "name": "Five Corners",
        "slug": "appliance-repair-five-corners-wa",
        "kind": "community",
        "county": "Clark County",
        "primary": False,
        "image": "usfix-lg-washer-pair",
        "alt": "Front-load washer and dryer pair in a residential laundry room",
        "summary": "Five Corners is part of our Vancouver service area, with scheduled in-home visits for kitchens and laundry rooms.",
        "detail": "Homeowners in Five Corners receive the same upfront diagnostic process, $99 flat diagnostic fee applied toward approved repairs, and limited repair warranty used across all of Vancouver and Clark County.",
        "housing": "Five Corners includes busy family neighborhoods with freestanding refrigerators, electric and gas ranges, built-in dishwashers, and front- or top-load laundry equipment.",
    },
    {
        "key": "yacolt",
        "name": "Yacolt",
        "slug": "appliance-repair-yacolt-wa",
        "kind": "town",
        "county": "Clark County",
        "primary": False,
        "image": "usfix-freezer-evap-coil",
        "alt": "Freezer evaporator coil before and after defrost system service",
        "summary": "USFix Appliance Repair schedules residential visits to Yacolt in northeast Clark County along our north-county service routes from Vancouver.",
        "detail": "Call (360) 836-0409 or book online so our office can confirm your Yacolt address and next available route window. Our flat $99 diagnostic fee applies toward approved repairs.",
        "housing": "Yacolt homes rely on dependable refrigeration, standalone freezers, laundry equipment, and kitchen ranges where an accurate first-visit diagnosis saves repeat trips.",
    },
    {
        "key": "woodland",
        "name": "Woodland",
        "slug": "appliance-repair-woodland-wa",
        "kind": "city",
        "county": "Cowlitz County",
        "primary": False,
        "image": "usfix-lg-fridge-kitchen",
        "alt": "Stainless steel French-door refrigerator in a residential kitchen",
        "summary": "Woodland sits just north of Clark County in Cowlitz County along I-5, and USFix Appliance Repair schedules residential visits there from our Vancouver base.",
        "detail": "Call or book online with your Woodland address and appliance details so our office can confirm scheduling along the north I-5 route past Ridgefield and La Center. Our flat $99 diagnostic fee applies toward an approved repair.",
        "housing": "Woodland residential neighborhoods and riverfront homes use standard and built-in refrigerators, freezers, dishwashers, laundry pairs, and cooking appliances.",
    },
]

APPLIANCES = [
    {
        "key": "refrigerator",
        "name": "Refrigerator",
        "nav": "Refrigerator Repair",
        "slug": "refrigerator-repair-vancouver-wa",
        "prefix": "refrigerator",
        "image": "usfix-fridge-kitchenaid",
        "secondary_image": "usfix-kitchenaid-fridge-job",
        "alt": "Stainless steel French-door refrigerator positioned on a floor protector mat during residential service",
        "secondary_alt": "Interior disassembly and completed service of a stainless residential French-door refrigerator",
        "card": "Warm compartments, ice maker failures, water leaks, heavy frost, and compressor or sealed-system diagnostics.",
        "price": "$275–$1,500+",
        "types": [
            "French-door refrigerators",
            "Side-by-side refrigerators",
            "Bottom-freezer and top-freezer refrigerators",
            "Built-in and integrated column refrigerators",
            "Luxury refrigeration including Sub-Zero, Viking, Thermador, and GE Monogram",
        ],
        "symptoms": [
            "Fresh food section warm while freezer runs",
            "Neither compartment cooling properly",
            "Water pooling under drawers or on the kitchen floor",
            "Ice maker stopped producing or leaking",
            "Excessive frost on evaporator panels",
            "Loud buzzing, clicking, or fan noises",
            "Compressor running continuously",
            "Damaged door gaskets or alignment issues",
        ],
        "brands": ["Sub-Zero", "Viking", "Thermador", "GE Monogram", "LG", "Samsung", "Whirlpool", "KitchenAid", "GE", "Frigidaire", "Maytag", "Bosch", "Electrolux", "Kenmore"],
        "intro": [
            "When a refrigerator stops holding safe temperatures, protecting your groceries and preventing water damage to kitchen flooring become urgent priorities. USFix Appliance Repair provides prompt residential refrigerator diagnostics and repair throughout Vancouver, WA and Clark County.",
            "Our technician tests airflow, fans, thermistors, defrost components, controls, and sealed-system performance on site, then gives you a clear explanation and upfront repair estimate before any work starts. Every residential refrigerator — including built-in luxury models — is covered by our flat $99 diagnostic fee, applied toward your approved repair.",
        ],
        "situations": [
            "A refrigerator that runs continuously but stays warm often points to restricted airflow, a failed evaporator or condenser fan, a control board fault, or a sealed-system problem. Sealed-system and refrigerant work require specialized gauges and recovery tools and should never be attempted as a DIY fix.",
            "Water under crisper drawers or leaking onto hardwood flooring typically stems from a clogged defrost drain, a cracked water inlet valve, or a failing ice maker assembly. If water is actively leaking, shutting off the dedicated ice-maker valve behind or under the sink helps limit floor damage until our technician arrives.",
            "Typical residential refrigerator repairs in Vancouver range from $275 to $1,500 or more depending on the failed component, brand, and whether sealed-system or compressor work is required. This range is for planning only — your exact quote is provided after diagnosis.",
        ],
        "faqs": [
            ("How much does refrigerator repair cost in Vancouver, WA?", "Most residential refrigerator repairs fall between $275 and $1,500+, depending on the brand, failed component, and parts required. Our flat $99 diagnostic fee covers the inspection and is applied toward your approved repair."),
            ("What is the diagnostic fee for Sub-Zero or built-in refrigerators?", "We charge a flat $99 diagnostic fee for all supported residential refrigerators, including Sub-Zero, Viking, Thermador, and GE Monogram built-in models. The $99 fee is applied toward your approved repair."),
            ("Why is my refrigerator running constantly without cooling?", "Common causes include blocked condenser coils, a failed evaporator fan, a defrost system failure icing over the coils, a control fault, or a sealed-system leak. On-site testing isolates the exact component before any part is ordered."),
            ("Should I keep the doors closed while waiting for service?", "Yes. Keeping refrigerator and freezer doors closed preserves remaining cold air and protects food longer. Move sensitive perishables to a secondary fridge or cooler if temperatures rise."),
        ],
    },
    {
        "key": "freezer",
        "name": "Freezer",
        "nav": "Freezer Repair",
        "slug": "freezer-repair-vancouver-wa",
        "prefix": "freezer",
        "image": "usfix-freezer-evap-coil",
        "secondary_image": "IMG_1721_cebb78a9",
        "alt": "Freezer evaporator coil before and after professional defrost system repair",
        "secondary_alt": "Heavy frost accumulation inside a residential freezer compartment prior to diagnosis",
        "card": "Upright freezers, chest freezers, built-in freezer columns, and defrost or temperature failures.",
        "price": "Quoted after diagnosis (combo units: $275–$1,500+)",
        "types": [
            "Upright residential freezers",
            "Garage and utility-room chest freezers",
            "Built-in freezer columns (Sub-Zero, Viking, Thermador, GE Monogram)",
            "Bottom-drawer and side-by-side refrigerator freezer compartments",
        ],
        "symptoms": [
            "Freezer warming above 0°F or thawing food",
            "Heavy frost or ice sheet buildup on interior walls",
            "Evaporator fan rattling, squealing, or stopped",
            "Door gasket failing to seal tightly",
            "Clicking relay or compressor failing to start",
            "Water refreezing on the bottom floor of the freezer",
        ],
        "brands": ["Sub-Zero", "Viking", "Thermador", "GE Monogram", "Frigidaire", "GE", "Whirlpool", "Maytag", "KitchenAid", "Kenmore", "LG", "Samsung", "Bosch"],
        "intro": [
            "A failing standalone freezer or built-in freezer column puts hundreds of dollars of frozen food at risk. USFix Appliance Repair diagnoses residential upright freezers, chest freezers, built-in columns, and refrigerator freezer sections across Vancouver, WA and Clark County.",
            "Every residential freezer visit uses our flat $99 diagnostic fee — applied toward your approved repair — including luxury built-in Sub-Zero, Viking, Thermador, and GE Monogram columns. Please note that we service residential equipment only (no commercial walk-in freezers).",
        ],
        "situations": [
            "Thick frost across the back panel often traces back to a failed defrost heater, defrost thermostat, bi-metal limit, or control board rather than a bad compressor. Replacing the failed defrost component restores proper airflow and temperature stability.",
            "Garage chest and upright freezers in Clark County also face wide winter-to-summer ambient swings that can confuse thermostats or strain start relays. Our technician measures compressor amp draw, thermistor resistance, and fan operation to confirm the exact failure.",
            "Keep the freezer lid or door closed as much as possible before your appointment. Standalone freezer repair pricing is quoted clearly after diagnosis; when the freezer is part of a refrigerator, typical planning ranges follow $275–$1,500+.",
        ],
        "faqs": [
            ("Do you repair standalone upright and chest freezers?", "Yes. We repair residential upright freezers, chest freezers, built-in freezer columns, and refrigerator freezer sections throughout Vancouver and Clark County. We do not service commercial walk-in freezers."),
            ("What is the diagnostic fee for freezer repair?", "Our diagnostic fee is a flat $99 for all supported residential freezers, including Sub-Zero, Viking, Thermador, and GE Monogram columns, and is applied toward your approved repair."),
            ("Why is ice building up on the bottom of my freezer?", "A frozen or blocked defrost drain line commonly sends defrost water onto the freezer floor where it refreezes into a solid sheet. Clearing the drain path and verifying defrost components prevents it from returning."),
            ("Is it worth repairing an older upright freezer?", "Often yes when the cabinet and sealed system are intact and the failure is a thermostat, start relay, gasket, or defrost component. We give you a clear repair quote after diagnosis so you can compare comfortably."),
        ],
    },
    {
        "key": "washer",
        "name": "Washer",
        "nav": "Washer Repair",
        "slug": "washer-repair-vancouver-wa",
        "prefix": "washer",
        "image": "usfix-washer-front-service",
        "secondary_image": "usfix-washer-whirlpool-diag",
        "alt": "USFix technician servicing a front-load stacked washing machine door boot and drain assembly",
        "secondary_alt": "Front-load Whirlpool washer top panel opened during diagnostic testing",
        "card": "Drain failures, spin issues, door-boot leaks, loud bearings, error codes, and heavy vibration.",
        "price": "$225–$475+",
        "types": [
            "Front-load high-efficiency washing machines",
            "Top-load agitator and impeller washers",
            "Stacked washer-dryer laundry towers",
            "Heavy-duty residential washers including Speed Queen",
        ],
        "symptoms": [
            "Standing water left in the drum (not draining)",
            "Clothes coming out soaking wet (not spinning)",
            "Water leaking from the door boot, hoses, or base",
            "Excessive shaking, banging, or walking during spin",
            "Door or lid lock stuck closed or refusing to latch",
            "Washer stopping mid-cycle or displaying error codes",
            "Failing to fill with hot or cold water",
        ],
        "brands": ["Whirlpool", "Maytag", "LG", "Samsung", "GE", "Speed Queen", "Bosch", "Electrolux", "Frigidaire", "Kenmore"],
        "intro": [
            "A washing machine that stops draining, locks clothes inside, or leaks onto your laundry-room floor disrupts the whole household. USFix Appliance Repair diagnoses front-load, top-load, and stacked residential washers across Vancouver, WA and Clark County.",
            "Our technician tests drain pumps, water inlet valves, door locks, drive motors, suspension rods, and control boards on site before giving you an upfront estimate. Our flat $99 diagnostic fee is applied toward your approved repair.",
        ],
        "situations": [
            "If your washer is actively leaking, turn off the hot and cold supply valves behind the unit if you can reach them safely and avoid removing cabinet panels. Leaving the appliance assembled allows faster, safer electrical and leak testing.",
            "Front-load washers frequently fail from coin-trapped drain pumps, torn door boot bellows, worn shock absorbers, or faulty door-lock switches. Top-load units often see lid-switch faults, worn suspension rods causing out-of-balance errors, or actuator/belt failures.",
            "Published residential washer repair ranges in Vancouver typically run $225–$475+, depending on the component and brand. We explain whether a repair makes sense compared to replacement before you approve any work.",
        ],
        "faqs": [
            ("How much does washing machine repair cost in Vancouver, WA?", "Typical washer repairs range from $225 to $475+, depending on the brand and failed part. Our $99 diagnostic fee covers the inspection and is applied toward your approved repair."),
            ("Do you repair Speed Queen and stacked front-load washers?", "Yes. We service Speed Queen, LG, Samsung, Whirlpool, Maytag, GE, Bosch, Electrolux, Frigidaire, and Kenmore residential washers, including stacked front-load laundry setups."),
            ("Why won't my washer spin or drain?", "A jammed or burned-out drain pump, blocked drain hose, faulty lid or door lock switch, or drive system fault are the most frequent culprits. On-site diagnostics pinpoint the exact part before replacement."),
            ("Should I try to force open a locked washer door?", "No. Forcing a locked door latch usually breaks the handle or lock mechanism and can spill trapped water. Call us to diagnose the drain and lock circuit safely."),
        ],
    },
    {
        "key": "dryer",
        "name": "Dryer",
        "nav": "Dryer Repair",
        "slug": "dryer-repair-vancouver-wa",
        "prefix": "dryer",
        "image": "usfix-dryer-drum-service",
        "secondary_image": "usfix-dryer-clamp-meter",
        "alt": "Technician inspecting a stainless steel residential dryer drum and blower assembly",
        "secondary_alt": "Technician testing a stacked Samsung dryer heating and blower circuit with a clamp multimeter",
        "card": "No heat, long dry times, squealing rollers, snapped belts, and overheating or burning-smell diagnostics.",
        "price": "$225–$375+",
        "types": [
            "Residential electric dryers",
            "Residential gas dryers",
            "Front-load and stacked laundry-center dryers",
            "Heavy-duty residential dryers including Speed Queen",
        ],
        "symptoms": [
            "Drum tumbles with no heat",
            "Clothes take two or three cycles to dry",
            "Squealing, thumping, or grinding drum noises",
            "Drum not turning when the motor hums",
            "Burning smell or abnormally hot cabinet",
            "Dryer shutting off early or failing to start",
        ],
        "brands": ["Whirlpool", "Maytag", "LG", "Samsung", "GE", "Speed Queen", "Bosch", "Electrolux", "Frigidaire", "Kenmore"],
        "intro": [
            "A dryer that stops heating or starts making loud grinding noises brings laundry day to a halt — and overheating or burning smells are genuine safety concerns. USFix Appliance Repair repairs residential electric and gas dryers across Vancouver, WA and Clark County.",
            "Our technician tests heating elements, gas valve coils, igniters, thermal fuses, moisture sensors, drive belts, and drum support rollers safely on site. Every dryer visit is covered by our flat $99 diagnostic fee, applied toward your approved repair.",
        ],
        "situations": [
            "If you smell burning lint, rubber, or electrical odor, stop using the dryer immediately. Running an overheating dryer or one with a failing idler pulley or restricted airflow creates a serious fire risk.",
            "If you ever smell natural gas or propane near a gas dryer, leave the home immediately and contact your gas utility before scheduling appliance repair. Once the home is cleared safe, we diagnose gas igniters, flame sensors, and gas valve solenoids safely.",
            "Typical dryer repairs in Vancouver run $225–$375+, covering common heating element replacements, drum roller/belt/pulley rebuild kits, thermal cutoffs, and gas ignition repairs. Exact pricing is confirmed after diagnosis.",
        ],
        "faqs": [
            ("How much does dryer repair cost in Vancouver, WA?", "Most residential dryer repairs range from $225 to $375+, depending on whether the fault involves a heating element, gas ignition coils, drive belt and rollers, or a control board. Our $99 diagnostic fee is applied toward approved repairs."),
            ("What should I do if my dryer smells like something is burning?", "Turn the dryer off immediately and unplug it or switch off its breaker if safe to do so. Do not run additional test cycles. Schedule a professional inspection right away."),
            ("Do you repair both gas and electric dryers?", "Yes. We service residential electric and gas dryers across Whirlpool, LG, Samsung, Maytag, GE, Speed Queen, Bosch, Electrolux, Frigidaire, and Kenmore."),
            ("Why does my dryer run hot but take multiple cycles to dry?", "Restricted exhaust airflow through the dryer housing or household vent duct traps moist air inside the drum and often blows thermal cutoffs. Our diagnostic checks both the dryer's heating circuit and airflow path."),
        ],
    },
    {
        "key": "dishwasher",
        "name": "Dishwasher",
        "nav": "Dishwasher Repair",
        "slug": "dishwasher-repair-vancouver-wa",
        "prefix": "dishwasher",
        "image": "usfix-dishwasher-pump",
        "secondary_image": "usfix-dishwasher-drawer",
        "alt": "Built-in residential dishwasher positioned on a protective blanket for pump and valve replacement",
        "secondary_alt": "Built-in dishwasher drawer removed onto floor protection for drain and motor diagnostics",
        "card": "Standing water, poor cleaning, floor leaks, broken door latches, and quiet built-in luxury models.",
        "price": "$225–$375+",
        "types": [
            "Built-in under-counter residential dishwashers",
            "Panel-ready and stainless-tub dishwashers",
            "Luxury dishwashers including Bosch, Thermador, Viking, and GE Monogram",
            "Dishwasher drawer units",
        ],
        "symptoms": [
            "Standing water remaining in the bottom tub",
            "Dishes coming out cloudy, greasy, or unwashed",
            "Water leaking beneath the door or onto cabinets",
            "Dishwasher refusing to start or finish a cycle",
            "Door latch or soap dispenser failing to close",
            "Humming circulation pump or grinding drain pump",
            "Error codes or flashing panel lights",
        ],
        "brands": ["Bosch", "Thermador", "Viking", "GE Monogram", "KitchenAid", "Whirlpool", "GE", "LG", "Samsung", "Maytag", "Frigidaire", "Electrolux", "Kenmore"],
        "intro": [
            "A leaking dishwasher can quietly warp hardwood flooring and subfloors before you notice a puddle, while a unit that won't drain or clean leaves dirty dishes piling up. USFix Appliance Repair repairs built-in and luxury residential dishwashers throughout Vancouver, WA and Clark County.",
            "We protect your floors and cabinetry while pulling units for under-tub pump, inlet valve, heating element, and seal diagnostics. Our flat $99 diagnostic fee applies to every supported brand — including Bosch, Thermador, Viking, and GE Monogram — and is credited toward your approved repair.",
        ],
        "situations": [
            "Standing water typically traces to a failed drain pump, kinked drain hose, clogged sump check valve, or a blocked garbage-disposal knockout connection. While rinsing an accessible mesh filter per your owner's manual is fine, pump disassembly and electrical testing belong to a technician.",
            "Poor washing performance is often caused by a failing circulation wash motor, low water fill from a weak inlet valve, a clogged spray arm manifold, or a heating element that no longer raises wash temperatures.",
            "Typical dishwasher repairs in Vancouver range from $225 to $375+, confirmed with a transparent quote after diagnosis. We service residential dishwashers only.",
        ],
        "faqs": [
            ("How much does dishwasher repair cost in Vancouver, WA?", "Most residential dishwasher repairs fall between $225 and $375+, depending on the brand and required parts. Our flat $99 diagnostic fee is applied toward your approved repair."),
            ("Do you repair Bosch, Thermador, Viking, and GE Monogram dishwashers?", "Yes. We service quiet European and luxury built-in dishwashers alongside Whirlpool, KitchenAid, GE, LG, Samsung, Maytag, Frigidaire, Electrolux, and Kenmore — all under the same $99 flat diagnostic fee."),
            ("Why is my dishwasher leaking from the bottom of the door?", "Worn door gaskets, misaligned latches, cracked lower spray arms throwing water against the seal, or overfilling from a sticking float or water valve are common causes. Stop running cycles until inspected to protect your flooring."),
            ("Is it worth repairing a dishwasher instead of replacing it?", "Quality stainless-tub and luxury panel-ready dishwashers are frequently worth repairing, especially when the fault is a pump, inlet valve, latch, or seal. We give you the exact repair price after diagnosis so you can decide."),
        ],
    },
    {
        "key": "oven",
        "name": "Oven",
        "nav": "Oven Repair",
        "slug": "oven-repair-vancouver-wa",
        "prefix": "oven",
        "image": "usfix-wall-oven-lift",
        "secondary_image": "usfix-wall-oven-boards",
        "alt": "Built-in double wall oven safely rolled onto a lift cart during residential repair",
        "secondary_alt": "Built-in wall oven pulled out onto floor protection showing control boards and relays",
        "card": "Wall ovens, double ovens, and range ovens that will not heat, preheat slowly, or bake unevenly.",
        "price": "$275–$425+",
        "types": [
            "Single and double built-in wall ovens",
            "Gas and electric range oven cavities",
            "Convection and dual-fuel residential ovens",
            "Luxury wall ovens from Wolf, Viking, Thermador, GE Monogram, and Jenn-Air",
        ],
        "symptoms": [
            "Oven not heating or failing to ignite",
            "Extremely slow preheating",
            "Baking unevenly or burning food on one side",
            "Actual temperature off from the display setting",
            "Oven shutting off mid-bake or stuck in self-clean lock",
            "Dead touchpads, blank displays, or F-series error codes",
        ],
        "brands": ["Wolf", "Viking", "Thermador", "GE Monogram", "Jenn-Air", "KitchenAid", "GE", "Whirlpool", "Bosch", "LG", "Samsung", "Maytag", "Frigidaire", "Electrolux", "Kenmore"],
        "intro": [
            "An oven that fails to hold temperature, trips breakers, or refuses to ignite stops family meals and can become an electrical or gas safety hazard. USFix Appliance Repair repairs residential single and double wall ovens as well as range ovens across Vancouver, WA and Clark County.",
            "We use dedicated rolling oven lifts and floor protection when servicing heavy built-in wall ovens so surrounding cabinetry stays protected. Every visit — including Wolf, Viking, Thermador, GE Monogram, and Jenn-Air ovens — uses our flat $99 diagnostic fee, applied toward your approved repair.",
        ],
        "situations": [
            "Weak gas oven igniters are one of the most common reasons a gas oven takes forever to preheat or never reaches bake temperature — they may still glow orange while failing to draw enough current to open the safety gas valve.",
            "Electric and convection wall ovens frequently suffer from burned-out hidden bake elements, failed temperature sensors (RTD probes), blown high-limit thermal fuses after self-clean cycles, or relay failures on the main control board.",
            "If you smell gas around a gas oven, leave the home immediately and call your gas utility first. Typical residential oven repairs range from $275 to $425+ (premium brand parts are quoted upfront after diagnosis).",
        ],
        "faqs": [
            ("How much does oven repair cost in Vancouver, WA?", "Standard residential oven repairs typically range from $275 to $425+, confirmed after on-site diagnosis. Luxury brand components are quoted clearly before work starts, and our flat $99 diagnostic fee applies toward approved repairs."),
            ("Do you service built-in double wall ovens?", "Yes. We repair single and double built-in wall ovens using specialized lift equipment and floor protection so cabinetry and hardwood floors stay safe."),
            ("Why did my oven stop working right after a self-clean cycle?", "High self-clean temperatures frequently trip or blow a high-limit thermal fuse or overheat a control board relay. Our technician tests the thermal circuit and sensors before replacing parts."),
            ("Do you service Wolf, Viking, Thermador, GE Monogram, and Jenn-Air ovens?", "Yes. We repair luxury residential wall ovens and dual-fuel range ovens under the same flat $99 diagnostic fee applied toward approved repairs."),
        ],
    },
    {
        "key": "range",
        "name": "Range",
        "nav": "Range Repair",
        "slug": "stove-range-repair-vancouver-wa",
        "prefix": "stove-range",
        "image": "usfix-jennair-range",
        "secondary_image": "usfix-range-board-diag",
        "alt": "Jenn-Air 48-inch stainless steel pro-style gas range with griddle and USFix tool bag",
        "secondary_alt": "Slide-in double-oven range control console opened during circuit board and cooling fan diagnostics",
        "card": "Freestanding, slide-in, dual-fuel, and pro-style gas or electric ranges, including Wolf, Viking, and Thermador.",
        "price": "$275–$425+",
        "types": [
            "Freestanding gas and electric ranges",
            "Slide-in and double-oven ranges",
            "Dual-fuel pro-style ranges (30\", 36\", and 48\")",
            "Luxury ranges from Wolf, Viking, Thermador, GE Monogram, and Jenn-Air",
        ],
        "symptoms": [
            "Gas burners clicking nonstop or failing to ignite",
            "Electric or induction burners staying cold or overheating",
            "Range oven cavity not heating or baking unevenly",
            "Control panel error codes or unresponsive buttons",
            "Cooling fan noisy or shutting down the range",
            "Griddle or broiler burner failing to light",
        ],
        "brands": ["Wolf", "Viking", "Thermador", "GE Monogram", "Jenn-Air", "LG", "Samsung", "GE", "Whirlpool", "KitchenAid", "Bosch", "Maytag", "Frigidaire", "Electrolux", "Kenmore"],
        "intro": [
            "Your kitchen range is the centerpiece of daily cooking, combining high-voltage electrical controls or gas manifolds with an oven cavity in one appliance. USFix Appliance Repair diagnoses freestanding, slide-in, dual-fuel, and pro-style ranges across Vancouver, WA and Clark County.",
            "Whether you have a standard household range or a 48-inch Wolf, Viking, Thermador, GE Monogram, or Jenn-Air pro range, we charge a flat $99 diagnostic fee — applied toward your approved repair — and explain all options before work begins.",
        ],
        "situations": [
            "Constant spark-module clicking or weak gas ignition can stem from faulty spark modules, cracked ceramic igniter electrodes, moisture inside burner switches, or clogged gas orifices. Never repeatedly turn on a gas burner that refuses to light; if you smell gas, leave the home and call your gas utility immediately.",
            "Modern slide-in double-oven ranges pack sensitive control boards and cooling blowers right beneath the cooktop deck. Our technicians diagnose relay boards, infinite switches, cooling fans, and temperature probes accurately instead of guessing parts.",
            "Published range repair planning figures start at $275–$425+, with exact quotes confirmed on site after diagnosis. Commercial restaurant ranges are not serviced.",
        ],
        "faqs": [
            ("Do you repair Wolf, Viking, Thermador, GE Monogram, and Jenn-Air ranges?", "Yes. We repair residential pro-style gas, electric, and dual-fuel ranges from Wolf, Viking, Thermador, GE Monogram, and Jenn-Air alongside major household brands — all with our flat $99 diagnostic fee applied toward approved repairs."),
            ("How much does range repair cost in Vancouver, WA?", "Most residential range repairs fall in the $275–$425+ planning range, depending on the fault and parts. Pro-style brand parts are quoted transparently after diagnosis."),
            ("What if both my cooktop burners and oven stopped working?", "A complete loss of power or heating can involve the terminal block, control board, or a tripped dual-pole house breaker. Stop using the unit and schedule a safe electrical diagnostic."),
            ("Should I book range repair or cooktop repair?", "If your burners and oven are built into one appliance, book range repair. If your cooking surface is built separately into the countertop, book cooktop repair."),
        ],
    },
    {
        "key": "stove",
        "name": "Stove",
        "nav": "Stove Repair",
        "slug": "stove-repair-vancouver-wa",
        "prefix": "stove",
        "image": "usfix-range-radiant-elem",
        "secondary_image": "usfix-lg-gas-range",
        "alt": "Electric freestanding stove top lifted to diagnose a radiant heating element",
        "secondary_alt": "Stainless steel double-oven gas stove displaying a diagnostic error code in a kitchen",
        "card": "Freestanding gas and electric stoves with cold burners, faulty switches, spark issues, or oven faults.",
        "price": "$275–$425+",
        "types": [
            "Freestanding electric smoothtop and coil stoves",
            "Freestanding residential gas stoves",
            "Double-oven freestanding stoves",
            "Standard and high-end household stoves",
        ],
        "symptoms": [
            "Surface burner not heating or stuck on high",
            "Gas burner refusing to light or uneven yellow flame",
            "Infinite switch or control knob broken or spinning freely",
            "Radiant glass-top burner cycling erratically",
            "Stove clock, timer, or control panel dead or showing codes",
            "Lower oven cavity failing to bake or broil",
        ],
        "brands": ["GE", "Whirlpool", "LG", "Samsung", "Maytag", "Frigidaire", "KitchenAid", "Bosch", "Electrolux", "Kenmore", "Wolf", "Viking", "Thermador", "GE Monogram", "Jenn-Air"],
        "intro": [
            "When a burner refuses to heat, sticks on full power, or a gas stove clicks without lighting, cooking quickly becomes frustrating and unsafe. USFix Appliance Repair repairs residential gas and electric stoves throughout Vancouver, WA and Clark County.",
            "Our technicians diagnose radiant elements, infinite switches, burner receptacles, spark modules, gas valves, and oven heating circuits on site. Every residential stove call uses our flat $99 diagnostic fee, applied toward your approved repair.",
        ],
        "situations": [
            "On electric smoothtop stoves, a burner that only runs on high heat or never turns on usually points to a failed infinite control switch or an open radiant heating element under the glass deck. Opening a 240-volt electric stove carries serious shock risk and should always be handled by a technician.",
            "On freestanding gas stoves, spilled liquids often short out burner switch harnesses or foul spark igniters, causing continuous clicking or delayed ignition. If you ever detect a gas odor, evacuate the home and call your gas utility immediately before contacting a repair company.",
            "Typical residential stove repairs in Vancouver run $275–$425+, with exact parts and labor pricing explained upfront after diagnosis.",
        ],
        "faqs": [
            ("How much does stove repair cost in Vancouver, WA?", "Typical stove repairs fall between $275 and $425+, confirmed after on-site diagnosis. Our flat $99 diagnostic fee is applied toward your approved repair."),
            ("Why is my electric stove burner stuck on high heat?", "A welded or failed infinite switch sends full power to the burner regardless of the knob position. Stop using that burner and have the switch replaced safely."),
            ("Do you repair both gas and electric freestanding stoves?", "Yes. We diagnose and repair gas, electric coil, and smoothtop radiant stoves across all major and luxury residential brands."),
            ("How is stove repair different from range repair?", "Homeowners often use 'stove' and 'range' interchangeably for a freestanding unit with burners and an oven. Either way, our technician diagnoses both the stovetop burners and the oven cavity during your visit."),
        ],
    },
    {
        "key": "cooktop",
        "name": "Cooktop",
        "nav": "Cooktop Repair",
        "slug": "cooktop-repair-vancouver-wa",
        "prefix": "cooktop",
        "image": "usfix-cooktop-gas-flames",
        "secondary_image": "usfix-cooktop-pcb-diag",
        "alt": "Five-burner stainless gas cooktop before and after service showing clean even blue flames",
        "secondary_alt": "Electric cooktop burner elements and control circuit board undergoing diagnostic testing",
        "card": "Built-in gas, electric radiant, and luxury counter-mounted cooktops and rangetops.",
        "price": "$275–$425+",
        "types": [
            "Built-in gas cooktops and pro rangetops",
            "Electric glass smoothtop and radiant cooktops",
            "Induction residential cooktops (call to confirm model)",
            "Luxury cooktops from Wolf, Viking, Thermador, and GE Monogram",
        ],
        "symptoms": [
            "Gas burner clicking continuously or not sparking",
            "Uneven, weak, or sputtering burner flames",
            "Radiant or induction element failing to heat",
            "Touch controls unresponsive or locked with error codes",
            "Seized gas valve stems or damaged control knobs",
            "Single burner overheating or shutting down early",
        ],
        "brands": ["Wolf", "Viking", "Thermador", "GE Monogram", "Bosch", "KitchenAid", "GE", "Whirlpool", "LG", "Samsung", "Frigidaire", "Electrolux"],
        "intro": [
            "Built-in gas, radiant, and luxury rangetop cooktops sit flush inside custom granite or quartz countertops — making accurate diagnosis essential so your counters and cabinetry remain undisturbed. USFix Appliance Repair diagnoses residential cooktops across Vancouver, WA and Clark County.",
            "Whether you have a 36-inch Wolf red-knob rangetop, a Thermador or Viking gas cooktop, or a standard electric glass cooktop, our flat $99 diagnostic fee covers the inspection and is applied toward your approved repair.",
        ],
        "situations": [
            "Gas cooktop failures often involve spark modules, burner electrode igniters, simmer controllers, or valve switches mounted beneath the stainless pan. Our technicians remove sealed burner assemblies cleanly and verify even blue flame patterns on every burner after service.",
            "Electric smoothtop and induction cooktops rely on power relay boards, user-interface PCBs, and thermal limiters beneath the ceramic glass. We test individual elements and board outputs before recommending parts.",
            "If you smell gas around a built-in cooktop, leave the house immediately and contact your gas utility. Typical cooktop repair planning ranges start at $275–$425+, confirmed after diagnosis.",
        ],
        "faqs": [
            ("How much does cooktop repair cost in Vancouver, WA?", "Standard cooktop repairs typically range from $275 to $425+, depending on the fault and brand. Luxury brand components are quoted clearly after diagnosis, and our flat $99 diagnostic fee applies toward approved repairs."),
            ("Do you service Wolf, Viking, Thermador, and GE Monogram cooktops?", "Yes. We repair built-in luxury gas cooktops, rangetops, and electric cooktops under the same flat $99 diagnostic fee applied toward approved repairs."),
            ("Why do my gas cooktop igniters keep clicking after the burner lights?", "A failed spark module, damp or shorted burner switch harness, or dirty flame-sensing electrode can trigger continuous clicking. Professional testing identifies the exact switch or module."),
            ("Can you repair induction cooktops?", "We service many residential induction models from major and luxury brands. Share your brand and model number when booking so our office can confirm parts availability."),
        ],
    },
]


def area_by_key(key: str) -> dict:
    return next(area for area in AREAS if area["key"] == key)


def appliance_by_key(key: str) -> dict:
    return next(item for item in APPLIANCES if item["key"] == key)


def primary_areas() -> list[dict]:
    return [area for area in AREAS if area["primary"]]


def combo_slug(appliance: dict, area: dict) -> str:
    if area["key"] == "vancouver":
        return appliance["slug"]
    return f"{appliance['prefix']}-repair-{area['key']}-wa"


# Indexable appliance + city combinations. Every entry MUST have a genuinely distinct,
# locally specific lead of at least 400 characters. All other combinations are generated
# into drafts/ with noindex until developed with unique local value.
INDEXED_COMBOS: dict[str, str] = {
    "refrigerator-repair-camas-wa": (
        "Camas refrigerator repair calls are dispatched directly from Vancouver across Prune Hill, Lacamas Shores, Grass Valley, and downtown Camas. "
        "East Clark County kitchens frequently feature counter-depth French-door refrigerators alongside built-in Sub-Zero, Thermador, and GE Monogram units where cabinet protection matters during every step of service. "
        "Whether your refrigerator is warming, leaking onto hardwood floors, or failing to make ice, our flat $99 diagnostic fee covers standard and luxury models alike and is applied toward your approved repair. "
        "While waiting for your scheduled east-county visit, keep both doors closed to hold remaining cold air."
    ),
    "washer-repair-camas-wa": (
        "Washer repair in Camas brings experienced residential laundry diagnostics directly to your home without waiting on distant regional dispatchers. "
        "Camas laundry rooms often house stacked front-load LG, Samsung, Bosch, and Electrolux pairs as well as high-capacity Whirlpool and Speed Queen washers. "
        "If your machine leaves standing water, vibrates violently during spin, or leaks from the door boot, our technician isolates the failed pump, lock, valve, or suspension part before quoting the repair. "
        "Typical washer repairs range from $225 to $475+, and our flat $99 diagnostic fee is credited toward any approved repair."
    ),
    "dryer-repair-camas-wa": (
        "Camas dryer repair covers electric and gas residential dryers across neighborhoods from Crown Park to Lacamas Lake. "
        "When a dryer tumbles without heat, squeals loudly on worn drum rollers, or takes multiple cycles to dry towels, our technician tests the heating element, thermal fuses, gas ignition coils, and airflow path on site. "
        "Stop running the machine immediately if you notice a burning odor or excessive cabinet heat. "
        "Every Camas dryer visit uses our flat $99 diagnostic fee, applied toward your approved repair, with typical planning figures of $225–$375+."
    ),
    "dishwasher-repair-camas-wa": (
        "Built-in dishwasher repair in Camas protects kitchen flooring and custom cabinetry from hidden pump leaks, failed door seals, and drainage backups. "
        "Many Camas kitchens rely on quiet stainless-tub Bosch, KitchenAid, Thermador, and GE Monogram dishwashers where accurate under-tub testing prevents unnecessary replacements. "
        "Our technician inspects circulation motors, drain pumps, water inlet valves, and control boards on protective floor mats, then provides an upfront quote. "
        "Typical dishwasher repairs run $225–$375+, and our flat $99 diagnostic fee applies toward approved repairs."
    ),
    "oven-repair-camas-wa": (
        "Oven repair in Camas serves homeowners with single and double built-in wall ovens, convection ovens, and dual-fuel range ovens throughout east Clark County. "
        "We bring rolling wall-oven lifts and floor protection so heavy stainless Wolf, Viking, Thermador, KitchenAid, and GE ovens can be serviced safely without marring custom cabinetry. "
        "From failed hidden bake elements and weak gas igniters to post-self-clean thermal fuse shutdowns, we test every circuit before ordering parts. "
        "Our flat $99 diagnostic fee applies to every residential oven brand and is credited toward your approved repair."
    ),
    "dryer-repair-battle-ground-wa": (
        "Battle Ground dryer repair is scheduled along our north Clark County route for family laundry rooms running gas and electric dryers daily. "
        "When loads come out damp, cycles drag on past an hour, or drum rollers start thumping, we inspect the heating circuit, thermal cutoffs, belt, idler pulley, and blower housing on site. "
        "Stop the cycle immediately if you detect a burning smell, and contact your gas utility first if you ever smell gas near a gas dryer. "
        "Typical dryer repairs run $225–$375+, and our flat $99 diagnostic fee is applied directly toward any approved repair."
    ),
    "refrigerator-repair-battle-ground-wa": (
        "Battle Ground refrigerator repair serves both town neighborhoods and surrounding acreage homes where a warm kitchen fridge or garage backup unit quickly puts groceries at risk. "
        "Our technician diagnoses cooling failures, frost-choked evaporator coils, leaking ice makers, and noisy fans across Whirlpool, GE, LG, Samsung, Frigidaire, and luxury built-in brands. "
        "Typical residential refrigerator repairs fall between $275 and $1,500+, depending on whether the failure is airflow, controls, or sealed-system components. "
        "Every Battle Ground visit uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    "washer-repair-battle-ground-wa": (
        "Washer repair in Battle Ground tackles heavy family laundry wear — from coin-blocked drain pumps and worn top-load suspension rods to front-load door lock and bearing faults. "
        "If water is actively leaking on your laundry floor, shut off the hot and cold supply valves behind the machine if accessible and leave the cabinet assembled for fast testing. "
        "We service Speed Queen, Whirlpool, Maytag, LG, Samsung, GE, Kenmore, and Bosch residential washers at typical planning ranges of $225–$475+. "
        "Our flat $99 diagnostic fee covers the full inspection and applies toward approved repairs."
    ),
    "freezer-repair-ridgefield-wa": (
        "Ridgefield freezer repair covers upright freezers, chest freezers, built-in freezer columns, and refrigerator freezer sections along the north I-5 corridor. "
        "Whether heavy frost is choking airflow across your evaporator coils or a garage freezer has warmed above safe food temperatures, our technician measures defrost heaters, thermistors, fans, and compressor draw on site. "
        "Keep the door shut while waiting for your scheduled Ridgefield visit so frozen goods stay protected longer. "
        "Our flat $99 diagnostic fee covers standard and luxury Sub-Zero, Viking, Thermador, and GE Monogram freezers alike, applied toward your approved repair."
    ),
    "refrigerator-repair-ridgefield-wa": (
        "Refrigerator repair in Ridgefield serves growing master-planned subdivisions and custom north Clark County homes with modern French-door, counter-depth, and built-in refrigerators. "
        "We diagnose warm fresh-food compartments, broken ice makers, water dispenser leaks, and loud condenser or evaporator fans across LG, Samsung, GE, Whirlpool, KitchenAid, and luxury built-in columns. "
        "You receive a clear explanation and exact repair price before any work starts, with typical planning figures of $275–$1,500+. "
        "Every Ridgefield refrigerator call uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    "dishwasher-repair-ridgefield-wa": (
        "Ridgefield dishwasher repair keeps modern kitchens running quietly without standing water, cloudy glassware, or leaks beneath stainless-tub units. "
        "Our technician pulls built-in dishwashers onto padded floor protection to test drain pumps, wash circulation motors, water inlet valves, and control boards accurately. "
        "We service Bosch, KitchenAid, Whirlpool, GE, LG, Samsung, Thermador, and GE Monogram models with typical repair planning ranges of $225–$375+. "
        "Every visit includes our flat $99 diagnostic fee, credited toward your approved repair."
    ),
    "washer-repair-washougal-wa": (
        "Washougal washer repair dispatches directly along our east Clark County route past Camas to fix residential front-load, top-load, and stacked washing machines. "
        "When a washer refuses to drain, locks wet laundry inside, or shakes excessively during spin, closing the wall supply valves limits leaks while you wait for your appointment. "
        "We diagnose Whirlpool, Maytag, LG, Samsung, GE, Speed Queen, Bosch, Electrolux, Frigidaire, and Kenmore washers with typical planning ranges of $225–$475+. "
        "Our flat $99 diagnostic fee applies toward any approved repair and includes a clear explanation of our limited warranty."
    ),
    "dishwasher-repair-washougal-wa": (
        "Dishwasher repair in Washougal resolves standing water, door-seal leaks, and poor wash pressure for residential kitchens from the Washougal River valley to hillside neighborhoods. "
        "Our technician tests drain pumps, check valves, heating elements, and spray manifolds carefully on protective mats so surrounding cabinets and wood floors stay safe. "
        "We service Bosch, GE, Whirlpool, KitchenAid, LG, Samsung, Maytag, and luxury built-in dishwashers at typical planning ranges of $225–$375+. "
        "Every Washougal service call uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    "refrigerator-repair-washougal-wa": (
        "Washougal refrigerator repair protects your groceries when a kitchen fridge stops cooling, frosts over, or starts leaking water onto the floor. "
        "Our technician inspects airflow, evaporator fans, defrost systems, ice makers, and sealed-system performance across standard household and luxury built-in brands. "
        "Keep doors closed until your confirmed east-county arrival window so cold air stays trapped inside the cabinet. "
        "Typical repairs fall between $275 and $1,500+, and our flat $99 diagnostic fee is applied toward your approved repair."
    ),
    "oven-repair-la-center-wa": (
        "La Center oven repair brings experienced residential wall-oven and range-oven diagnostics north from Vancouver to homes near the East Fork Lewis River and surrounding properties. "
        "Whether an electric bake element burned out, a gas igniter glows without lighting, or a wall oven lost power after self-cleaning, we test sensors, relays, and thermal fuses accurately on site. "
        "If you smell gas around an oven, leave the home and contact your gas utility first before scheduling repair. "
        "Typical oven repairs run $275–$425+, and our flat $99 diagnostic fee covers every supported brand and applies toward approved repairs."
    ),
    "refrigerator-repair-la-center-wa": (
        "Homeowners in La Center schedule refrigerator repair through our Vancouver dispatch office along our north Clark County route. "
        "We diagnose warm fresh-food shelves, soft freezer items, leaking water valves, and noisy fans on French-door, side-by-side, top-freezer, and built-in luxury refrigerators. "
        "Our technician brings diagnostic meters and common cooling components so you get a straight repair-versus-replace recommendation on the first visit. "
        "Typical planning figures run $275–$1,500+, and our flat $99 diagnostic fee is applied toward your approved repair."
    ),
    "dishwasher-repair-hazel-dell-wa": (
        "Hazel Dell dishwasher repair serves homes right north of our Vancouver base along I-5 and Highway 99, helping stop leaks, standing water, and poor cleaning fast. "
        "Proximity to our shop allows flexible routing across established ranch homes, remodeled kitchens, and townhomes throughout Hazel Dell. "
        "We diagnose pumps, water valves, door latches, seals, and control panels across Bosch, Whirlpool, KitchenAid, GE, LG, Samsung, and luxury brands. "
        "Typical dishwasher repairs run $225–$375+, and our flat $99 diagnostic fee is credited toward your approved repair."
    ),
    "dryer-repair-hazel-dell-wa": (
        "Dryer repair in Hazel Dell covers residential gas and electric dryers — including compact stacked units in townhomes and full-size laundry pairs in single-family homes. "
        "No heat, extended drying times, loud drum squealing, or a burning smell each call for safe electrical or gas diagnostics rather than repeated trial cycles. "
        "We repair Whirlpool, Maytag, LG, Samsung, GE, Speed Queen, Bosch, Electrolux, Frigidaire, and Kenmore dryers at typical planning ranges of $225–$375+. "
        "Our flat $99 diagnostic fee covers the inspection and applies toward your approved repair."
    ),
    "refrigerator-repair-hazel-dell-wa": (
        "Refrigerator repair in Hazel Dell is an in-home visit when cooling drops, ice makers jam, or water leaks onto kitchen floors. "
        "Our technicians diagnose thermistors, fans, defrost heaters, control boards, and sealed-system issues on standard freestanding and built-in residential refrigerators. "
        "You receive a clear diagnosis and upfront repair quote before approving work, with typical planning figures of $275–$1,500+. "
        "Every Hazel Dell visit uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    "stove-range-repair-salmon-creek-wa": (
        "Range repair in Salmon Creek covers freestanding, slide-in, dual-fuel, and pro-style gas and electric ranges for homes along the Salmon Creek corridor between Hazel Dell and Ridgefield. "
        "From nonstop burner clicking and weak gas ignition to dead electric radiant elements and uneven oven baking, we test switches, spark modules, boards, and igniters on site. "
        "If you smell gas, leave the home and call your gas utility before scheduling service. "
        "Typical range repairs run $275–$425+, and our flat $99 diagnostic fee covers major and luxury brands alike and applies toward approved repairs."
    ),
    "washer-repair-salmon-creek-wa": (
        "Salmon Creek washer repair resolves drain errors, broken door locks, spin failures, and water leaks for front-load, top-load, and stacked residential washers. "
        "When an active leak starts, shutting off the hot and cold wall valves protects nearby flooring while leaving the cabinet assembled for safe diagnostic testing. "
        "We service LG, Samsung, Whirlpool, Maytag, GE, Speed Queen, Bosch, Electrolux, Frigidaire, and Kenmore laundry machines at typical planning ranges of $225–$475+. "
        "Our flat $99 diagnostic fee is applied toward your approved repair."
    ),
    "refrigerator-repair-salmon-creek-wa": (
        "Refrigerator repair in Salmon Creek serves family kitchens and custom hillside homes with prompt diagnostics for French-door, side-by-side, and built-in luxury refrigerators. "
        "We track down warm fresh-food temperatures, heavy frost behind interior panels, noisy fans, and leaking water lines accurately before recommending parts. "
        "Typical planning ranges run $275–$1,500+, and every residential refrigerator brand — including Sub-Zero, Viking, Thermador, and GE Monogram — uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    "refrigerator-repair-orchards-wa": (
        "Orchards refrigerator repair serves northeast Vancouver neighborhoods along the SR 503 corridor. "
        "All service is performed conveniently in your home by scheduled appointment — whether your French-door fridge is running warm, leaking water under crisper drawers, or freezing produce. "
        "Our technician explains the fault and exact cost upfront, with typical planning figures of $275–$1,500+. "
        "Every Orchards visit uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    "oven-repair-orchards-wa": (
        "Oven repair in Orchards diagnoses residential single wall ovens, double wall ovens, and range oven cavities across northeast Vancouver neighborhoods. "
        "Stop using an oven that overheats, shuts off mid-cycle, or smells of unburned gas (evacuate and call the gas utility immediately for any gas odor). "
        "Our technician tests bake elements, gas igniters, temperature probes, thermal fuses, and relay boards on site before quoting parts and labor. "
        "Typical oven repairs run $275–$425+, and our flat $99 diagnostic fee covers every supported brand and applies toward approved repairs."
    ),
    "washer-repair-orchards-wa": (
        "Washer repair in Orchards helps northeast Vancouver families get laundry moving again when a top-load or front-load machine refuses to drain, spin, or unlock. "
        "Our technician diagnoses drain pumps, lid switches, door-boot leaks, water inlet valves, and drive assemblies on site without guesswork. "
        "Typical residential washer repairs fall between $225 and $475+, and our flat $99 diagnostic fee is credited directly toward your approved repair."
    ),
}
