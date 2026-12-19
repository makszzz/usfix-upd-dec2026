"""Major-brand repair pages.

Hubs and brand-appliance pages are indexable. Brand-and-city pages are indexable
for the listed service areas because each one pairs that brand's technology notes
with that community's existing local description. Brand-appliance-city pages stay
drafts unless a hand-written lead is listed in INDEXED_MAJOR_COMBOS.
"""

from __future__ import annotations

MAJOR_CITY_KEYS = (
    "camas",
    "washougal",
    "battle-ground",
    "ridgefield",
    "la-center",
    "hazel-dell",
    "salmon-creek",
    "orchards",
    "yacolt",
)

# Appliance key -> photo stem already in images/opt.
APPLIANCE_PHOTOS = {
    "refrigerator": "usfix-fridge-kitchenaid",
    "freezer": "usfix-freezer-evap-coil",
    "washer": "usfix-washer-front-service",
    "dryer": "usfix-dryer-drum-service",
    "dishwasher": "usfix-dishwasher-pump",
    "oven": "usfix-wall-oven-lift",
    "range": "usfix-lg-gas-range",
    "cooktop": "usfix-cooktop-gas-flames",
}

MAJOR_BRANDS = [
    {
        "key": "whirlpool",
        "name": "Whirlpool",
        "slug": "whirlpool-appliance-repair",
        "image": "usfix-washer-whirlpool-diag",
        "alt": "Whirlpool washer opened for diagnostics during a residential service visit",
        "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"],
        "signature": "Whirlpool platforms share control boards, inverter compressors, and wash-motor designs across many model years, so a warm refrigerator and a washer that will not spin are often electronic or mechanical faults a technician can isolate on site.",
        "about": [
            "Whirlpool is one of the most common residential brands in Clark County kitchens and laundry rooms. USFix Appliance Repair diagnoses Whirlpool refrigerators, freezers, washers, dryers, dishwashers, wall ovens, ranges, and cooktops in the home.",
            "Newer Whirlpool refrigeration often uses an inverter compressor, a main control in the cabinet rear, and a user-interface board behind the dispenser. Laundry models may use a direct-drive motor, a shift actuator, or a belt and pulley set depending on the series. Dishwashers in this family frequently fail at the circulation pump, the diverter, the door latch, or the leak-sensor float.",
            "We do not claim manufacturer authorization for Whirlpool. Diagnosis starts with the symptom you describe, then meter and functional tests before any parts are recommended. The diagnostic fee is a flat $99, applied toward an approved repair, and it is not the total repair price.",
        ],
        "notes": {
            "refrigerator": "Whirlpool refrigerator complaints we see most often are a warm fresh-food section with a cold freezer, ice-maker harvest failures, dispenser leaks, and evaporators that frost over after a defrost-heater or sensor fault. French-door and side-by-side cabinets need the airflow path checked before a sealed system is assumed.",
            "freezer": "Upright and chest Whirlpool freezers that run constantly, frost unevenly, or trip a breaker are tested at the condenser fan, start device, and defrost circuit before anyone talks about replacement.",
            "washer": "Whirlpool top-load and front-load washers that will not drain, will not spin, or stop with a lid-lock or door-lock code are checked at the pump, the actuator or belt, the suspension, and the main control. A leaking door boot is a different job from a tub bearing.",
            "dryer": "Whirlpool dryers that run without heat, take two cycles to finish, or squeal are tested at the heating circuit or gas valve, the cycling thermostat, the rollers, and the blower. A restricted vent is confirmed before a heating part is condemned.",
            "dishwasher": "Whirlpool dishwashers that leave standing water, grind during wash, or leak onto the kitchen floor usually involve the drain or circulation pump, the diverter motor, a failed latch, or a loose sump seal.",
            "oven": "Whirlpool wall ovens that will not preheat, bake unevenly, or show a sensor code are tested at the temperature sensor, the relay board, and the bake or broil circuit. Double ovens are handled so the cabinet opening is protected.",
            "range": "Whirlpool gas and electric ranges with a dead burner, weak bake, or a control that clicks but will not lock into a setting are diagnosed at the switch, igniter, or infinite switch before the oven cavity is torn down.",
            "cooktop": "Whirlpool cooktops with a burner that stays cold, a radiant element that cycles off immediately, or a spark that will not stop are tested at the switch, the element, and the spark module.",
        },
    },
    {
        "key": "maytag",
        "name": "Maytag",
        "slug": "maytag-appliance-repair",
        "image": "usfix-washer-whirlpool-diag",
        "alt": "Top-load washer cabinet opened for a residential diagnostic visit",
        "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range"],
        "signature": "Maytag laundry is built around commercial-style transmissions, direct-drive motors, and heavy suspension, while Maytag kitchen appliances share many control strategies with other residential platforms we already service.",
        "about": [
            "Maytag repair at USFix covers residential refrigerators, freezers, washers, dryers, dishwashers, wall ovens, and ranges. Homeowners usually call when a washer will not spin out, a dryer runs cool, or a refrigerator is warm on one side.",
            "Bravos and related top-load washers use a shifter and a mode sensor that can leave the basket stuck in agitate. Front-load models add a door lock, a drain pump, and a bellows that cracks at the bottom. Maytag dryers still fail at rollers, idlers, thermostats, and gas coils or electric elements. Refrigerators in this line often need a defrost diagnosis before a compressor is discussed.",
            "USFix is an independent repair company and does not claim manufacturer authorization for Maytag. You get the failure explained and a repair total before work is approved. The diagnostic fee is a flat $99 and is applied toward that approved repair.",
        ],
        "notes": {
            "refrigerator": "Maytag refrigerators that click and fail to start, frost the freezer ceiling, or leak under the crisper are tested at the start device, the defrost system, and the drain before sealed-system work is considered.",
            "freezer": "A Maytag freezer that is warm, noisy, or coated in snow is checked for condenser airflow, a failed fan, and a defrost problem rather than being written off.",
            "washer": "Maytag washers that hum and will not spin, stop mid-cycle, or walk across the floor are diagnosed at the clutch or actuator, the lid lock, the suspension rods, and the main control.",
            "dryer": "Maytag dryers with no heat, a burning smell, or a thump each revolution are tested at the heat source, the thermal fuse path, the drum glides, and the blower wheel.",
            "dishwasher": "Maytag dishwashers that will not drain, leave grit on glasses, or leak at the door are checked at the pump, the spray-arm bearing, the latch, and the door gasket.",
            "oven": "Maytag wall ovens that overshoot temperature or will not hold bake are tested at the sensor and the relay board. We do not guess from the error code alone.",
            "range": "Maytag ranges with an oven that will not light, a burner that sparks endlessly, or a glass top that stays cold on one zone are diagnosed at the igniter, the switch, and the element circuit.",
        },
    },
    {
        "key": "kitchenaid",
        "name": "KitchenAid",
        "slug": "kitchenaid-appliance-repair",
        "image": "usfix-fridge-kitchenaid",
        "alt": "Stainless KitchenAid French-door refrigerator in a residential kitchen",
        "appliances": ["refrigerator", "dishwasher", "oven", "range", "cooktop"],
        "signature": "KitchenAid kitchens tend to combine a French-door or built-in refrigerator with a quiet dishwasher and a slide-in range or cooktop, and those products fail in different systems that should not be treated as one generic appliance.",
        "about": [
            "USFix repairs residential KitchenAid refrigerators, dishwashers, wall ovens, ranges, and cooktops in Vancouver and Clark County. These are usually installed in finished kitchens, so the diagnosis has to protect counters, panels, and flooring.",
            "KitchenAid refrigeration we service includes French-door cabinets with ice and water in the door, and built-in columns that need cabinet-safe handling. Dishwashers in this brand are often the quiet wash-arm and filtration designs that clog or lose circulation. Cooking products include electric and gas slide-in ranges, wall ovens, and cooktops with touch or knob controls.",
            "We do not claim manufacturer authorization for KitchenAid. The visit is a flat $99 diagnostic, applied toward an approved repair, with the repair price explained before parts or labor are approved.",
        ],
        "notes": {
            "refrigerator": "KitchenAid refrigerators that are warm, that frost the evaporator, or that jam the ice maker are tested at the damper, the defrost circuit, the dispenser, and the inverter or start components before replacement is discussed.",
            "dishwasher": "A KitchenAid dishwasher that is noisy, that leaves cloudy dishes, or that holds water in the sump is checked at the filter, the wash motor, the diverter, and the drain hose loop.",
            "oven": "KitchenAid wall ovens with uneven bake, a convection fan that never starts, or a door that will not close squarely are tested at the sensor, the fan, and the hinge geometry.",
            "range": "KitchenAid ranges that will not enter a cook setting, that show a hot-surface light that never clears, or that bake far off the set temperature are diagnosed at the control, the sensor, and the element or igniter.",
            "cooktop": "KitchenAid cooktops with a dead zone, a gas burner that lights late, or a control that resets are tested at the valve or switch and the spark or relay circuit.",
        },
    },
    {
        "key": "ge",
        "name": "GE Appliances",
        "slug": "ge-appliance-repair",
        "image": "usfix-dishwasher-pump",
        "alt": "Dishwasher sump and circulation pump exposed during a residential repair",
        "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"],
        "signature": "GE Appliances products in local homes range from Profile and Café refrigeration to standard top-load laundry and freestanding ranges, and each series uses its own boards, sensors, and motors.",
        "about": [
            "GE Appliances repair from USFix covers residential refrigerators, freezers, washers, dryers, dishwashers, wall ovens, ranges, and cooktops. Profile and Café refrigeration is included. GE Monogram is a separate luxury line with its own pages.",
            "Common GE refrigerator work includes warm cabinets, ice-maker harvest problems, and defrost failures on French-door models. GE washers and dryers fail at pumps, lid locks, heating circuits, and rollers. Dishwashers often need a circulation pump, a turbidity or flood float check, or a door latch. Ranges and wall ovens are tested at the sensor and the bake circuit rather than by swapping parts from the error code.",
            "USFix is independent and does not claim manufacturer authorization for GE Appliances. Diagnosis is a flat $99, credited toward an approved repair.",
        ],
        "notes": {
            "refrigerator": "GE refrigerators that cool the freezer and not the fresh food, that leak from the ice maker, or that buzz at the inverter are tested for damper, fan, defrost, and sealed-system clues before a repair price is given.",
            "freezer": "GE upright freezers that short-cycle or frost the lid gasket are checked for door seal, condenser fan, and control faults.",
            "washer": "GE top-load and front-load washers that will not drain, will not unlock, or shake in spin are diagnosed at the pump, the lock, the suspension, and the control.",
            "dryer": "GE dryers that tumble with no heat or that stop mid-cycle are tested on the heat circuit, the moisture sensor bars, and the motor circuit.",
            "dishwasher": "GE dishwashers with standing water, a burning smell, or a leak at the kickplate are opened at the sump so the pump, heater, and float can be tested.",
            "oven": "GE wall ovens that will not start a bake or that run much hotter than the display are tested at the sensor and the relay board.",
            "range": "GE gas and electric ranges with a cold oven, a burner that will not ignite, or a glass cooktop crack risk are diagnosed before the cooktop is lifted.",
            "cooktop": "GE cooktops with one dead burner or a spark module that clicks forever are tested at the switch, the burner, and the module.",
        },
    },
    {
        "key": "samsung",
        "name": "Samsung",
        "slug": "samsung-appliance-repair",
        "image": "usfix-dryer-clamp-meter",
        "alt": "Technician measuring a dryer circuit with a clamp meter during service",
        "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"],
        "signature": "Samsung appliances rely on digital inverter compressors and motors, ice makers in the fresh-food door, and vibration sensors that produce specific codes once the machine is actually tested.",
        "about": [
            "USFix diagnoses Samsung refrigerators, washers, dryers, dishwashers, wall ovens, ranges, and cooktops in Clark County homes. These machines are common in newer Vancouver, Camas, and Ridgefield houses.",
            "Samsung French-door refrigerators often come in for ice backup in the door ice maker, a warm refrigerator with a cold freezer, or a fan that rattles behind the evaporator cover. Washers may show an unbalanced-load code that is really a suspension or hall-sensor problem. Dryers fail at the heating circuit, the rollers, and the moisture sensor. Dishwashers leak at the case break or lose wash pressure at the circulation pump.",
            "We do not claim manufacturer authorization for Samsung. The diagnostic fee is a flat $99 for every residential Samsung appliance we schedule, applied toward an approved repair.",
        ],
        "notes": {
            "refrigerator": "Samsung refrigerators with a dead ice maker, a frost-blocked evaporator, or a clicking inverter are tested at the fan, the defrost circuit, and the ice-room components before a compressor is condemned.",
            "washer": "Samsung washers that will not spin, that show a door-lock code, or that leak from the dispenser are checked at the pump, the lock, the hose joints, and the vibration sensor.",
            "dryer": "Samsung dryers that run cool, that squeak, or that stop with moisture still in the load are tested at the heat source, the rollers, and the sensor bars. The vent is checked as part of the same visit.",
            "dishwasher": "Samsung dishwashers that will not drain, that leak under the door, or that stop mid-cycle are diagnosed at the drain pump, the case break, and the main control.",
            "oven": "Samsung wall ovens that will not preheat or that fault during convection are tested at the temperature sensor, the convection fan, and the relay board.",
            "range": "Samsung gas and electric ranges with a burner that will not light or an oven that will not hold temperature are diagnosed at the igniter or element and the control, not by the display code alone.",
            "cooktop": "Samsung induction and radiant cooktops that reject a pan, flash a zone error, or stay cold are tested at the power board and the element or coil before the glass is written off.",
        },
    },
    {
        "key": "lg",
        "name": "LG",
        "slug": "lg-appliance-repair",
        "image": "usfix-lg-fridge-kitchen",
        "alt": "LG French-door refrigerator installed in a residential kitchen",
        "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"],
        "signature": "LG linear compressors, direct-drive wash motors, and dual-inverter refrigeration are the systems behind most LG service calls we schedule in Clark County.",
        "about": [
            "LG repair at USFix includes residential refrigerators, washers, dryers, dishwashers, wall ovens, ranges, and cooktops. Front-load laundry pairs and French-door refrigerators are the calls we see most often.",
            "LG refrigerators may run and still fail to cool when the linear compressor, the fan, or the defrost system is at fault. ThinQ and display codes are a starting point, not a diagnosis. Washers with a direct-drive motor can fail to spin because of a hall sensor, a locked rotor, or a drain problem. Dryer heat faults are separated from vent restrictions with electrical tests.",
            "USFix does not claim manufacturer authorization for LG. Every residential visit uses the flat $99 diagnostic fee, applied toward an approved repair.",
        ],
        "notes": {
            "refrigerator": "LG refrigerators that are warm, that frost behind the evaporator cover, or that show a compressor error are tested for fan, defrost, and compressor clues. Ice maker and door-cooling faults are checked separately from the sealed system.",
            "washer": "LG front-load washers that will not drain, that shake, or that stop on a motor code are diagnosed at the pump, the suspension, the rotor position sensor, and the main board.",
            "dryer": "LG dryers that tumble without heat or that extend the cycle are tested at the element or gas valve, the thermistor, and the exhaust path.",
            "dishwasher": "LG dishwashers with poor wash, a leak at the sump, or a control that will not start are checked at the wash motor, the diverter, and the leak sensor.",
            "oven": "LG wall ovens that undercook or fault during preheat are tested at the sensor and the relay rather than by replacing the display first.",
            "range": "LG ranges with a burner that will not hold a simmer or an oven that will not ignite are diagnosed at the valve, the igniter, and the control.",
            "cooktop": "LG cooktops with a dead zone or an induction error are tested at the power board and the coil or radiant circuit.",
        },
    },
    {
        "key": "bosch",
        "name": "Bosch",
        "slug": "bosch-appliance-repair",
        "image": "usfix-dishwasher-side",
        "alt": "Built-in dishwasher pulled for pump and leak diagnosis",
        "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"],
        "signature": "Bosch is best known locally for quiet European dishwashers and compact laundry, and those machines fail at circulation pumps, heaters, aqua-stops, and control modules rather than at the parts used in a typical top-load washer.",
        "about": [
            "USFix repairs residential Bosch dishwashers, washers, dryers, refrigerators, wall ovens, ranges, and cooktops. Dishwasher calls are the largest share: standing water, a leak at the door, a wash motor that hums, or a control that stops mid-cycle.",
            "Bosch 800 and similar dishwashers use a circulation pump, a heater in the sump, and an aqua-stop inlet that can shut the water off after a small leak. Compact Bosch washers and ventless or condensing dryers need different tests than a standard American laundry pair. Benchmark and 800-series cooking products are handled as built-in appliances, with the cabinet opening protected.",
            "We do not claim manufacturer authorization for Bosch. The diagnostic fee is a flat $99, including these quieter European models, and it is applied toward an approved repair.",
        ],
        "notes": {
            "refrigerator": "Bosch refrigerators and bottom-freezer cabinets that are warm, noisy, or frosting the evaporator are tested at the fan, the defrost circuit, and the compressor start path.",
            "washer": "Bosch compact washers that will not drain, that show a door-lock fault, or that leak at the dispenser are diagnosed at the pump, the lock, and the aqua-stop hose.",
            "dryer": "Bosch condensing and vented dryers that will not heat or that leave loads damp are tested at the heater, the condensate path, and the moisture system. They are not diagnosed like a standard vented electric dryer.",
            "dishwasher": "Bosch dishwashers with standing water, an E-series leak or heat code, or a wash pump that growls are opened at the base so the pump, heater, and float can be tested before parts are ordered.",
            "oven": "Bosch wall ovens that will not hold temperature or that fault a cooling fan are tested at the sensor, the fan, and the relay board.",
            "range": "Bosch ranges and slide-ins with a burner that will not light or an oven that will not preheat are diagnosed at the igniter or element and the control module.",
            "cooktop": "Bosch gas and electric cooktops with a dead burner or a flame-failure lockout are tested at the valve, the igniter, and the switch.",
        },
    },
    {
        "key": "frigidaire",
        "name": "Frigidaire",
        "slug": "frigidaire-appliance-repair",
        "image": "usfix-range-radiant-elem",
        "alt": "Electric range with a radiant element removed for testing",
        "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range", "cooktop"],
        "signature": "Frigidaire and Frigidaire Gallery products use familiar defrost systems, top-load wash platforms, and electric range controls that fail in predictable, testable ways.",
        "about": [
            "USFix repairs Frigidaire refrigerators, freezers, washers, dryers, dishwashers, wall ovens, ranges, and cooktops, including Gallery models found in Clark County homes.",
            "Refrigerator calls are often a warm fresh-food section, a frosted evaporator, or an ice maker that will not fill. Laundry calls are no-spin, no-drain, and no-heat complaints. Dishwashers leak or leave water in the tub. Ranges fail at surface elements, oven igniters, and temperature sensors.",
            "We do not claim manufacturer authorization for Frigidaire. Diagnosis is a flat $99 and is applied toward an approved repair. The fee is not the repair total.",
        ],
        "notes": {
            "refrigerator": "Frigidaire refrigerators that click, that frost over, or that leak into the crisper are tested at the start relay, the defrost heater, and the drain trough.",
            "freezer": "Frigidaire freezers that run warm or build thick frost are checked for fan, condenser, and control faults before replacement is suggested.",
            "washer": "Frigidaire washers that will not spin or drain are diagnosed at the lid lock, the pump, the belt or actuator, and the control.",
            "dryer": "Frigidaire dryers with no heat or a loud rumble are tested at the element or gas valve, the thermal limiter, and the drum support rollers.",
            "dishwasher": "Frigidaire dishwashers that will not dry, that leak, or that hold water are checked at the heater, the pump, and the door latch.",
            "oven": "Frigidaire wall ovens that bake unevenly are tested at the sensor and the hidden bake element or broil circuit.",
            "range": "Frigidaire ranges with a cold surface burner or an oven that will not ignite are diagnosed at the switch, the element, or the igniter.",
            "cooktop": "Frigidaire cooktops with one dead zone or a spark that will not stop are tested at the switch and the spark module.",
        },
    },
    {
        "key": "electrolux",
        "name": "Electrolux",
        "slug": "electrolux-appliance-repair",
        "image": "usfix-washer-front-service",
        "alt": "Front-load washer opened for a residential diagnostic",
        "appliances": ["refrigerator", "washer", "dryer", "dishwasher", "oven", "range"],
        "signature": "Electrolux laundry and dishwashers use European-style motors, door locks, and wash pumps, while Electrolux wall ovens and ranges use their own sensor and cooling-fan logic.",
        "about": [
            "USFix repairs residential Electrolux refrigerators, front-load washers, dryers, dishwashers, wall ovens, and ranges. These are less common than Whirlpool or LG in Clark County, and the parts and test points are not the same.",
            "Washer calls usually involve a drain fault, a door lock, or a wash motor that will not tumble. Dryers fail to heat or take too long because of the element, the thermistor, or the vent. Dishwashers lose circulation or leak at the sump. Cooking products are tested at the temperature sensor and the cooling fan before a control is replaced.",
            "USFix does not claim manufacturer authorization for Electrolux. The diagnostic fee is a flat $99, applied toward an approved repair.",
        ],
        "notes": {
            "refrigerator": "Electrolux refrigerators that are warm or noisy are tested at the evaporator fan, the defrost circuit, and the compressor start components.",
            "washer": "Electrolux washers that will not spin, that leak at the door, or that stop with water in the drum are diagnosed at the pump, the bellows, and the motor control.",
            "dryer": "Electrolux dryers that run without heat or that shut off early are tested at the heater circuit and the exhaust.",
            "dishwasher": "Electrolux dishwashers with poor cleaning or a leak under the tub are checked at the wash pump, the filter, and the door seal.",
            "oven": "Electrolux wall ovens that overheat or will not preheat are tested at the sensor and the relay board.",
            "range": "Electrolux ranges with a burner or oven fault are diagnosed at the igniter or element and the control before parts are ordered.",
        },
    },
    {
        "key": "kenmore",
        "name": "Kenmore",
        "slug": "kenmore-appliance-repair",
        "image": "usfix-lg-washer-pair",
        "alt": "Pair of residential laundry appliances in a home laundry room",
        "appliances": ["refrigerator", "freezer", "washer", "dryer", "dishwasher", "oven", "range"],
        "signature": "Kenmore appliances were built by several manufacturers, so the model number matters more than the badge. A Kenmore refrigerator may be a Whirlpool, LG, or other platform, and the test points follow the machine, not the logo.",
        "about": [
            "USFix repairs residential Kenmore refrigerators, freezers, washers, dryers, dishwashers, wall ovens, and ranges. Kenmore is a brand name used on machines from more than one factory, which is why we identify the platform from the model tag during the visit.",
            "That identification changes the repair. A Kenmore top-load washer may use a direct-drive motor and a shift actuator. Another series uses a belt and a transmission. Refrigerators may be a standard defrost system or an inverter design. We do not order parts from the Kenmore name alone.",
            "We do not claim manufacturer authorization for Kenmore. Diagnosis is a flat $99 for every residential Kenmore appliance we support, applied toward an approved repair.",
        ],
        "notes": {
            "refrigerator": "Kenmore refrigerators that are warm, that frost the back wall, or that leak are tested after the model platform is identified, then checked at the defrost system, the fans, and the start device.",
            "freezer": "Kenmore freezers that will not hold temperature are checked for airflow, a sealed door, and a control or compressor-start fault.",
            "washer": "Kenmore washers that will not agitate or spin are diagnosed at the actuator, the clutch or belt, the lid lock, and the pump once the series is known.",
            "dryer": "Kenmore dryers with no heat or a rumbling drum are tested at the heat circuit and the rollers. Gas and electric versions are not interchangeable diagnoses.",
            "dishwasher": "Kenmore dishwashers that leave water in the tub or leak at the door are checked at the pump, the latch, and the float.",
            "oven": "Kenmore wall ovens that bake off temperature are tested at the sensor and the element or igniter for that specific platform.",
            "range": "Kenmore ranges with a dead burner or an oven that will not light are diagnosed from the model series, then tested at the switch, the igniter, or the element.",
        },
    },
    {
        "key": "speed-queen",
        "name": "Speed Queen",
        "slug": "speed-queen-appliance-repair",
        "image": "usfix-washer-front-service",
        "alt": "Residential washer opened for mechanical diagnosis",
        "appliances": ["washer", "dryer"],
        "signature": "Speed Queen laundry is mechanical-first: transmissions, belts, lid locks, and simple controls on many series, with a newer electronic control on others. USFix does not treat a Speed Queen like a disposable front-load washer.",
        "about": [
            "USFix repairs residential Speed Queen washers and dryers. We do not advertise Speed Queen kitchen appliances. These machines are bought to be serviced, and a failed transmission, brake, or belt is a different decision from a failed board on a low-cost washer.",
            "Top-load Speed Queen washers may stop spinning, fail to agitate, or leak at the pump or the tub seal. The lid lock and the shift actuator show up on later series. Dryers fail at the heating circuit, the rollers, and the belts, and a long dry time is checked against the vent before a heater is replaced.",
            "We do not claim manufacturer authorization for Speed Queen. The diagnostic fee is the same flat $99 used on every other residential appliance we schedule, applied toward an approved repair.",
        ],
        "notes": {
            "washer": "Speed Queen washers that will not spin, that grind in agitate, or that will not fill are tested at the transmission or actuator, the lid switch, the water valve, and the pump. We tell you whether the machine is worth repairing before parts are ordered.",
            "dryer": "Speed Queen dryers that run without heat, that squeal, or that take more than one cycle are tested at the element or gas valve, the drum support, and the exhaust.",
        },
    },
]

INDEXED_MAJOR_COMBOS = {
    "bosch-dishwasher-repair-camas-wa": (
        "Bosch dishwasher repair in Camas is scheduled from Vancouver for Lacamas, Prune Hill, and downtown homes where a quiet European dishwasher has stopped draining, lost wash pressure, or leaked at the door. "
        "These machines use a base-mounted circulation pump, a sump heater, and an aqua-stop inlet that can shut the water off after a small leak. USFix tests those parts in the kitchen before recommending a pump or a control. "
        "Camas visits use the same flat $99 diagnostic fee as every other residential appliance, applied toward an approved repair. There is no Camas office and no separate Bosch fee."
    ),
    "maytag-washer-repair-battle-ground-wa": (
        "Maytag washer repair in Battle Ground covers top-load and front-load machines that will not spin, will not drain, or walk across a laundry floor in homes from the downtown grid out toward Daybreak. "
        "Bravos-style top loaders are checked at the shifter and mode sensor. Front loaders are checked at the door lock, the drain pump, and the bellows. The platform is confirmed from the model tag so the quote matches the machine. "
        "The diagnostic fee is a flat $99, applied toward an approved repair, and the visit is by appointment from our Vancouver scheduling desk."
    ),
    "samsung-dryer-repair-ridgefield-wa": (
        "Samsung dryer repair in Ridgefield is for vented laundry pairs in newer Ridgefield and Union Ridge houses that tumble without heat, squeak, or shut off while the load is still damp. "
        "The heating circuit, rollers, and moisture-sensor bars are tested, and the exhaust is checked on the same visit so a restricted vent is not mistaken for a failed element. "
        "Ridgefield service uses the flat $99 diagnostic fee, applied toward an approved repair. USFix does not claim Samsung authorization."
    ),
    "lg-refrigerator-repair-camas-wa": (
        "LG refrigerator repair in Camas is for French-door and bottom-freezer cabinets that are warm, noisy, or showing a compressor code in Lacamas and Prune Hill kitchens. "
        "Linear-compressor symptoms are separated from a frosted evaporator, a failed fan, or an ice-maker fault with on-site tests. The cabinet and floor are protected while the machine is pulled. "
        "The diagnostic fee is a flat $99 and is credited toward an approved repair. It is not a Camas surcharge and it is not the repair total."
    ),
    "whirlpool-washer-repair-washougal-wa": (
        "Whirlpool washer repair in Washougal covers direct-drive and belt-drive top loaders, plus front loaders, in homes along the Columbia and up toward the hills. "
        "No-spin, no-drain, and lid-lock complaints are tested at the pump, the actuator or belt, and the lock before a control is blamed. A leaking door boot is quoted separately from a bearing job. "
        "Washougal visits use the flat $99 diagnostic fee, applied toward an approved repair, scheduled from Vancouver."
    ),
    "ge-refrigerator-repair-orchards-wa": (
        "GE Appliances refrigerator repair in Orchards serves northeast Vancouver kitchens where a Profile or standard French-door refrigerator is warm on one side, leaking at the ice maker, or frosting the evaporator. "
        "The damper, fans, and defrost circuit are tested before anyone assumes a sealed-system failure. GE Monogram built-ins are a different product line and are scheduled on the Monogram pages. "
        "Orchards visits use the flat $99 diagnostic fee, applied toward an approved repair."
    ),
    "kitchenaid-dishwasher-repair-hazel-dell-wa": (
        "KitchenAid dishwasher repair in Hazel Dell is for quiet built-in dishwashers that leave standing water, wash poorly, or leak onto the kitchen floor in established Hazel Dell houses. "
        "The filter, wash motor, diverter, and drain loop are checked before a control is replaced. The toe-kick and floor are protected during the test. "
        "The diagnostic fee is a flat $99, applied toward an approved repair, with no separate Hazel Dell charge."
    ),
    "frigidaire-range-repair-la-center-wa": (
        "Frigidaire range repair in La Center covers freestanding gas and electric ranges in town and in the surrounding acreage homes, where a burner stays cold or the oven will not ignite. "
        "Surface switches, elements, and oven igniters are tested in the kitchen. The appointment window accounts for the drive north from Vancouver. "
        "Diagnosis is a flat $99, applied toward an approved repair, and it is not the price of the repair itself."
    ),
    "electrolux-washer-repair-salmon-creek-wa": (
        "Electrolux washer repair in Salmon Creek is for front-load machines that will not drain, will not tumble, or leak at the door in Salmon Creek and Barberton laundry rooms. "
        "These washers are not diagnosed with Whirlpool test points. The pump, bellows, and motor control are checked after the model is confirmed. "
        "The visit uses the flat $99 diagnostic fee, applied toward an approved repair."
    ),
    "kenmore-refrigerator-repair-camas-wa": (
        "Kenmore refrigerator repair in Camas starts by reading the model tag, because Kenmore cabinets were built on more than one platform. A warm box in a Prune Hill or downtown Camas kitchen might be a defrost failure on one series and an inverter fault on another. "
        "USFix identifies the platform, tests the fans and defrost circuit, and then gives a repair price. Parts are not ordered from the Kenmore badge alone. "
        "The diagnostic fee is a flat $99, applied toward an approved repair."
    ),
    "speed-queen-washer-repair-battle-ground-wa": (
        "Speed Queen washer repair in Battle Ground is for residential top-load washers that will not spin, grind during agitate, or will not fill. These machines are mechanical, and a transmission or actuator fault is a repair decision, not an automatic replacement. "
        "USFix tests the lid switch, the drive, and the pump in the laundry room and explains the price before parts are ordered. Speed Queen kitchen appliances are not part of this service. "
        "Battle Ground visits use the flat $99 diagnostic fee, applied toward an approved repair."
    ),
    "bosch-range-repair-washougal-wa": (
        "Bosch range repair in Washougal covers slide-in and pro-style residential ranges that will not preheat or will not light a burner in Columbia River homes. "
        "The igniter or element and the control module are tested with the cabinetry protected. This is not a dishwasher call and it is not scheduled as a generic freestanding stove. "
        "The diagnostic fee is a flat $99, applied toward an approved repair. USFix does not claim Bosch authorization."
    ),
}


def major_brand_by_key(key: str) -> dict:
    return next(brand for brand in MAJOR_BRANDS if brand["key"] == key)


def major_appliance_slug(brand: dict, appliance_key: str) -> str:
    return f'{brand["key"]}-{appliance_key}-repair-vancouver-wa'


def major_city_slug(brand: dict, area_key: str) -> str:
    return f'{brand["key"]}-appliance-repair-{area_key}-wa'


def major_combo_slug(brand: dict, appliance_key: str, area_key: str) -> str:
    return f'{brand["key"]}-{appliance_key}-repair-{area_key}-wa'
