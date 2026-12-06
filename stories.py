# stories.py — the 36 stories for Sunday 6 December 2026
#
# Source: ~/workspace/goals/make-fun/hidden_files/news-prep-20261206.md
# (43 date-verified stories). 36 are used here; the 7 dropped and why
# are recorded in BUILD_LOG.md. Nothing here is invented: every number,
# date and quote traces to a named outlet in the prep file.
#
# Numbering: image numbers 1-36. "prep" is the story's number in the
# prep file, so the choice can be audited against it.
#
# Date rule: a story counts if it happened or was first reported on
# 6 December 2026 (UTC). Stories first reported on 5 December are
# carryovers and carry their true date in "date_note"; the DATE CHECK
# box in the image names them all.

REGION_COLORS = {
    "Middle East": (139, 30, 30),
    "Americas": (31, 78, 121),
    "Europe": (46, 107, 58),
    "Asia": (158, 118, 10),
    "Africa": (122, 62, 157),
    "Tech": (14, 124, 123),
    "Economy": (85, 85, 85),
    "Health": (194, 94, 0),
    "Sport": (163, 59, 107),
}

# Headliners are stories 1-3, briefs 4-13, list items 14-36.
STORIES = [
    {
        "n": 1, "prep": 1, "kind": "headliner", "region": "Middle East",
        "kicker": "MIDDLE EAST \u00b7 US\u2013IRAN",
        "title": "F-16 down over Hormuz; pilot rescued by drone boat",
        "summary": "A US F-16 went down near the Strait of Hormuz; an unmanned US boat "
                   "pulled the pilot from the water. Iran shootdown is suspected; "
                   "friendly fire is also probed.",
        "why": "Days of US\u2013Iran exchanges over the strait preceded it.",
        "source": "AP / Wall Street Journal",
        "badge": "CONFIRMED",
        "badge_note": "Crash and rescue confirmed; cause disputed",
        "lon": 56.5, "lat": 26.5,
        "date_note": "Incident Fri 4 Dec; follow-up 6 Dec",
    },
    {
        "n": 2, "prep": 2, "kind": "headliner", "region": "Middle East",
        "kicker": "MIDDLE EAST \u00b7 SAUDI ARABIA",
        "title": "Saudis answer Houthi threat to Riyadh",
        "summary": "The Saudi-led coalition said it launched a decisive response after "
                   "intercepting a missile bound for Riyadh; the Houthis threatened "
                   "Riyadh sites in turn.",
        "why": "The exchange carries the Yemen war to the Saudi capital.",
        "source": "Associated Press",
        "badge": "OFFICIAL",
        "badge_note": "",
        "lon": 46.7, "lat": 24.7,
        "date_note": "",
    },
    {
        "n": 3, "prep": 3, "kind": "headliner", "region": "Asia",
        "kicker": "ASIA \u00b7 CHINA",
        "title": "Tunnel fire in eastern China kills 26",
        "summary": "A blaze in an expressway tunnel killed 26 people trapped after "
                   "a truck caught fire \u2014 reported as the world\u2019s deadliest "
                   "road tunnel fire.",
        "why": "The deadliest road tunnel fire on record, by the toll.",
        "source": "AFP / state media",
        "badge": "OFFICIAL",
        "badge_note": "",
        "lon": 119.5, "lat": 29.5,
        "date_note": "City not named: sources say eastern China only",
    },
    {
        "n": 4, "prep": 22, "kind": "brief", "region": "Asia",
        "kicker": "ASIA \u00b7 PAKISTAN",
        "title": "Gunmen hit Pakistan mine camp; 8 killed",
        "summary": "Separatist militants attacked Barrick\u2019s Reko Diq mine, killing "
                   "eight \u2014 three foreigners, five Pakistanis \u2014 and taking dozens "
                   "hostage. All seven gunmen were killed.",
        "why": "A mass-hostage attack on a major foreign mining project.",
        "source": "AP / SCMP",
        "badge": "OFFICIAL",
        "badge_note": "",
        "lon": 62.0, "lat": 29.0,
        "date_note": "Attack first reported 5 Dec",
    },
    {
        "n": 5, "prep": 10, "kind": "brief", "region": "Americas",
        "kicker": "AMERICAS \u00b7 UNITED STATES",
        "title": "Fort Hood attacker executed by firing squad",
        "summary": "Ex-Army Maj. Nidal Malik Hasan was executed by firing squad at "
                   "Fort Hood, Texas, where he shot 13 people dead in 2009 \u2014 the "
                   "first US military execution since 1961.",
        "why": "The first US military execution in 65 years.",
        "source": "BBC / AP",
        "badge": "CONFIRMED",
        "badge_note": "",
        "lon": -97.8, "lat": 31.1,
        "date_note": "Executed Sat 5 Dec; reported 6 Dec",
    },
    {
        "n": 6, "prep": 17, "kind": "brief", "region": "Europe",
        "kicker": "EUROPE \u00b7 UKRAINE",
        "title": "Overnight strikes hit Kyiv energy and rail",
        "summary": "Overnight Russian drones and missiles hit Kyiv energy sites and "
                   "railways, cutting heat and water for thousands, as Kyiv\u2019s "
                   "negotiators headed to US talks in Florida.",
        "why": "The strikes came as Kyiv\u2019s negotiators headed to talks with the US.",
        "source": "AFP",
        "badge": "OFFICIAL",
        "badge_note": "",
        "lon": 30.5, "lat": 50.45,
        "date_note": "",
    },
    {
        "n": 7, "prep": 16, "kind": "brief", "region": "Europe",
        "kicker": "EUROPE \u00b7 UNITED KINGDOM",
        "title": "600,000+ Russian troops killed, UK spy chief says",
        "summary": "Britain\u2019s foreign intelligence chief said more than 600,000 "
                   "Russian troops have been killed in Ukraine since Moscow\u2019s "
                   "full-scale invasion nearly five years ago.",
        "why": "A rare public casualty figure from a Western spy chief.",
        "source": "AP",
        "badge": "OFFICIAL",
        "badge_note": "UK intelligence claim",
        "lon": -0.1, "lat": 51.5,
        "date_note": "",
    },
    {
        "n": 8, "prep": 23, "kind": "brief", "region": "Asia",
        "kicker": "ASIA \u00b7 FLOODS",
        "title": "Floods and landslides kill 1,500+ across Asia",
        "summary": "Catastrophic floods and landslides struck parts of Asia, killing "
                   "more than 1,500 people, including in Aceh, Indonesia. Emergency "
                   "crews raced against time.",
        "why": "The toll spans several countries, with Aceh among the worst hit.",
        "source": "Associated Press",
        "badge": "REPORTED",
        "badge_note": "",
        "lon": 95.3, "lat": 5.5,
        "date_note": "",
    },
    {
        "n": 9, "prep": 37, "kind": "brief", "region": "Tech",
        "kicker": "TECH \u00b7 AI",
        "title": "AI labs find flaws in internet cryptography",
        "summary": "Testing unreleased models, OpenAI and Anthropic researchers "
                   "separately found weaknesses in internet cryptography \u2014 and "
                   "disclosed them to the US government.",
        "why": "The NSA is already urging faster adoption of post-quantum cryptography.",
        "source": "The Verge",
        "badge": "OFFICIAL",
        "badge_note": "Company statements",
        "lon": -122.4, "lat": 37.8,
        "date_note": "",
    },
    {
        "n": 10, "prep": 38, "kind": "brief", "region": "Tech",
        "kicker": "TECH \u00b7 CHIPS",
        "title": "Nvidia delays filing over control lapses",
        "summary": "Nvidia delayed its 10-Q filing over material weaknesses in "
                   "financial controls \u2014 and disclosed that CEO Jensen Huang and "
                   "ex-executive Jay Puri face an independent probe.",
        "why": "Trump later said Huang should return to work.",
        "source": "UDN / Reuters",
        "badge": "OFFICIAL",
        "badge_note": "SEC filing disclosure",
        "lon": -121.0, "lat": 37.35,
        "date_note": "",
    },
    {
        "n": 11, "prep": 40, "kind": "brief", "region": "Africa",
        "kicker": "AFRICA \u00b7 SOUTH AFRICA",
        "title": "Pretoria hostel shooting kills 11",
        "summary": "Gunmen stormed a Pretoria hostel on Saturday, killing 11 including "
                   "a three-year-old, police said \u2014 the latest in a string of mass "
                   "shootings in a country of 63 million.",
        "why": "The latest mass shooting in a country already counting a string of them.",
        "source": "AFP",
        "badge": "OFFICIAL",
        "badge_note": "",
        "lon": 28.2, "lat": -25.75,
        "date_note": "Attack Sat 5 Dec; reported 6 Dec",
    },
    {
        "n": 12, "prep": 15, "kind": "brief", "region": "Americas",
        "kicker": "AMERICAS \u00b7 UNITED STATES",
        "title": "TSMC breaks ground on fifth Arizona fab",
        "summary": "TSMC broke ground on its fifth Arizona fab with Trump attending, "
                   "joined by the chiefs of Apple, AMD, Broadcom and Qualcomm. "
                   "Investment stays at US$265 billion.",
        "why": "The ceremony put the US chip build-out on stage with Trump and four tech chiefs.",
        "source": "Liberty Times",
        "badge": "CONFIRMED",
        "badge_note": "",
        "lon": -112.1, "lat": 33.4,
        "date_note": "Ceremony 4 Dec US time; reported 6 Dec",
    },
    {
        "n": 13, "prep": 25, "kind": "brief", "region": "Asia",
        "kicker": "ASIA \u00b7 CHINA",
        "title": "China tested satellite missile interception",
        "summary": "Reuters reports that China, in late October, used a satellite in "
                   "orbit to launch a projectile to try to intercept a ground-fired "
                   "missile \u2014 a first of its kind.",
        "why": "The first publicly known test of its kind \u2014 one that could change "
             "the nature of warfare.",
        "source": "Reuters",
        "badge": "REPORTED",
        "badge_note": "Exclusive",
        "lon": 116.4, "lat": 39.9,
        "date_note": "Test late Oct; report 6 Dec",
    },
    # ---- list items 14-36: one-line titles, source, badge ----
    {"n": 14, "prep": 4, "kind": "list", "region": "Middle East",
     "title": "Gaza flooding raises health risks for families in tents",
     "source": "AP / UN News", "badge": "REPORTED",
     "lon": 34.45, "lat": 31.5, "date_note": ""},
    {"n": 15, "prep": 5, "kind": "list", "region": "Middle East",
     "title": "Qatar: Gaza truce \u201cincomplete\u201d without full Israeli withdrawal",
     "source": "AFP", "badge": "OFFICIAL",
     "lon": 51.5, "lat": 25.3, "date_note": ""},
    {"n": 16, "prep": 6, "kind": "list", "region": "Middle East",
     "title": "UN chief: Hormuz could reopen if US respects Iran\u2019s nuclear rights",
     "source": "Ming Pao / UN", "badge": "REPORTED",
     "lon": 51.5, "lat": 25.3, "date_note": ""},
    {"n": 17, "prep": 7, "kind": "list", "region": "Americas",
     "title": "Democrats seek leverage over Iran war in shutdown talks",
     "source": "AP", "badge": "REPORTED",
     "lon": -77.0, "lat": 38.9, "date_note": ""},
    {"n": 18, "prep": 8, "kind": "list", "region": "Middle East",
     "title": "Lebanon urges UN team to press Israel to respect truce",
     "source": "AFP", "badge": "OFFICIAL",
     "lon": 35.5, "lat": 33.9, "date_note": ""},
    {"n": 19, "prep": 11, "kind": "list", "region": "Americas",
     "title": "ICE agent critically injures man in Texas shooting",
     "source": "AP / PBS", "badge": "CONFIRMED",
     "lon": -98.5, "lat": 29.4, "date_note": ""},
    {"n": 20, "prep": 12, "kind": "list", "region": "Americas",
     "title": "Trump defends foreign policy at Reagan Library; warns of 300% tariffs",
     "source": "AP", "badge": "OFFICIAL",
     "lon": -118.8, "lat": 34.3, "date_note": ""},
    {"n": 21, "prep": 13, "kind": "list", "region": "Americas",
     "title": "Trump names UN ambassador Waltz as press secretary",
     "source": "AP", "badge": "OFFICIAL",
     "lon": -77.0, "lat": 38.9, "date_note": "5 Dec"},
    {"n": 22, "prep": 14, "kind": "list", "region": "Americas",
     "title": "Mangione lawyers ask for 25-year maximum; he says \u201cnot a hero\u201d",
     "source": "BBC / SCMP", "badge": "OFFICIAL",
     "lon": -74.0, "lat": 40.7, "date_note": ""},
    {"n": 23, "prep": 18, "kind": "list", "region": "Europe",
     "title": "Putin set to skip Trump-hosted G20 summit in Florida",
     "source": "AFP", "badge": "REPORTED",
     "lon": -80.2, "lat": 25.8, "date_note": "5 Dec"},
    {"n": 24, "prep": 19, "kind": "list", "region": "Europe",
     "title": "UK and EU sign civilian-missions deal",
     "source": "EU Perspectives", "badge": "OFFICIAL",
     "lon": 2.35, "lat": 48.85, "date_note": "signed Fri 4 Dec"},
    {"n": 25, "prep": 20, "kind": "list", "region": "Middle East",
     "title": "Bennett defectors merge with Eisenkot\u2019s Yashar",
     "source": "Haaretz", "badge": "REPORTED",
     "lon": 35.2, "lat": 31.8, "date_note": "5 Dec, upd. 6 Dec"},
    {"n": 26, "prep": 24, "kind": "list", "region": "Asia",
     "title": "Four civilians killed in fresh Afghan\u2013Pakistan border clash",
     "source": "AFP", "badge": "OFFICIAL",
     "lon": 66.0, "lat": 31.0, "date_note": ""},
    {"n": 27, "prep": 26, "kind": "list", "region": "Asia",
     "title": "\u2018China\u2019 hackers used AI to breach US agencies",
     "source": "Reuters", "badge": "REPORTED",
     "lon": -77.0, "lat": 38.9, "date_note": ""},
    {"n": 28, "prep": 27, "kind": "list", "region": "Asia",
     "title": "Japan eyes household support of up to $18.8B a year",
     "source": "Reuters", "badge": "REPORTED",
     "lon": 139.7, "lat": 35.7, "date_note": ""},
    {"n": 29, "prep": 28, "kind": "list", "region": "Asia",
     "title": "Kim returns to North Korea after China trip",
     "source": "AFP", "badge": "REPORTED",
     "lon": 125.75, "lat": 39.0, "date_note": "trip 1\u20132 Dec"},
    {"n": 30, "prep": 29, "kind": "list", "region": "Asia",
     "title": "Henna recognised by UNESCO as Intangible Cultural Heritage",
     "source": "Daily Jagran", "badge": "OFFICIAL",
     "lon": 77.2, "lat": 28.6, "date_note": ""},
    {"n": 31, "prep": 32, "kind": "list", "region": "Asia",
     "title": "Taiwan premier refuses countersignature for 11th time",
     "source": "Liberty Times", "badge": "OFFICIAL",
     "lon": 121.6, "lat": 25.0, "date_note": ""},
    {"n": 32, "prep": 33, "kind": "list", "region": "Economy",
     "title": "US federal debt approaches $41 trillion",
     "source": "US Treasury", "badge": "OFFICIAL",
     "lon": -77.0, "lat": 38.9, "date_note": "data 2 Dec"},
    {"n": 33, "prep": 34, "kind": "list", "region": "Economy",
     "title": "S&P 500 fell 3.0% in November; TSX down 1.7%",
     "source": "Middlefield", "badge": "OFFICIAL",
     "lon": -74.0, "lat": 40.7, "date_note": "Nov data"},
    {"n": 34, "prep": 36, "kind": "list", "region": "Economy",
     "title": "UN food agency seeks nearly $3B to help 80M grow their own food",
     "source": "UN News", "badge": "OFFICIAL",
     "lon": 12.5, "lat": 41.9, "date_note": "5 Dec"},
    {"n": 35, "prep": 39, "kind": "list", "region": "Health",
     "title": "Flu surging across the US, fuelled by shopping and holidays",
     "source": "AP", "badge": "REPORTED",
     "lon": -84.4, "lat": 33.75, "date_note": "5\u20136 Dec"},
    {"n": 36, "prep": 43, "kind": "list", "region": "Sport",
     "title": "Gukesh draws eighth game at World Chess Championship",
     "source": "Daily Jagran", "badge": "CONFIRMED",
     "lon": 77.2, "lat": 28.6, "date_note": ""},
]

# Region counts, computed from STORIES above (kept here for the legend).
REGION_ORDER = ["Middle East", "Americas", "Europe", "Asia", "Africa",
                "Tech", "Economy", "Health", "Sport"]

STAT_STRIP = [
    ("600,000+", "Russian troops killed in Ukraine, per UK intel chief"),
    ("26", "killed in China\u2019s tunnel fire \u2014 deadliest road tunnel fire"),
    ("$40.85T", "US federal debt, 2 Dec (US Treasury)"),
    ("1,500+", "killed in floods and landslides across Asia"),
    ("$18.8B", "a year: Japan\u2019s planned household support"),
    ("11", "dead in Pretoria hostel shooting, incl. a 3-year-old"),
]

# The day on the calendar: every point's date is grounded in the prep
# file. No clock times are invented \u2014 the axis is by date, not hour,
# because the wires carried dates, not times, for most of the day.
TIMELINE = [
    ("LATE OCT", "China satellite test (reported 6 Dec)"),
    ("FRI 4 DEC", "F-16 down over Hormuz (follow-up 6 Dec)"),
    ("FRI 4 DEC", "TSMC 5th Arizona fab breaks ground (4 Dec)"),
    ("SAT 5 DEC", "Fort Hood execution \u2014 first since 1961"),
    ("SAT 5 DEC", "Pretoria hostel shooting kills 11"),
    ("SUN 6 DEC", "Tunnel fire toll: 26, eastern China"),
    ("SUN 6 DEC", "Overnight strikes hit Kyiv energy, rail"),
    ("SUN 6 DEC", "Reko Diq mine attack: 8 killed"),
]

# DATE CHECK box: carryovers that ARE in the image, with true dates.
# Each line is one display line in the box (kept short on purpose).
DATE_CHECK_CARRYOVERS = [
    "Waltz \u2014 AP 5 Dec (#21) \u00b7 Putin skips G20 \u2014 AFP 5 Dec (#23)",
    "UK\u2013EU deal \u2014 Fri 4 Dec (#24) \u00b7 Eisenkot \u2014 5 Dec, upd. 6 Dec (#25)",
    "Kim back from China \u2014 1\u20132 Dec (#29) \u00b7 US debt \u2014 data 2 Dec (#32)",
    "S&P Nov fall \u2014 Nov data (#33) \u00b7 FAO appeal \u2014 UN News 5 Dec (#34)",
    "US flu surge \u2014 5\u20136 Dec (#35) \u00b7 F-16 crash \u2014 Fri 4 Dec (#1)",
    "Fort Hood execution \u2014 Sat 5 Dec (#5) \u00b7 Pretoria \u2014 Sat 5 Dec (#11)",
    "TSMC 4 Dec \u00b7 satellite test late Oct \u2014 both reported 6 Dec",
]

# DATE CHECK box: big stories deliberately LEFT OUT, with why.
DATE_CHECK_EXCLUDED = [
    "Tariff blitz / Cairo tanker fire \u2014 25 Nov",
    "Spain election, S\u00e1nchez resignation \u2014 30 Nov\u20131 Dec",
    "El Ni\u00f1o \u201cstrongest ever\u201d, Nepal toll 5,000 \u2014 3 Dec",
    "Michael Caine\u2019s death \u2014 ~30 Nov\u20131 Dec",
    "John Wayne renaming \u2014 order 4 Dec, reported 5 Dec",
    "Vietnam rail rescue \u2014 headline only, details thin",
    "\u201c5 dead at Russian nuclear centre\u201d \u2014 not date-verified",
    "Bolton jailed / Cuba leaflets \u2014 5 Dec, not re-verified",
    "Huang testimony, post-quantum statement \u2014 2\u20134 Dec",
]

SOURCES_LINE = ("Sources: AP, AFP, Reuters, BBC, UN News, Wall Street Journal, "
                "Haaretz, Liberty Times, SCMP, The Verge, UDN, Daily Jagran, "
                "EU Perspectives, Middlefield, US Treasury, Ming Pao.")

DATE_RULE = ("Every story happened or was first reported on Sunday 6 December "
             "2026 (UTC) unless its date is stated in the story or in DATE CHECK. "
             "Scenes are drawn illustrations, not photographs.")
