"""All Lumen Studio copy in one place. The WORK list is the Webflow CMS "Work" collection
(exported to cms/work-collection.csv for Webflow's CSV import)."""

STUDIO = {
    "name": "Lumen Studio",
    "email": "hello@lumenstudio.co",
    "city": "Portland, Oregon",
    "address": "1120 SE Water Ave, Studio&nbsp;4 · Portland, OR 97214",
    "phone": "(503) 555-0187",
}

WORK = [
    {
        "slug": "kestrel-ferries", "name": "Kestrel Ferries", "category": "Brand",
        "services": "Identity, Wayfinding, Signage", "year": "2025", "client": "Kestrel Ferries (San Juan Islands, WA)",
        "summary": "A ferry line that people could finally find their way around.",
        "challenge": "Kestrel runs four routes out of two terminals that grew one shed at a time. Nine different sign styles, a logo drawn in 1974, and a timetable printed in 8-point type. Riders missed boats because they queued in the wrong lane, and the staff spent summer weekends pointing.",
        "approach": "We started on the dock, not in the studio: three days of watching where people stopped and what they asked. The new system leans on one rule: one sign per decision point, arrows first and words second. The kestrel mark is drawn as an arrow, so the brand literally points the way. Route colors carry from the sign to the ticket to the timetable.",
        "outcome": "Phase one went up at Harbor Terminal in March 2025. Staff report far fewer wrong-lane questions, and the new boarding pass cut the ticket-desk queue on peak days. The same kit now rolls out to Orcas this winter.",
        "r1": "−38%", "r1l": "Wrong-lane boardings in the first summer", "r2": "9→1", "r2l": "Sign styles, before and after", "r3": "4 wk", "r3l": "From first site visit to approved system",
        "quote": "We stopped being the company with the confusing dock. People actually mention the signs.", "quote_by": "Operations director, island ferry operator",
        "team": "Mara Lindqvist, Theo Akande",
    },
    {
        "slug": "tallow", "name": "Tallow", "category": "Brand",
        "services": "Brand identity, Packaging", "year": "2025", "client": "Tallow Skin Co. (Bend, OR)",
        "summary": "Packaging for a small-batch skincare line that refuses to look clinical.",
        "challenge": "Tallow makes balms the old way, in small batches, and was about to move from farmers' markets into 40 boutique shops. Their hand-stamped kraft labels had charm at a market stall and disappeared on a shelf next to glossy competitors.",
        "approach": "We kept the warmth, and the numbers the founders already stamped by hand, and lost the clutter. One soft serif wordmark, a numbered product system (01, 02, 03, and the oil) so shop staff can recommend in a sentence, and a palette taken from the ingredients themselves: tallow, ochre clay, bark. Labels print on one stock with two inks, which kept unit cost under the old kraft version.",
        "outcome": "The line launched in 42 stores in its first quarter. Wholesale reorders came in faster than the founders had planned for, and the 02 Barrier Balm sold out its first two runs.",
        "r1": "42", "r1l": "Retail doors in the first quarter", "r2": "2×", "r2l": "Sold-out runs of the 02 Barrier Balm", "r3": "−11%", "r3l": "Cost per label vs. the old kraft version",
        "quote": "Buyers pick it up before we've said a word. That never happened with the old jars.", "quote_by": "Founder, small-batch skincare maker",
        "team": "Mara Lindqvist, Theo Akande",
    },
    {
        "slug": "ledgerline", "name": "Ledgerline", "category": "Product",
        "services": "Product design, Design system", "year": "2024", "client": "Ledgerline (Series A invoicing software)",
        "summary": "Invoicing for small agencies, redesigned around one question: when do I get paid?",
        "challenge": "Ledgerline had grown features faster than structure. Twelve screens to send one invoice, three different table styles, and a support inbox full of the same question. Their design team was one person, and engineering needed components they could ship without a designer in every ticket.",
        "approach": "We rebuilt the core flow first (create, send, get paid) and cut it from twelve screens to four. Then we wrote the design system the product actually needed: 38 components in Figma, mapped 1:1 to their React library, with usage notes written for engineers. Every screen now answers the same question first: what is owed, and when it will land.",
        "outcome": "The new flow shipped to all customers in eight weeks. Average days-to-paid dropped from 23 to just over 9, mostly because clients can now pay by bank transfer from the invoice itself.",
        "r1": "9.4", "r1l": "Average days to paid, down from 23.1", "r2": "4", "r2l": "Screens to send an invoice, was 12", "r3": "38", "r3l": "Components in the shared system",
        "quote": "Our engineers stopped asking what a button should look like. That alone paid for the project.", "quote_by": "VP of Product, invoicing software company",
        "team": "Theo Akande, Jun Park",
    },
    {
        "slug": "static-fm", "name": "Static 98.4", "category": "Brand",
        "services": "Identity, Motion, Merch", "year": "2024", "client": "Static 98.4 FM (community radio)",
        "summary": "A loud, cheap-to-print identity for a volunteer radio station turning 37.",
        "challenge": "Static is run by 120 volunteers and a budget that fits in a shoebox. They needed an identity any volunteer could use on a photocopier, a tote bag, or an Instagram story, without a designer on call.",
        "approach": "One heavy typeface, one yellow, one waveform. The waveform is generated from the station's actual frequency, so every show gets its own version. We delivered templates in Canva and Figma, plus a one-page rulebook short enough to pin above the studio desk.",
        "outcome": "The membership drive using the new merch beat its target, and volunteers have produced hundreds of posts with the templates since launch, none of them off-brand enough to make us wince.",
        "r1": "+31%", "r1l": "Members after the autumn drive", "r2": "1", "r2l": "Page in the brand rulebook", "r3": "400+", "r3l": "Volunteer-made posts with the templates",
        "quote": "Our seventy-year-old morning host made a poster with it. It looked great.", "quote_by": "Station manager, volunteer community radio",
        "team": "Mara Lindqvist, Jun Park",
    },
    {
        "slug": "pellham-ross", "name": "Pellham & Ross", "category": "Web",
        "services": "Website, Webflow development, CMS", "year": "2024", "client": "Pellham & Ross Architects (Pittsburgh, PA)",
        "summary": "A Webflow site for an architecture practice that lets the buildings do the talking.",
        "challenge": "Twenty-five years of work lived in PDF portfolios and an old site nobody in the office could update. New project photos waited months for a developer, and the practice was losing shortlists to firms with better websites and worse buildings.",
        "approach": "We designed a quiet, photo-first site with an editorial serif and nothing competing with the photography. Projects, journal posts and team bios all live in the Webflow CMS, with fields named the way architects talk. We trained two staff members in a single afternoon session.",
        "outcome": "The office now publishes new projects themselves, usually the week photography comes back. Inquiries through the site grew steadily after launch, and the practice credits the site in two recent public-sector shortlists.",
        "r1": "+64%", "r1l": "Project inquiries in the first six months", "r2": "1 day", "r2l": "From photo shoot to published project", "r3": "100", "r3l": "Lighthouse performance score on mobile",
        "quote": "For the first time our website looks like our buildings: calm, and built to last.", "quote_by": "Principal, architecture practice",
        "team": "Theo Akande, Jun Park",
    },
    {
        "slug": "outset", "name": "Outset", "category": "Web",
        "services": "Launch campaign, Website, Art direction", "year": "2023", "client": "Outset Bikes (direct-to-consumer e-bikes)",
        "summary": "Launch campaign and pre-order site for an e-bike with one big number.",
        "challenge": "Outset had a great bike, a launch date, and a market full of e-bikes that all claimed to be the best. They needed a launch that a commuter would understand in two seconds from across the street.",
        "approach": "We picked the one claim nobody else could make, 62 miles on a charge, and built everything around it: one number, set wide and black, on sage and concrete, big enough to read from across the street. A pre-order site in Webflow with a range calculator that uses your real commute, and out-of-home posters in three cities.",
        "outcome": "The first production run pre-sold before the bikes landed. The range calculator became the most-shared page on the site and is still the top landing page from search.",
        "r1": "1,800", "r1l": "Pre-orders before the first bike shipped", "r2": "3", "r2l": "Cities with out-of-home campaign", "r3": "41%", "r3l": "Of visitors who used the range calculator",
        "quote": "Lumen found our sentence. Everything after that was easy.", "quote_by": "Co-founder, e-bike maker",
        "team": "Mara Lindqvist, Theo Akande, Jun Park",
    },
]

SERVICES = [
    {"n": "01", "name": "Brand identity", "line": "Names, marks, type, color and the rules that hold them together.",
     "body": "We start with what the business actually does and who it is for, then build an identity that survives contact with real life: signage, packaging, a volunteer with Canva.",
     "items": ["Strategy workshop", "Logo &amp; wordmark", "Typography", "Color system", "Packaging", "Brand guidelines"]},
    {"n": "02", "name": "Product design", "line": "Interfaces people understand on the first try, and systems your engineers can ship.",
     "body": "We design the flows that make or lose money first, test them with real users, then document a component system mapped to your codebase.",
     "items": ["UX audit", "User flows", "UI design", "Prototyping", "Design systems", "Usability testing"]},
    {"n": "03", "name": "Webflow websites", "line": "Fast, editable sites that your team owns from launch day.",
     "body": "Designed and built in-house, on Webflow, with a CMS structured the way your team talks. We hand over with a training session and a short video manual.",
     "items": ["Site strategy", "Copy direction", "Webflow build", "CMS setup", "Interactions", "SEO basics", "Training"]},
]

PROCESS = [
    ("Week 1", "Listen", "Interviews, a site visit if there is a site, and a hard look at what you have now. We leave with one sentence we all agree on."),
    ("Weeks 2–3", "Explore", "Two or three distinct directions, shown in real use: on a sign, a shelf, a phone. Not on a moodboard."),
    ("Weeks 4–5", "Build", "One direction, refined and applied to everything on the list. You see progress twice a week in a shared board."),
    ("Week 6", "Hand over", "Files, guidelines, a Webflow or Figma handover, and a session with your team so the work keeps its shape after we leave."),
]

PRICING = [
    ("Brand sprint", "$12k", "6 weeks", ["Positioning one-pager", "Logo, type and color", "10 key applications", "Guidelines PDF"], False),
    ("Webflow site", "$18k", "6–8 weeks", ["Up to 10 page templates", "CMS collections", "Interactions and motion", "Team training session"], True),
    ("Product design", "$9k / mo", "Monthly, 3-month minimum", ["A designer and a developer", "Weekly ship reviews", "Design system upkeep", "Pause anytime after month 3"], False),
]

FAQ = [
    ("How big are your projects?", "Most run six to ten weeks and land between $12k and $45k. We take on two or three projects at a time, so we are usually booking about a month out."),
    ("Do you only build on Webflow?", "For marketing sites, almost always: it lets your team edit without calling us. For product work we design in Figma and hand off to your engineers, or partner with a development team we trust."),
    ("Who will I actually work with?", "Us. All three of us. There are no account managers and no juniors you have never met. The person in your kickoff call is the person designing your work."),
    ("Can you work with our existing brand?", "Yes. About half our web projects use a client's existing identity. We will tell you honestly if something in it is going to fight the website."),
    ("What do you need from us to start?", "A thirty-minute call, a rough budget, and the name of one person who can make decisions. We send a fixed proposal within three working days."),
]

TEAM = [
    ("Mara Lindqvist", "Creative Director", "Ran brand at a Stockholm agency for eight years before moving to Portland. Draws every logo by hand first.", "team-mara"),
    ("Theo Akande", "Design Lead, Product", "Former product designer at two fintech startups. Thinks every interface should pass the tired-on-a-Friday test.", "team-theo"),
    ("Jun Park", "Webflow Developer", "Builds everything we design. Has built on Webflow since 2019, and the reason our sites score 100 on mobile.", "team-jun"),
]

VALUES = [
    ("Small on purpose", "Three people means you get senior attention on every decision. We grow the quality of the work, not the headcount."),
    ("Real use over moodboards", "We test ideas where they will live: on a dock, a shelf, a phone in bad light. If it only works in a presentation, it does not work."),
    ("Handover is part of the job", "A brand or a site you cannot run without us is a bad deliverable. Every project ends with your team trained and confident."),
    ("Fixed prices, written down", "Our proposals list what is included and what is not. If scope changes, we talk about it before it shows up on an invoice."),
]

CLIENTS = ["Kestrel Ferries", "Tallow", "Ledgerline", "Static 98.4", "Pellham &amp; Ross", "Outset", "Fernwood Press", "Low Tide Outfitters", "Cinder &amp; Rye", "Kettle Point Dairy"]
# Studio page client table: (name, what we made, year)
CLIENT_ROWS = [
    ("Kestrel Ferries", "Identity, wayfinding", "2025"), ("Tallow", "Identity, packaging", "2025"),
    ("Ledgerline", "Product design, design system", "2024"), ("Static 98.4", "Identity, merch", "2024"),
    ("Pellham &amp; Ross", "Webflow site", "2024"), ("Outset", "Launch campaign, Webflow site", "2023"),
    ("Fernwood Press", "Identity", "2023"), ("Low Tide Outfitters", "Webflow site", "2022"),
    ("Cinder &amp; Rye", "Packaging", "2022"), ("Kettle Point Dairy", "Product design", "2021"),
]

# Case-study extras: photo captions (Fig.), brand palette, typeface note. Images: site/images/<slug>-<n>-<w>.webp
EXTRA = {
    "kestrel-ferries": {
        "mark": "The mark is a kestrel drawn as an arrow. Four pictograms cover every decision on the dock.",
        "figs": ["Pier 3, Friday Harbor, after a year of salt air. Enamel on steel: the kestrel arrow, the wordmark and the walk-on tile.", "Ticket hall entrance, Anacortes. The four route pictograms (ferries, car ferry, vehicles, walk-on) lead the Island Line band.", "Totem at the walk-on ramp: the mark first, then one arrow tile per decision."],
        "pos": "35% 45%",
        "palette": [("Sound Navy", "#14284B"), ("Mustard", "#E2A72E"), ("Fog", "#E9ECEA"), ("Piling", "#3B3631")],
        "type": "Wordmark and signs in one open grotesk, tuned to read from 130 feet. The kestrel mark is drawn as an arrow.",
        "tone": "#14284B",
    },
    "tallow": {
        "mark": "One label for every product: the wordmark and a large number, with the product name below. One stock, two inks.",
        "pos": "50% 78%",
        "figs": ["The numbered system on a boutique shelf: 01 Cleansing Balm, 02 Barrier Balm, 03 Body Balm, and the oil.", "Before: the hand-stamped kraft jar from the market-stall years.", "Launch window, Bend, Oregon."],
        "palette": [("Tallow", "#F1E6D2"), ("Ochre Clay", "#C98A3B"), ("Bark", "#4A2F22"), ("Amber Glass", "#7A3E12")],
        "type": "A soft, low-contrast serif wordmark with numerals drawn to match. One stock, two inks.",
        "tone": "#7A3E12",
    },
    "ledgerline": {
        "mark": "The home screen in the new system: what is owed, when it lands, and which invoice is late.",
        "pos": "50% 50%", "contain": True,
        "figs": ["The new home screen answers one question first: what is owed, and when.", "Paid, from the invoice itself, by bank transfer.", "Part of the 38-component system, printed for the engineering wall."],
        "palette": [("Ledger Ink", "#151A1E"), ("Paper", "#F6F7F5"), ("Paid", "#2F9E5B"), ("Overdue", "#D5523A")],
        "type": "Interface type is one neutral sans with tabular figures, so columns of money line up.",
        "tone": "#2F9E5B",
    },
    "static-fm": {
        "mark": "Anton, one yellow, and a waveform generated from 98.4 MHz. Every show gets its own wave.",
        "figs": ["Membership-drive posters, wheat-pasted. Photocopier-proof by design.", "The Saturday afternoon show. The poster behind is the template in use."],
        "pos": "60% 50%",
        "palette": [("Static Yellow", "#FFD400"), ("Black", "#0B0B0B"), ("Newsprint", "#EDEBE4")],
        "type": "One heavy condensed grotesk. The waveform is generated from 98.4 MHz.",
        "tone": "#FFD400",
    },
    "pellham-ross": {
        "mark": "An editorial serif for names, a quiet grotesk for everything else. The project index, as built in the CMS.",
        "figs": ["The project index: one building, one full-bleed photograph, almost no interface.", "On a phone the images still lead; the text waits underneath."],
        "palette": [("Brick", "#8E4A33"), ("Plaster", "#EFEBE5"), ("Graphite", "#26272A")],
        "type": "A quiet serif for project names, a grotesk for everything else. The buildings do the talking.",
        "tone": "#8E4A33",
    },
    "outset": {
        "mark": "One number, set wide. The range bar runs on every poster and on the pre-order page.",
        "figs": ["Launch poster. One number, one wordmark.", "The frame, battery and wordmark in Sage."],
        "palette": [("Sage", "#8FA08A"), ("Concrete", "#DCD8D0"), ("Night", "#16181A")],
        "type": "A wide grotesk set very large. The range number is the headline everywhere.",
        "tone": "#8FA08A",
    },
}

CURRENTLY = [
    ("Wayfinding for a public library branch", "Portland, OR", "Identity, Signage"),
    ("A seed-stage climate fintech dashboard", "Remote", "Product design"),
    ("Packaging for a Hood River cidery", "Hood River, OR", "Packaging"),
]
