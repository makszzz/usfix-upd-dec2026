"""Luxury appliance brands, brand-appliance pages, 40 brand-city pages, and curated brand-appliance-city combos."""

from __future__ import annotations

# Flat $99 diagnostic fee applies to ALL luxury & built-in residential appliances.
# USFix does NOT claim factory authorization, certification, or manufacturer affiliation.

LUXURY_BRANDS = [
    {
        "key": "sub-zero",
        "name": "Sub-Zero",
        "slug": "sub-zero-appliance-repair",
        "tagline": "Built-in refrigerators, integrated columns, and freezer drawers engineered to be serviced for decades.",
        "image": "usfix-subzero-builtin",
        "secondary_image": "usfix-subzero-open",
        "alt": "Built-in stainless steel Sub-Zero refrigerator integrated into dark custom wood cabinetry",
        "secondary_alt": "Sub-Zero built-in refrigerator interior open showing digital temperature controls",
        "summary": (
            "Sub-Zero built-in refrigerators and integrated freezer columns are designed with dual compressors, vacuum-sealed doors, and serviceable components built to outlast ordinary freestanding units. "
            "USFix Appliance Repair diagnoses cooling loss, defrost issues, ice maker faults, condenser overheating, door gasket wear, and sealed-system problems across Vancouver, WA and Clark County."
        ),
        "details": [
            "Replacing a built-in Sub-Zero often involves costly custom millwork and panel modifications, making an accurate on-site diagnosis the smartest first step.",
            "Our technicians work carefully around custom cabinetry and hardwood floors, testing dual-evaporator airflow, thermistors, control boards, fans, and sealed-system pressures before giving you an upfront estimate.",
            "Every residential Sub-Zero visit uses our flat $99 diagnostic fee — applied toward your approved repair. USFix Appliance Repair is an independent local repair company and does not claim manufacturer authorization for Sub-Zero.",
        ],
        "categories": [
            {
                "key": "refrigerator",
                "name": "Refrigerator Repair",
                "slug": "sub-zero-refrigerator-repair-vancouver-wa",
                "image": "IMG_0916_7a65814c",
                "alt": "Sub-Zero built-in refrigerator opened during a residential diagnostic visit",
                "symptoms": ["Fresh food compartment warming", "Vacuum seal light or service wrench indicator", "Ice maker stopped or leaking", "Water beneath crisper drawers", "Condenser fan running loud or constantly", "Compressor and sealed-system cooling loss"],
                "lead": "When a Sub-Zero refrigerator stops holding crisp 34°–38°F temperatures or flashes a service code, prompt diagnostics protect both your groceries and your built-in kitchen cabinetry. USFix Appliance Repair services classic built-in, integrated column, and undercounter residential Sub-Zero refrigerators in Vancouver and Clark County.",
                "extra": "We inspect dual-evaporator thermistors, condenser cleanliness, damper controls, door gaskets, and sealed-system performance before quoting parts and labor. Keep doors closed while waiting for your appointment to preserve cold air.",
            },
            {
                "key": "freezer",
                "name": "Freezer Repair",
                "slug": "sub-zero-freezer-repair",
                "image": "usfix-freezer-evap-coil",
                "alt": "Evaporator coil before and after defrost system service on a residential freezer",
                "symptoms": ["Freezer warming above 0°F", "Heavy frost choking airflow vents", "Ice maker failing to harvest or overfilling", "Freezer drawer rails sticking or not sealing", "Evaporator fan squealing or stopped"],
                "lead": "Sub-Zero dedicated freezer columns and bottom freezer drawers rely on independent sealed systems and precise defrost cycles to keep food rock-solid without freezer burn. USFix diagnoses warming Sub-Zero freezers, frost buildup, fan failures, and ice-maker issues throughout Vancouver and Clark County.",
                "extra": "Before assuming a compressor has failed, we test defrost heaters, terminators, thermistors, drawer gaskets, and control boards accurately on site. Our flat $99 diagnostic fee is applied toward your approved repair.",
            },
            {
                "key": "built-in-refrigerator",
                "name": "Built-In Refrigerator Repair",
                "slug": "sub-zero-built-in-refrigerator-repair",
                "image": "IMG_1104_1b9baf95",
                "alt": "Built-in Sub-Zero refrigerator with top louvered grille in custom cabinetry",
                "symptoms": ["Top-mounted compressor compartment overheating", "Custom cabinet panels rubbing or misaligned", "Dual-zone temperature drift", "Condenser coil dust buildup triggering high-temp warnings", "Drain pan overflow or floor moisture"],
                "lead": "Built-in and panel-ready Sub-Zero refrigerators integrate flush into custom kitchen millwork and house top-mounted compressors, louvered grilles, and specialized hinge assemblies. USFix Appliance Repair services built-in Sub-Zero units across Vancouver and Clark County with full floor and cabinet protection.",
                "extra": "Because replacing a built-in unit can require reworking surrounding panels and cabinetry, an honest $99 diagnostic visit lets you compare repair costs against full replacement before committing.",
            },
        ],
    },
    {
        "key": "wolf",
        "name": "Wolf",
        "slug": "wolf-appliance-repair",
        "tagline": "Pro-style dual-fuel ranges, signature red-knob gas rangetops, built-in wall ovens, and cooktops.",
        "image": "usfix-wolf-rangetop",
        "secondary_image": "IMG_1685_f0cbe792",
        "alt": "Wolf 36-inch stainless steel gas rangetop with red knobs and center griddle",
        "secondary_alt": "Wolf 30-inch red-knob stainless steel gas range in a residential kitchen",
        "summary": (
            "Wolf cooking appliances deliver heavy-duty dual-stacked gas burners, precision infrared broilers, and dual-convection ovens built for serious home kitchens. "
            "USFix Appliance Repair diagnoses Wolf ranges, built-in wall ovens, and gas or electric cooktops across Vancouver, WA and Clark County."
        ),
        "details": [
            "Common Wolf cooking issues include continuous burner clicking, weak dual-stacked flame ignition, uneven oven temperatures, failed bake or broil elements, cooling-fan shutdowns, and control board faults.",
            "If you ever smell gas around a Wolf range or cooktop, leave the house immediately and contact your gas utility first. Once safe, our technician performs clean, accurate on-site diagnostics.",
            "Every residential Wolf service call uses our flat $99 diagnostic fee — applied toward your approved repair. USFix Appliance Repair is an independent service provider and does not claim manufacturer authorization for Wolf.",
        ],
        "categories": [
            {
                "key": "oven",
                "name": "Oven Repair",
                "slug": "wolf-oven-repair",
                "image": "usfix-wall-oven-lift",
                "alt": "Built-in double wall oven safely rolled onto a service lift during repair",
                "symptoms": ["Oven failing to preheat or holding wrong temperature", "Dual-convection fan noisy or stopped", "Error codes or blank display panel", "Door hinge sagging or failing to seal", "Hidden bake or infrared broil failure"],
                "lead": "Wolf single and double built-in wall ovens and range oven cavities use precision dual-convection blowers, multi-element heating circuits, and sensitive temperature probes. USFix Appliance Repair diagnoses Wolf oven heating, sensor, door-hinge, and control failures across Vancouver and Clark County.",
                "extra": "We use rolling wall-oven lifts and protective floor mats when pulling heavy built-in Wolf ovens from cabinetry. Our flat $99 diagnostic fee applies toward any approved repair.",
            },
            {
                "key": "range",
                "name": "Range Repair",
                "slug": "wolf-range-repair",
                "image": "IMG_1685_f0cbe792",
                "alt": "Wolf stainless steel residential range with signature red control knobs",
                "symptoms": ["Dual-stacked burners clicking without lighting", "Low simmer flame going out", "Gas or dual-fuel oven not reaching temperature", "Charbroiler or griddle burner failing to ignite", "Control relay or cooling fan faults"],
                "lead": "From 30-inch all-gas units to 48-inch dual-fuel pro ranges with griddles and double ovens, Wolf ranges demand methodical diagnostics across both gas manifolds and electronic controls. USFix services residential Wolf ranges across Vancouver and Clark County.",
                "extra": "We test spark modules, re-ignition electrodes, gas valves, oven elements, and temperature sensors accurately before quoting replacement parts — all starting with our flat $99 diagnostic fee, applied toward approved repairs.",
            },
            {
                "key": "cooktop",
                "name": "Cooktop Repair",
                "slug": "wolf-cooktop-repair",
                "image": "usfix-wolf-rangetop",
                "alt": "Wolf stainless steel pro gas rangetop with signature red knobs and center griddle",
                "symptoms": ["Nonstop spark clicking on one or more burners", "Burner electrode failing to light", "Simmer setting shutting off prematurely", "Radiant or induction zone error codes", "Damaged burner valves or control switches"],
                "lead": "Wolf rangetops, gas cooktops, and glass electric or induction cooktops are built into custom stone countertops where careful disassembly is critical. USFix Appliance Repair diagnoses Wolf burner ignition, spark modules, simmer valves, and heating-zone faults throughout Vancouver and Clark County.",
                "extra": "Every Wolf cooktop visit is covered by our flat $99 diagnostic fee — applied toward your approved repair — with upfront parts and labor pricing before any work proceeds.",
            },
        ],
    },
    {
        "key": "viking",
        "name": "Viking",
        "slug": "viking-appliance-repair",
        "tagline": "Professional-grade Viking ranges, ovens, cooktops, built-in refrigerators, freezers, and dishwashers.",
        "image": "IMG_8341_5cf73d2a",
        "secondary_image": "usfix-builtin-fridge-top",
        "alt": "Viking six-burner stainless steel residential rangetop in a marble countertop kitchen",
        "secondary_alt": "Technician inspecting the top compressor compartment of a built-in stainless refrigerator",
        "summary": (
            "Viking appliances bring heavy-duty commercial styling into residential kitchens across Clark County — spanning signature gas and dual-fuel ranges, wall ovens, cooktops, built-in refrigerators, standalone freezers, and stainless dishwashers. "
            "USFix Appliance Repair services the full Viking residential kitchen suite across Vancouver, WA and Clark County."
        ),
        "details": [
            "We diagnose both Viking cooking appliances (ranges, ovens, and cooktops) and Viking refrigeration and cleaning appliances (built-in refrigerators, freezers, and dishwashers) under one local roof.",
            "Whether you have a Viking range burner that clicks nonstop, a built-in Viking refrigerator losing temperature, or a Viking dishwasher refusing to drain, our technician tests components accurately on site before recommending parts.",
            "Every residential Viking appointment uses our flat $99 diagnostic fee — applied toward your approved repair. USFix Appliance Repair does not claim manufacturer authorization or affiliation for Viking.",
        ],
        "categories": [
            {
                "key": "refrigerator",
                "name": "Refrigerator Repair",
                "slug": "viking-refrigerator-repair",
                "image": "usfix-builtin-fridge-top",
                "alt": "Technician on a step ladder diagnosing the upper compressor compartment of a built-in stainless refrigerator",
                "symptoms": ["Fresh food section warming or freezing produce", "Ice maker stopped or leaking", "Evaporator coils icing over", "Loud condenser or evaporator fan", "High-temperature alarm or compressor cycling"],
                "lead": "Built-in Viking refrigerators and integrated columns require careful handling of overhead compressor compartments, dual-airflow dampers, and electronic thermistors. USFix Appliance Repair provides residential Viking refrigerator diagnostics and repair across Vancouver, WA and Clark County.",
                "extra": "We inspect airflow, defrost heaters, fans, thermistors, control boards, and sealed-system pressures on site. Our flat $99 diagnostic fee applies toward your approved repair.",
            },
            {
                "key": "freezer",
                "name": "Freezer Repair",
                "slug": "viking-freezer-repair",
                "image": "usfix-freezer-evap-coil",
                "alt": "Residential freezer evaporator coil before and after defrost system repair",
                "symptoms": ["Freezer failing to hold 0°F", "Heavy frost on rear interior panels", "Door gasket torn or failing to seal", "Ice buildup on the freezer floor", "Start relay or compressor clicking"],
                "lead": "Viking built-in freezer columns and freezer compartments protect large household food stores and integrate seamlessly into custom kitchens. USFix diagnoses Viking defrost failures, evaporator fans, door seals, and temperature controls throughout Vancouver and Clark County.",
                "extra": "Keep the freezer closed while waiting for your appointment. Our flat $99 diagnostic fee covers full on-site testing and is applied toward your approved repair.",
            },
            {
                "key": "oven",
                "name": "Oven Repair",
                "slug": "viking-oven-repair",
                "image": "IMG_8551_c1fadd24",
                "alt": "Built-in double wall oven in a residential kitchen",
                "symptoms": ["Gas oven failing to light or slow to preheat", "Electric bake or broil element open", "Uneven baking or inaccurate temperatures", "Convection fan rattling or stalled", "Door hinge weak or not closing flush"],
                "lead": "Viking single and double wall ovens and range oven cavities rely on high-output bake igniters, heavy-duty elements, and precision thermostats. USFix Appliance Repair diagnoses Viking oven heating, thermostat, hinge, and convection faults across Vancouver and Clark County.",
                "extra": "We protect floors and cabinetry during every built-in wall oven pull, and our flat $99 diagnostic fee is credited toward any approved repair.",
            },
            {
                "key": "range",
                "name": "Range Repair",
                "slug": "viking-range-repair",
                "image": "IMG_8341_5cf73d2a",
                "alt": "Viking six-burner stainless steel residential range top",
                "symptoms": ["Surface burners clicking continuously", "Gas burner refusing to ignite", "Oven cavity not holding bake temperature", "Griddle or infrared broiler failure", "Thermostat or spark module fault"],
                "lead": "Viking pro-style gas and dual-fuel ranges are built to be serviced rather than replaced. USFix Appliance Repair diagnoses Viking spark modules, igniters, gas valves, thermostats, and oven elements for homeowners across Vancouver and Clark County.",
                "extra": "If you ever smell gas near a Viking range, evacuate and contact your gas utility first. Once cleared safe, our technician diagnoses the range at our flat $99 diagnostic fee, applied toward approved repairs.",
            },
            {
                "key": "cooktop",
                "name": "Cooktop Repair",
                "slug": "viking-cooktop-repair",
                "image": "usfix-cooktop-gas-flames",
                "alt": "Gas cooktop burners serviced and tested for even blue flames",
                "symptoms": ["Igniters clicking after burner lights", "Weak or uneven gas flame", "Seized burner valve or knob stem", "Electric radiant element not heating", "Spark module failure across multiple burners"],
                "lead": "Viking built-in gas and electric cooktops and rangetops sit flush in custom countertops and require clean, methodical burner and electrical diagnostics. USFix repairs residential Viking cooktops throughout Vancouver and Clark County.",
                "extra": "We test spark modules, switches, igniter electrodes, and heating elements accurately before quoting parts — all under our flat $99 diagnostic fee applied toward approved repairs.",
            },
            {
                "key": "dishwasher",
                "name": "Dishwasher Repair",
                "slug": "viking-dishwasher-repair",
                "image": "usfix-dishwasher-side",
                "alt": "Built-in stainless residential dishwasher pulled onto floor protection for pump diagnostics",
                "symptoms": ["Standing water in the tub", "Dishes coming out dirty or wet", "Water leaking onto kitchen flooring", "Circulation wash pump humming", "Control panel unresponsive or flashing"],
                "lead": "Viking built-in stainless dishwashers pair quiet operation with heavy-duty stainless tubs and heating circuits. USFix Appliance Repair diagnoses Viking drain pumps, wash motors, inlet valves, door seals, and control boards across Vancouver and Clark County.",
                "extra": "We protect hardwood and stone floors during under-tub service and apply our flat $99 diagnostic fee toward any approved repair.",
            },
        ],
    },
    {
        "key": "thermador",
        "name": "Thermador",
        "slug": "thermador-appliance-repair",
        "tagline": "Precision Thermador Star-burner ranges, Freedom refrigeration columns, wall ovens, cooktops, and dishwashers.",
        "image": "usfix-bluestar-range",
        "secondary_image": "usfix-range-board-diag",
        "alt": "Pro-style six-burner stainless residential gas range prepared for diagnostic service",
        "secondary_alt": "Slide-in double-oven range control electronics and cooling fans undergoing diagnostics",
        "summary": (
            "Thermador kitchens combine signature Star-burner gas ranges and cooktops with Freedom integrated refrigeration columns, Masterpiece wall ovens, and Sapphire or Emerald dishwashers. "
            "USFix Appliance Repair provides full-line residential Thermador diagnostics and repair across Vancouver, WA and Clark County."
        ),
        "details": [
            "We service Thermador built-in refrigerators, freezer columns, wall ovens, pro ranges, gas and induction cooktops, and dishwashers with modern diagnostic meters and cabinet-safe work practices.",
            "From ExtraLow simmer potentiometer issues and Star-burner ignition faults to Freedom column cooling issues and dishwasher drain errors, we isolate the true failed component before recommending parts.",
            "Every residential Thermador visit uses our flat $99 diagnostic fee — applied toward your approved repair. USFix Appliance Repair is an independent local service provider and does not claim manufacturer authorization for Thermador.",
        ],
        "categories": [
            {
                "key": "refrigerator",
                "name": "Refrigerator Repair",
                "slug": "thermador-refrigerator-repair",
                "image": "usfix-kitchenaid-fridge-job",
                "alt": "Stainless steel residential refrigerator undergoing interior component service",
                "symptoms": ["Built-in column warming or fluctuating", "Ice maker stopped or leaking", "Defrost drain icing over", "Evaporator or condenser fan noisy", "Control display error codes"],
                "lead": "Thermador Freedom integrated refrigerator columns and built-in bottom-freezer units house precision sensors, variable-speed fans, and dedicated compressors. USFix diagnoses Thermador refrigeration issues across Vancouver, WA and Clark County.",
                "extra": "We inspect thermistors, defrost components, water valves, door seals, and sealed systems on site — starting with our flat $99 diagnostic fee applied toward approved repairs.",
            },
            {
                "key": "freezer",
                "name": "Freezer Repair",
                "slug": "thermador-freezer-repair",
                "image": "usfix-freezer-evap-coil",
                "alt": "Residential freezer evaporator coil before and after professional defrost repair",
                "symptoms": ["Freezer column warming above safe temperatures", "Heavy frost blocking vents", "Ice maker failing to fill or eject", "Door seal leaking warm air", "High-temperature alarm sounding"],
                "lead": "Thermador built-in freezer columns and freezer drawers require accurate defrost, thermistor, and airflow diagnostics to prevent food spoilage and protect custom cabinet surrounds. USFix services Thermador freezers throughout Vancouver and Clark County.",
                "extra": "Keep the freezer closed while waiting for service. Our flat $99 diagnostic fee covers the full on-site inspection and is applied toward your approved repair.",
            },
            {
                "key": "oven",
                "name": "Oven Repair",
                "slug": "thermador-oven-repair",
                "image": "usfix-wall-oven-boards",
                "alt": "Built-in wall oven pulled out onto protective mat showing top control boards and wiring",
                "symptoms": ["Wall oven failing to heat or preheating slowly", "Convection fan noisy or stalled", "Touch display unresponsive or showing fault codes", "Steam or self-clean latch stuck", "Temperature off by 25°F or more"],
                "lead": "Thermador Masterpiece and Professional single and double wall ovens feature sophisticated relay boards, precision temperature sensors, and multi-mode heating elements. USFix Appliance Repair diagnoses Thermador ovens cleanly across Vancouver and Clark County.",
                "extra": "We use dedicated lift carts and floor protection for built-in wall ovens, and our flat $99 diagnostic fee applies toward any approved repair.",
            },
            {
                "key": "range",
                "name": "Range Repair",
                "slug": "thermador-range-repair",
                "image": "usfix-bluestar-range",
                "alt": "Pro-style stainless steel six-burner gas range in a modern residential kitchen",
                "symptoms": ["Star burner failing to ignite or clicking constantly", "ExtraLow simmer cycling erratically", "Dual-fuel or gas oven not holding heat", "Cooling blower loud or shutting range down", "Griddle or broil element failure"],
                "lead": "Thermador Pro Harmony and Pro Grand gas and dual-fuel ranges pair Star-burner ignition modules and ExtraLow simmer controllers with high-output oven cavities. USFix services residential Thermador ranges throughout Vancouver and Clark County.",
                "extra": "If you smell gas, evacuate and call your gas utility immediately. Otherwise book online or call for our flat $99 diagnostic visit, applied toward your approved repair.",
            },
            {
                "key": "cooktop",
                "name": "Cooktop Repair",
                "slug": "thermador-cooktop-repair",
                "image": "usfix-cooktop-pcb-diag",
                "alt": "Built-in residential cooktop burners and control circuit board during diagnostic service",
                "symptoms": ["Star burner clicking continuously", "Potentiometer or simmer controller fault", "Induction or radiant zone error code", "Touch panel unresponsive", "Burner flame weak or failing to stay lit"],
                "lead": "Thermador gas Star-burner cooktops, pro rangetops, and electric or induction cooktops require careful board-level and ignition diagnostics without damaging surrounding stone counters. USFix repairs Thermador cooktops across Vancouver and Clark County.",
                "extra": "Every visit starts with our flat $99 diagnostic fee — applied toward your approved repair — with upfront parts and labor pricing.",
            },
            {
                "key": "dishwasher",
                "name": "Dishwasher Repair",
                "slug": "thermador-dishwasher-repair",
                "image": "usfix-dishwasher-pump",
                "alt": "Built-in residential dishwasher positioned on floor protection for pump and drain service",
                "symptoms": ["Error codes such as drain or water-supply faults", "Standing water left after cycle", "Poor drying or heating failure", "Water leaking under panel-ready front", "Circulation pump noisy or weak"],
                "lead": "Thermador Sapphire, Emerald, and Star Sapphire dishwashers share advanced European sump, circulation-heater, and AquaStop leak-detection engineering. USFix Appliance Repair diagnoses Thermador dishwashers across Vancouver and Clark County.",
                "extra": "We inspect drain pumps, heat pumps, water inlet valves, and leak trays on protective mats, with our flat $99 diagnostic fee credited toward approved repairs.",
            },
        ],
    },
    {
        "key": "ge-monogram",
        "name": "GE Monogram",
        "slug": "ge-monogram-appliance-repair",
        "tagline": "Luxury GE Monogram built-in refrigerators, freezers, pro ranges, wall ovens, cooktops, and dishwashers.",
        "image": "usfix-monogram-fridge",
        "secondary_image": "usfix-wall-oven-lift",
        "alt": "GE Monogram built-in stainless French-door refrigerator undergoing technician freezer and cooling service",
        "secondary_alt": "Built-in double wall oven on a service lift cart in a residential kitchen",
        "summary": (
            "GE Monogram appliances bring architectural stainless styling and high-capacity performance to custom Clark County kitchens — from built-in louvered refrigerators and freezer columns to brass-burner pro ranges, Advantium/wall ovens, cooktops, and quiet dishwashers. "
            "USFix Appliance Repair services the complete residential GE Monogram lineup across Vancouver, WA and Clark County."
        ),
        "details": [
            "Our technicians have hands-on field experience with GE Monogram built-in refrigerators, freezer drawers, double wall ovens, pro ranges, cooktops, and dishwashers.",
            "We diagnose cooling loss, thermistor and inverter failures, burner spark faults, oven relay boards, and dishwasher pumps accurately on site before providing an upfront quote.",
            "Every residential GE Monogram visit uses our flat $99 diagnostic fee — applied toward your approved repair. USFix Appliance Repair is an independent local repair company and does not claim manufacturer authorization.",
        ],
        "categories": [
            {
                "key": "refrigerator",
                "name": "Refrigerator Repair",
                "slug": "ge-monogram-refrigerator-repair",
                "image": "usfix-monogram-fridge",
                "alt": "GE Monogram built-in stainless steel French-door refrigerator being serviced by a USFix technician",
                "symptoms": ["Built-in fresh food or freezer compartment warming", "Inverter board or compressor failure", "Ice maker stopped or leaking", "Evaporator fan noisy or frost-bound", "Water leaking under bottom freezer drawer"],
                "lead": "GE Monogram built-in French-door, side-by-side, and integrated column refrigerators combine variable-speed inverter compressors with multi-zone airflow dampers. USFix Appliance Repair diagnoses GE Monogram refrigerators throughout Vancouver, WA and Clark County.",
                "extra": "We protect hardwood flooring while servicing bottom freezer drawers, overhead condenser sections, fans, thermistors, and sealed systems — all starting with our flat $99 diagnostic fee applied toward approved repairs.",
            },
            {
                "key": "freezer",
                "name": "Freezer Repair",
                "slug": "ge-monogram-freezer-repair",
                "image": "usfix-freezer-evap-coil",
                "alt": "Freezer evaporator coil cleaned and restored after defrost system repair",
                "symptoms": ["Freezer column or drawer not holding 0°F", "Frost blocking evaporator airflow", "Drawer glide misaligned or not sealing", "Ice maker frozen solid or not filling", "Compressor inverter fault"],
                "lead": "GE Monogram integrated freezer columns and built-in freezer drawers depend on balanced defrost heaters, thermistors, and sealed drawer gaskets. USFix diagnoses warming or frosted GE Monogram freezers across Vancouver and Clark County.",
                "extra": "Keep the freezer closed while waiting for your appointment. Our flat $99 diagnostic fee is credited directly toward your approved repair.",
            },
            {
                "key": "oven",
                "name": "Oven Repair",
                "slug": "ge-monogram-oven-repair",
                "image": "usfix-wall-oven-lift",
                "alt": "Built-in double wall oven safely rolled onto a rolling lift cart during service",
                "symptoms": ["Wall oven failing to heat or preheating slowly", "Convection fan rattling or stopped", "F-code control board faults", "French-door or drop-down hinge misaligned", "Self-clean thermal fuse tripped"],
                "lead": "GE Monogram Statement and Minimalist single and double wall ovens feature heavy-duty doors, precision convection systems, and multi-relay control boards. USFix Appliance Repair services GE Monogram wall ovens across Vancouver and Clark County.",
                "extra": "We bring dedicated lift equipment and floor protection for built-in wall ovens, and apply our flat $99 diagnostic fee toward approved repairs.",
            },
            {
                "key": "range",
                "name": "Range Repair",
                "slug": "ge-monogram-range-repair",
                "image": "usfix-gas-range-open",
                "alt": "Slide-in stainless gas range opened during burner assembly and blower diagnostics",
                "symptoms": ["Dual-flame stacked burners clicking or not igniting", "Gas or dual-fuel oven baking unevenly", "Griddle or grill burner not heating", "Control knobs or switches failing", "Cooling fan loud or error codes displayed"],
                "lead": "GE Monogram 30-, 36-, and 48-inch pro-style gas and dual-fuel ranges combine high-output stacked burners with precision oven cavities. USFix diagnoses GE Monogram spark modules, gas valves, igniters, elements, and control boards across Vancouver and Clark County.",
                "extra": "Evacuate and call your gas utility first if you ever smell gas. Otherwise schedule our flat $99 diagnostic visit, applied toward your approved repair.",
            },
            {
                "key": "cooktop",
                "name": "Cooktop Repair",
                "slug": "ge-monogram-cooktop-repair",
                "image": "usfix-cooktop-gas-flames",
                "alt": "Five-burner stainless steel gas cooktop serviced and tested with blue flames",
                "symptoms": ["Burner clicking continuously", "Gas flame weak or failing to light", "Induction or radiant zone unresponsive", "Burner switch harness shorted", "Error code on touch control panel"],
                "lead": "GE Monogram gas rangetops, counter-mounted gas cooktops, and electric or induction cooktops require accurate diagnostics beneath the cooktop deck without disturbing surrounding stonework. USFix repairs GE Monogram cooktops across Vancouver and Clark County.",
                "extra": "Every appointment starts with our flat $99 diagnostic fee — applied toward your approved repair — and transparent upfront pricing.",
            },
            {
                "key": "dishwasher",
                "name": "Dishwasher Repair",
                "slug": "ge-monogram-dishwasher-repair",
                "image": "usfix-dishwasher-pump",
                "alt": "Built-in residential dishwasher undergoing pump and valve replacement with genuine GE replacement parts",
                "symptoms": ["Standing water remaining after cycle", "Dishes coming out dirty or spotted", "Water leaking onto kitchen floor", "Wash pump humming or weak spray pressure", "Control panel dead or flashing codes"],
                "lead": "GE Monogram built-in stainless and panel-ready dishwashers use high-pressure wash manifolds, turbidity sensors, and quiet drain systems. USFix Appliance Repair diagnoses GE Monogram dishwasher pumps, valves, seals, and electronics across Vancouver and Clark County.",
                "extra": "We use padded floor blankets during under-tub service, and our flat $99 diagnostic fee is applied toward your approved repair.",
            },
        ],
    },
    {
        "key": "jenn-air",
        "name": "JennAir",
        "slug": "jenn-air-appliance-repair",
        "tagline": "Pro-style Jenn-Air double-oven gas ranges, downdraft ranges, and built-in wall ovens.",
        "image": "usfix-jennair-range",
        "secondary_image": "usfix-jennair-builtin-fridge",
        "alt": "Jenn-Air 48-inch stainless steel six-burner gas range with griddle and USFix tool bag",
        "secondary_alt": "Built-in Jenn-Air stainless side-by-side refrigerator undergoing dispenser service",
        "summary": (
            "Jenn-Air cooking appliances combine bold stainless design with high-output gas burners, dual-fuel ranges, and precision convection wall ovens. "
            "USFix Appliance Repair diagnoses Jenn-Air ovens and ranges throughout Vancouver, WA and Clark County."
        ),
        "details": [
            "We diagnose Jenn-Air gas ignition issues, dual-fuel oven bake/broil faults, temperature probe drift, relay control boards, and cooling blower errors on site.",
            "Every residential Jenn-Air visit uses our flat $99 diagnostic fee — applied toward your approved repair — with upfront parts and labor pricing before any work begins.",
            "USFix Appliance Repair is an independent local appliance repair company and does not claim manufacturer authorization for Jenn-Air.",
        ],
        "categories": [
            {
                "key": "oven",
                "name": "Oven Repair",
                "slug": "jenn-air-oven-repair",
                "image": "usfix-wall-oven-boards",
                "alt": "Built-in wall oven control boards and wiring undergoing diagnostic testing",
                "symptoms": ["Oven failing to heat or preheating slowly", "Touchscreen or control board unresponsive", "Uneven baking or temperature drift", "Self-clean thermal fuse tripped", "Convection fan noisy"],
                "lead": "Jenn-Air single and double built-in wall ovens and range oven cavities rely on precision temperature probes, hidden elements, and relay boards. USFix diagnoses Jenn-Air ovens across Vancouver and Clark County under our flat $99 diagnostic fee, applied toward approved repairs.",
                "extra": "We use dedicated rolling lift carts and floor protection for heavy built-in wall ovens.",
            },
            {
                "key": "range",
                "name": "Range Repair",
                "slug": "jenn-air-range-repair",
                "image": "usfix-jennair-range",
                "alt": "Jenn-Air 48-inch stainless steel pro gas range with griddle and double ovens",
                "symptoms": ["Surface burners clicking or not lighting", "Griddle burner failing to ignite", "Oven cavity not reaching bake temperature", "Error codes on digital display", "Downdraft or cooling blower noise"],
                "lead": "From 30-inch slide-in ranges to 48-inch commercial-style Jenn-Air pro gas ranges with built-in griddles and double ovens, USFix diagnoses ignition, gas valve, heating, and control faults across Vancouver and Clark County.",
                "extra": "Every visit starts with our flat $99 diagnostic fee, applied toward your approved repair.",
            },
        ],
    },
]

# 5 flagship luxury brands that get dedicated Brand + City pages across all 8 non-Vancouver
# primary service areas (Vancouver is covered directly by each brand's Vancouver hub page).
# 5 brands × 8 cities = 40 uniquely crafted Brand + City local landing pages!
FLAGSHIP_LUXURY_KEYS = ["sub-zero", "wolf", "viking", "thermador", "ge-monogram"]

# City-specific luxury kitchen context used to craft genuinely unique, non-repetitive
# local narratives for each Brand + City page (combined with brand-specific technical focus).
LUXURY_CITY_INTROS: dict[tuple[str, str], str] = {
    # SUB-ZERO × 8 primary cities
    ("sub-zero", "camas"): (
        "Camas custom homes around Prune Hill, Lacamas Shores, and Grass Valley commonly rely on built-in Sub-Zero refrigerators and integrated freezer columns set flush into custom millwork. "
        "Because replacing a built-in column often disrupts surrounding cabinetry and matching panels, scheduling an accurate on-site diagnosis in your home is the practical first move. "
        "We test dual compressors, thermistors, condenser fans, ice makers, and sealed-system performance on protective floor mats, applying our flat $99 diagnostic fee toward your approved repair."
    ),
    ("sub-zero", "washougal"): (
        "Washougal hillside residences and river-view custom kitchens frequently house built-in Sub-Zero refrigerators and freezer drawers where food preservation depends on steady dual-zone cooling. "
        "Our technicians travel east past Camas by confirmed appointment, inspecting vacuum door gaskets, evaporator defrost heaters, control boards, and condenser airflow without guesswork. "
        "Keep both doors closed while waiting for your Washougal visit — our flat $99 diagnostic fee covers the inspection and is credited toward your approved repair."
    ),
    ("sub-zero", "battle-ground"): (
        "Battle Ground acreage estates and custom homes north of Vancouver often feature 36- to 48-inch Sub-Zero built-in refrigerators alongside dedicated freezer columns for large household storage. "
        "When temperatures drift, service wrench lights flash, or an ice maker leaks onto hardwood flooring, USFix dispatches directly from Vancouver with diagnostic meters and sealed-system testing experience. "
        "Every Battle Ground Sub-Zero call uses our flat $99 diagnostic fee, applied directly toward your approved repair."
    ),
    ("sub-zero", "ridgefield"): (
        "Growing Ridgefield custom neighborhoods and country-club residences along the north I-5 corridor frequently pair Sub-Zero built-in refrigeration with high-end cooking suites. "
        "When a fresh-food compartment warms up, frost builds on a freezer column, or a condenser fan runs constantly, we diagnose the exact component on site before quoting parts and labor. "
        "Our Ridgefield visits are scheduled from our Vancouver base at a flat $99 diagnostic fee, applied toward any approved repair."
    ),
    ("sub-zero", "la-center"): (
        "Homeowners in La Center with built-in Sub-Zero refrigerators or freezer columns do not need to coordinate distant out-of-county service centers. "
        "USFix Appliance Repair schedules Sub-Zero cooling, defrost, gasket, ice-maker, and compressor diagnostics directly along our north Clark County route from Vancouver. "
        "We confirm your arrival window ahead of time, explain every finding clearly, and credit our flat $99 diagnostic fee toward your approved repair."
    ),
    ("sub-zero", "hazel-dell"): (
        "Remodeled kitchens and custom homes throughout Hazel Dell sit just minutes in your home, making scheduled Sub-Zero refrigerator and freezer service straightforward. "
        "Whether your classic 500/600-series built-in shows warm zones or a newer Designer column triggers a vacuum-condenser alert, we test thermistors, fans, valves, and relays on site. "
        "Our flat $99 diagnostic fee covers the complete inspection and applies toward your approved repair."
    ),
    ("sub-zero", "salmon-creek"): (
        "Salmon Creek hillside homes and upscale subdivisions between Hazel Dell and Ridgefield regularly call USFix for Sub-Zero built-in refrigerator and freezer repairs. "
        "We protect hardwood floors and custom wood panels while diagnosing cooling loss, ice-maker leaks, frost accumulation, and noisy evaporator or condenser fans. "
        "Every Salmon Creek Sub-Zero visit starts with our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    ("sub-zero", "orchards"): (
        "Orchards homeowners in northeast Vancouver with built-in Sub-Zero refrigeration are on our regular Clark County route. "
        "Rather than guessing at pricey control boards or assuming a unit needs replacement, our technician verifies airflow, defrost circuits, door seals, and sealed-system pressures on site. "
        "You receive an upfront estimate before work starts, and our flat $99 diagnostic fee is credited toward approved repairs."
    ),

    # WOLF × 8 primary cities
    ("wolf", "camas"): (
        "Camas chef kitchens in Prune Hill, Lacamas Shores, and downtown custom builds frequently center on Wolf 36- and 48-inch dual-fuel ranges, red-knob rangetops, and built-in double wall ovens. "
        "USFix Appliance Repair diagnoses nonstop burner clicking, weak dual-stacked simmer ignition, dual-convection oven temperature drift, and control relay faults across Camas. "
        "We protect custom counters and cabinetry during every service visit, and our flat $99 diagnostic fee is applied toward your approved repair."
    ),
    ("wolf", "washougal"): (
        "Washougal homeowners cooking on Wolf gas ranges, built-in wall ovens, or pro rangetops can count on scheduled local diagnostics dispatched along our east Clark County corridor. "
        "Whether a dual-stacked burner refuses to stay lit on low simmer or a wall oven throws an error code before dinner, we test spark modules, electrodes, temperature probes, and elements accurately on site. "
        "Our flat $99 diagnostic fee covers every Wolf cooking appliance and applies toward approved repairs."
    ),
    ("wolf", "battle-ground"): (
        "Custom residences and kitchen remodels in Battle Ground often feature Wolf all-gas or dual-fuel pro ranges and built-in wall ovens designed for heavy family cooking. "
        "Our technicians travel north from Vancouver equipped with rolling oven lifts and electrical test meters to diagnose ignition faults, bake/broil element failures, cooling fans, and thermostats safely. "
        "If you smell gas, call your gas utility first; otherwise book our flat $99 diagnostic visit, credited toward approved repairs."
    ),
    ("wolf", "ridgefield"): (
        "Ridgefield custom homes along the north I-5 corridor frequently outfit modern islands with Wolf red-knob rangetops, induction or gas cooktops, and stacked wall ovens. "
        "USFix Appliance Repair resolves continuous spark clicking, uneven baking, broil failures, and unresponsive touch displays with transparent parts-and-labor pricing after diagnosis. "
        "Every Ridgefield Wolf visit uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    ("wolf", "la-center"): (
        "La Center homeowners with Wolf ranges, ovens, or cooktops receive experienced luxury cooking diagnostics scheduled along our north Clark County route from Vancouver. "
        "We diagnose propane and natural-gas Wolf ignition modules, simmer valves, oven sensors, and hidden heating elements carefully so your kitchen stays safe and reliable. "
        "Our flat $99 diagnostic fee applies toward any approved repair, with no surprise add-ons."
    ),
    ("wolf", "hazel-dell"): (
        "Upgraded residential kitchens in Hazel Dell sit right along our I-5 and Highway 99 corridor near Vancouver, giving homeowners convenient access to Wolf range, oven, and cooktop diagnostics. "
        "From stubborn spark-module clicking to a wall oven that stopped heating after self-clean, our technician pinpoints the failed part before quoting the repair. "
        "Every Hazel Dell Wolf call is covered by our flat $99 diagnostic fee, applied toward approved repairs."
    ),
    ("wolf", "salmon-creek"): (
        "Salmon Creek homes featuring Wolf dual-fuel ranges, built-in wall ovens, or counter-mounted gas cooktops rely on USFix for accurate, cabinet-safe cooking repairs. "
        "We test dual-convection blowers, infrared broilers, gas igniters, and control boards methodically so you only replace what actually failed. "
        "Our flat $99 diagnostic fee covers every residential Wolf appointment in Salmon Creek and applies toward approved repairs."
    ),
    ("wolf", "orchards"): (
        "Orchards kitchens with Wolf ranges, ovens, or cooktops are right along our northeast Vancouver dispatch corridor, simplifying scheduling for urgent cooking failures. "
        "We inspect burner ignition harnesses, temperature probes, door hinges, and heating circuits on site, explaining your exact repair price before work begins. "
        "Our flat $99 diagnostic fee applies toward any approved Wolf repair."
    ),

    # VIKING × 8 primary cities
    ("viking", "camas"): (
        "Camas luxury kitchens regularly feature full Viking suites — from heavy-duty 6-burner gas ranges and wall ovens to built-in Viking refrigerators, freezer columns, cooktops, and stainless dishwashers. "
        "USFix Appliance Repair services the entire residential Viking lineup in Camas, diagnosing ignition modules, bake igniters, refrigeration cooling loss, and dishwasher pump faults on site. "
        "Every Camas Viking call uses our flat $99 diagnostic fee, applied directly toward your approved repair."
    ),
    ("viking", "washougal"): (
        "Washougal homeowners with Viking ranges, ovens, cooktops, built-in refrigerators, freezers, or dishwashers can schedule experienced luxury repair dispatched east from Vancouver. "
        "Whether a Viking gas range clicks continuously, a built-in refrigerator warms above 40°F, or a dishwasher leaves standing water, we verify the exact failure before quoting parts. "
        "Our flat $99 diagnostic fee applies to every Viking appliance and is credited toward approved repairs."
    ),
    ("viking", "battle-ground"): (
        "Battle Ground custom homes and acreage kitchens often pair pro-style Viking gas ranges and wall ovens with built-in Viking refrigerators and freezers. "
        "USFix dispatches north from Vancouver to test Viking spark modules, thermostats, oven elements, defrost systems, compressor relays, and dishwasher pumps accurately on site. "
        "Every Battle Ground Viking appointment uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    ("viking", "ridgefield"): (
        "Viking appliance repair in Ridgefield covers the full residential Viking lineup across north Clark County — ranges, wall ovens, cooktops, built-in refrigerators, freezers, and dishwashers. "
        "Our technician protects custom cabinetry and hardwood floors while testing gas manifolds, convection fans, cooling thermistors, and circulation pumps on site. "
        "You get an upfront repair estimate before work starts, and our flat $99 diagnostic fee is credited toward your approved repair."
    ),
    ("viking", "la-center"): (
        "La Center residents running Viking pro ranges, wall ovens, built-in refrigeration, or dishwashers can schedule dependable north-county service directly through our Vancouver office. "
        "We diagnose both cooking and cooling Viking systems accurately on the first visit, avoiding trial-and-error part swapping. "
        "Every La Center Viking visit uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    ("viking", "hazel-dell"): (
        "Hazel Dell homeowners with Viking ranges, cooktops, wall ovens, built-in refrigerators, freezers, or dishwashers benefit from convenient scheduling just north of Vancouver. "
        "From noisy evaporator fans and weak oven igniters to leaking dishwasher pumps, we test every circuit cleanly before recommending a repair. "
        "Our flat $99 diagnostic fee covers all residential Viking appliances and applies toward approved repairs."
    ),
    ("viking", "salmon-creek"): (
        "Salmon Creek kitchens outfitted with Viking pro ranges, double ovens, built-in refrigerators, or dishwashers trust USFix for careful, upfront residential diagnostics. "
        "We carry specialized testing gear and rolling oven lifts so heavy stainless Viking units are serviced cleanly without scratching cabinets or flooring. "
        "Every Salmon Creek Viking visit uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    ("viking", "orchards"): (
        "Orchards homeowners in northeast Vancouver with Viking cooking, refrigeration, or dishwashing appliances can schedule prompt local diagnostics along our east-side route. "
        "Whether you need burner ignition service, wall-oven calibration, built-in refrigerator cooling repair, or dishwasher drainage work, we price the repair clearly before work begins. "
        "Our flat $99 diagnostic fee applies toward any approved Viking repair."
    ),

    # THERMADOR × 8 primary cities
    ("thermador", "camas"): (
        "Camas custom homes in Lacamas Shores, Prune Hill, and newer east-county builds frequently showcase full Thermador kitchen packages — Star-burner Pro Grand ranges, Freedom built-in refrigerator and freezer columns, Masterpiece wall ovens, cooktops, and Sapphire dishwashers. "
        "USFix Appliance Repair diagnoses Thermador ExtraLow simmer controls, Freedom column thermistors, oven relay boards, and dishwasher heat pumps right in your home. "
        "Every Camas Thermador visit uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    ("thermador", "washougal"): (
        "Washougal kitchens equipped with Thermador Star-burner cooktops, pro ranges, wall ovens, Freedom refrigeration columns, or dishwashers receive scheduled local service dispatched from Vancouver. "
        "We troubleshoot electronic ignition modules, uneven oven heating, built-in freezer frost issues, and AquaStop dishwasher drainage codes accurately on site. "
        "Our flat $99 diagnostic fee covers every Thermador appliance and is credited toward your approved repair."
    ),
    ("thermador", "battle-ground"): (
        "Battle Ground custom residences with Thermador cooking and refrigeration suites rely on accurate, board-level diagnostics rather than guesswork. "
        "USFix travels north from Vancouver to service Thermador built-in refrigerators, freezer columns, wall ovens, Star-burner ranges, cooktops, and dishwashers with cabinet-safe floor protection. "
        "Every Battle Ground Thermador visit starts with our flat $99 diagnostic fee, applied toward approved repairs."
    ),
    ("thermador", "ridgefield"): (
        "Newer luxury developments and custom acreage builds in Ridgefield frequently install Thermador Freedom refrigeration columns, Star-burner gas ranges, induction cooktops, wall ovens, and quiet dishwashers. "
        "Our technicians diagnose cooling drift, simmer potentiometers, touch-control faults, and wash-pump errors on site with upfront quotes before any repair begins. "
        "Every Ridgefield Thermador call uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    ("thermador", "la-center"): (
        "La Center homeowners with Thermador built-in refrigeration, Star-burner ranges, wall ovens, cooktops, or dishwashers can book local north-county diagnostics directly through Vancouver. "
        "We confirm your arrival window ahead of time, verify exact component failures on site, and explain repair versus replacement clearly. "
        "Our flat $99 diagnostic fee applies toward any approved Thermador repair."
    ),
    ("thermador", "hazel-dell"): (
        "Remodeled kitchens in Hazel Dell featuring Thermador cooktops, wall ovens, pro ranges, built-in refrigerators, or dishwashers sit close to our Vancouver dispatch base. "
        "We diagnose Star-burner spark faults, oven sensor drift, column defrost problems, and dishwasher drain codes cleanly without disrupting cabinetry. "
        "Every Hazel Dell Thermador appointment uses our flat $99 diagnostic fee, applied toward approved repairs."
    ),
    ("thermador", "salmon-creek"): (
        "Salmon Creek homeowners cooking and entertaining with Thermador suites — ranges, wall ovens, cooktops, Freedom refrigeration columns, and dishwashers — count on USFix for thorough diagnostics. "
        "We inspect electrical boards, gas ignition circuits, cooling fans, and pumps methodically so you get a straight quote before approving work. "
        "Our flat $99 diagnostic fee covers every Thermador visit in Salmon Creek and applies toward approved repairs."
    ),
    ("thermador", "orchards"): (
        "Orchards kitchens with Thermador ranges, wall ovens, cooktops, built-in refrigerators, freezers, or dishwashers are conveniently situated near our northeast Vancouver dispatch corridor. "
        "From ExtraLow burner switches and self-clean thermal fuses to Freedom column cooling issues, we pinpoint the exact failure on site. "
        "Our flat $99 diagnostic fee is applied directly toward your approved Thermador repair."
    ),

    # GE MONOGRAM × 8 primary cities
    ("ge-monogram", "camas"): (
        "Camas custom homes regularly feature GE Monogram built-in louvered refrigerators, freezer columns, brass-burner pro ranges, Statement wall ovens, cooktops, and stainless dishwashers. "
        "USFix Appliance Repair brings hands-on GE Monogram field experience directly to Camas kitchens — testing variable-speed inverters, freezer drawers, oven relays, burner spark modules, and dishwasher pumps on site. "
        "Every Camas GE Monogram call uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    ("ge-monogram", "washougal"): (
        "Washougal homeowners with GE Monogram built-in refrigerators, freezers, wall ovens, pro ranges, cooktops, or dishwashers can schedule thorough local diagnostics dispatched east from Vancouver. "
        "We protect hardwood floors and custom millwork while testing cooling airflow, defrost components, gas ignition, and wash circulation pumps accurately. "
        "Our flat $99 diagnostic fee covers all residential GE Monogram models and applies toward approved repairs."
    ),
    ("ge-monogram", "battle-ground"): (
        "Battle Ground custom residences outfitted with GE Monogram built-in refrigeration, pro ranges, double wall ovens, cooktops, and dishwashers rely on USFix for dependable north-county service. "
        "Whether a built-in French-door fridge loses cooling, a pro range burner won't light, or a wall oven shows an F-code, we diagnose the exact fault before quoting parts. "
        "Our flat $99 diagnostic fee is credited directly toward your approved repair."
    ),
    ("ge-monogram", "ridgefield"): (
        "Ridgefield custom kitchens along I-5 commonly pair GE Monogram built-in refrigerators and freezer columns with 36- or 48-inch pro ranges, wall ovens, and quiet dishwashers. "
        "USFix dispatches from Vancouver with rolling wall-oven lifts, diagnostic meters, and floor mats to resolve cooling, heating, ignition, and drainage faults cleanly. "
        "Every Ridgefield GE Monogram visit uses our flat $99 diagnostic fee, applied toward your approved repair."
    ),
    ("ge-monogram", "la-center"): (
        "La Center homeowners with GE Monogram refrigerators, freezers, ovens, ranges, cooktops, or dishwashers receive scheduled north Clark County service from our Vancouver base. "
        "We inspect inverter boards, evaporator fans, gas burner valves, oven elements, and dishwasher pumps accurately on site and provide an upfront quote before work begins. "
        "Our flat $99 diagnostic fee applies toward any approved GE Monogram repair."
    ),
    ("ge-monogram", "hazel-dell"): (
        "Hazel Dell kitchens equipped with GE Monogram built-in refrigerators, wall ovens, pro ranges, cooktops, or dishwashers sit just north of Vancouver for convenient appointment scheduling. "
        "From freezer-drawer defrost failures and noisy fans to unresponsive oven controls and dishwasher leaks, we isolate the failed part before ordering replacements. "
        "Every Hazel Dell GE Monogram call uses our flat $99 diagnostic fee, applied toward approved repairs."
    ),
    ("ge-monogram", "salmon-creek"): (
        "Salmon Creek homeowners relying on GE Monogram built-in refrigeration, double wall ovens, pro ranges, cooktops, and dishwashers trust USFix for careful, upfront luxury repairs. "
        "We protect cabinetry and floors during every visit and verify electrical, gas, and cooling measurements before recommending parts. "
        "Our flat $99 diagnostic fee covers every residential GE Monogram visit in Salmon Creek and applies toward approved repairs."
    ),
    ("ge-monogram", "orchards"): (
        "Orchards kitchens featuring GE Monogram refrigerators, freezers, wall ovens, ranges, cooktops, or dishwashers sit right along our northeast Vancouver service route. "
        "Our technicians diagnose cooling, heating, ignition, and pump complaints accurately on site and explain your warranty and pricing before any approved repair proceeds. "
        "Our flat $99 diagnostic fee is credited directly toward your approved GE Monogram repair."
    ),
}

# Curated indexable Brand + Appliance + City pages (preserving all 4 previously indexed
# luxury combos + high-demand east/north Clark County additions). All other brand-appliance-city
# combinations are generated cleanly into drafts/ (noindex) until uniquely authored.
INDEXED_LUXURY_COMBOS: dict[str, dict] = {
    "sub-zero-refrigerator-repair-camas-wa": {
        "brand_key": "sub-zero",
        "category_key": "refrigerator",
        "area_key": "camas",
        "h1": "Sub-Zero Refrigerator Repair in Camas, WA",
        "image": "IMG_1104_1b9baf95",
        "alt": "Built-in stainless steel Sub-Zero refrigerator in custom cabinetry",
        "lead": (
            "Sub-Zero refrigerator repair in Camas serves custom residences across Prune Hill, Lacamas Shores, and east Clark County with cabinet-safe built-in refrigeration diagnostics. "
            "When a Sub-Zero fresh-food compartment warms up, an ice maker jams, or water collects beneath drawers, our technician inspects dual compressors, evaporator fans, thermistors, and sealed-system pressures on site. "
            "Because replacing a built-in unit can require reworking surrounding panels, getting an accurate diagnosis first protects both your groceries and cabinetry. "
            "Every Camas Sub-Zero visit uses our flat $99 diagnostic fee, applied toward your approved repair."
        ),
    },
    "sub-zero-refrigerator-repair-ridgefield-wa": {
        "brand_key": "sub-zero",
        "category_key": "refrigerator",
        "area_key": "ridgefield",
        "h1": "Sub-Zero Refrigerator Repair in Ridgefield, WA",
        "image": "IMG_0932_4530d2a1",
        "alt": "Interior of a residential Sub-Zero refrigerator during cooling diagnostics",
        "lead": (
            "Sub-Zero refrigerator repair in Ridgefield supports built-in and integrated residential units across north Clark County's custom neighborhoods and acreage homes. "
            "Keep doors closed while waiting for your appointment if cabinet temperatures have started to rise so cold air lasts longer. "
            "Our technician tests airflow dampers, condenser coils, defrost heaters, control boards, and sealed-system components on site before quoting parts and labor. "
            "Every Ridgefield Sub-Zero call uses our flat $99 diagnostic fee, applied toward your approved repair."
        ),
    },
    "wolf-range-repair-battle-ground-wa": {
        "brand_key": "wolf",
        "category_key": "range",
        "area_key": "battle-ground",
        "h1": "Wolf Range Repair in Battle Ground, WA",
        "image": "IMG_1685_f0cbe792",
        "alt": "Wolf stainless steel pro gas range with red knobs in a home kitchen",
        "lead": (
            "Wolf range repair in Battle Ground brings experienced dual-fuel and all-gas pro-range diagnostics north from our Vancouver base to custom kitchens across north Clark County. "
            "Whether dual-stacked burners click nonstop, simmer flames drop out, or a convection oven misses bake temperatures, we test spark modules, igniters, gas valves, sensors, and elements accurately on site. "
            "If you smell gas, evacuate and contact your gas utility before scheduling service. "
            "Every Battle Ground Wolf range visit uses our flat $99 diagnostic fee, applied toward your approved repair."
        ),
    },
    "viking-range-repair-camas-wa": {
        "brand_key": "viking",
        "category_key": "range",
        "area_key": "camas",
        "h1": "Viking Range Repair in Camas, WA",
        "image": "IMG_8341_5cf73d2a",
        "alt": "Viking six-burner stainless steel residential range top",
        "lead": (
            "Viking range repair in Camas serves homeowners across Prune Hill, Lacamas Lake, and east Clark County with thorough on-site diagnostics for pro-style gas and dual-fuel Viking ranges. "
            "We diagnose nonstop spark clicking, weak bake igniters, inaccurate oven thermostats, infrared broiler failures, and control faults without unnecessary part swapping. "
            "Same-day or next-day appointments may be available depending on our east-county route schedule. "
            "Every Camas Viking range call uses our flat $99 diagnostic fee, applied toward your approved repair."
        ),
    },
    "viking-refrigerator-repair-camas-wa": {
        "brand_key": "viking",
        "category_key": "refrigerator",
        "area_key": "camas",
        "h1": "Viking Refrigerator Repair in Camas, WA",
        "image": "usfix-builtin-fridge-top",
        "alt": "Technician inspecting the upper compressor bay of a built-in stainless refrigerator",
        "lead": (
            "Viking refrigerator repair in Camas resolves cooling loss, heavy evaporator frost, ice-maker leaks, and noisy condenser fans on built-in Viking units across east Clark County. "
            "Our technicians work cleanly around custom cabinetry and hardwood floors, testing thermistors, defrost heaters, control boards, and sealed systems before presenting an upfront estimate. "
            "Every Camas Viking refrigerator visit uses our flat $99 diagnostic fee, applied toward your approved repair."
        ),
    },
    "thermador-range-repair-camas-wa": {
        "brand_key": "thermador",
        "category_key": "range",
        "area_key": "camas",
        "h1": "Thermador Range Repair in Camas, WA",
        "image": "usfix-bluestar-range",
        "alt": "Pro-style stainless steel six-burner gas range prepared for service",
        "lead": (
            "Thermador range repair in Camas covers Pro Harmony and Pro Grand gas and dual-fuel ranges across Lacamas Shores, Prune Hill, and downtown Camas kitchens. "
            "We diagnose Star-burner spark modules, ExtraLow simmer controllers, bake/broil elements, oven temperature sensors, and cooling fans on site with clear upfront pricing. "
            "Every Camas Thermador range visit uses our flat $99 diagnostic fee, applied toward your approved repair."
        ),
    },
    "ge-monogram-refrigerator-repair-camas-wa": {
        "brand_key": "ge-monogram",
        "category_key": "refrigerator",
        "area_key": "camas",
        "h1": "GE Monogram Refrigerator Repair in Camas, WA",
        "image": "usfix-monogram-fridge",
        "alt": "GE Monogram built-in stainless steel French-door refrigerator undergoing service",
        "lead": (
            "GE Monogram refrigerator repair in Camas provides experienced built-in and column refrigeration diagnostics for east Clark County homes. "
            "From inverter compressor faults and warm fresh-food shelves to freezer drawer frost and ice-maker leaks, we protect your hardwood flooring while pinpointing the exact failed component. "
            "Every Camas GE Monogram visit uses our flat $99 diagnostic fee, applied toward your approved repair."
        ),
    },
    "sub-zero-built-in-refrigerator-repair-camas-wa": {
        "brand_key": "sub-zero",
        "category_key": "built-in-refrigerator",
        "area_key": "camas",
        "h1": "Sub-Zero Built-In Refrigerator Repair in Camas, WA",
        "image": "usfix-subzero-builtin",
        "alt": "Built-in stainless Sub-Zero refrigerator integrated into dark custom kitchen cabinetry",
        "lead": (
            "Sub-Zero built-in refrigerator repair in Camas protects custom kitchen cabinetry while restoring precise dual-zone cooling to panel-ready and louvered stainless units. "
            "Our technician diagnoses top-mounted compressor bays, condenser airflow, vacuum door gaskets, thermistors, and sealed-system issues on site before quoting parts and labor. "
            "Every Camas built-in Sub-Zero call uses our flat $99 diagnostic fee, applied toward your approved repair."
        ),
    },
}


def luxury_brand_by_key(key: str) -> dict:
    return next(item for item in LUXURY_BRANDS if item["key"] == key)


def luxury_city_slug(brand_key: str, area_key: str) -> str:
    return f"{brand_key}-appliance-repair-{area_key}-wa"


def luxury_combo_slug(brand_key: str, category_key: str, area_key: str) -> str:
    return f"{brand_key}-{category_key}-repair-{area_key}-wa"
