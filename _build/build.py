#!/usr/bin/env python3
"""Build the transition site pages from one shared header/footer.

Run from the repo root:  python3 _build/build.py
Writes static HTML into the repo root. All links are relative, so the site
works at any address (GitHub Pages staging, or the root of helenafoulkes.com).
GitHub Pages (Jekyll) does not publish folders starting with "_", so this
script stays private to the repo.

Languages: English is the default and lives at the site root. Spanish copies of the
main pages are written under es/ (e.g. es/team/). English text is in EN below;
Spanish text is in _build/es.py. News, press releases, the privacy policy and the
plan PDFs are English only.
"""
import re
import shutil
import sys
from datetime import date as _date
from html import escape as _esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # repo root
sys.path.insert(0, str(Path(__file__).resolve().parent))
from es import ES  # noqa: E402  Spanish text

# Meet the Team: "Leadership Transition Committee" section. Set to False to hide it.
SHOW_COMMITTEE = True

# Pages that also have a Spanish version at es/<path>. Every other page is English only.
ES_PAGES = ["", "team/", "inauguration/", "plans/", "get-involved/", "get-involved/serve/",
            "get-involved/share-an-idea/", "invitehelena/", "news/"]

# ---------- English text ----------
EN = {
    "skip": "Skip to content",
    "logo_aria": "Helena Foulkes Transition home",
    "logo_alt": "Helena Buonanno Foulkes, Governor-elect",
    "title_suffix": "Governor-elect Helena Foulkes",
    "nav_home": "Home",
    "nav_team": "Meet the Team",
    "nav_plans": "Plans",
    "nav_news": "News",
    "nav_inaug": "Inauguration",
    "get_involved_btn": "Get involved",
    "get_involved_menu": "Get Involved",
    "menu": "Menu",
    "lang_group": "Language",
    "contact": "Contact",
    "follow": "Follow",
    "invite_link": "Invite the Governor-elect",
    "built_by": "Built by RI volunteers",
    "privacy": "Privacy Policy",

    "serve_title": "Serve on a board",
    "serve_card": "Interested in serving on a state board or commission? Submit your interest.",
    "idea_title": "Share your idea",
    "idea_card": "What could the state fix quickly? Tell us the problem and your idea to help Rhode Island work better for everyone.",

    "home_desc": "Welcome from the Helena Foulkes transition team.",
    "home_h1": "Let's get to work.",
    "home_lead": "Helena's transition team is getting the state ready to work for all Rhode Islanders. Raise your hand to serve on a board or commission, or share an idea.",
    "home_hero_alt": "Governor-elect Helena Foulkes",
    "home_ways": "Two ways to get involved",

    "team_title": "Team",
    "team_desc": "Governor-elect Helena Foulkes and the transition leadership team.",
    "team_eyebrow": "Meet the Team",
    "team_h1": "The people leading the transition",
    "team_lead": "The Governor-elect and the leadership team preparing the administration for January.",
    "team_photo1_alt": "Helena Foulkes with her husband",
    "team_photo2_alt": "Helena Foulkes talking with a family at a park",
    "team_bio_eyebrow": "Governor-elect Helena Foulkes",
    "team_bio_h2": "Meet Helena",
    "team_bio": [
        "Governor-elect Helena Buonanno Foulkes is a lifelong Rhode Islander, wife of 36 years, mother of four, grandmother, and cancer survivor who rose through the ranks of CVS over 25 years to become president of its retail division.",
        "As President of CVS pharmacy, Helena worked to ensure that consumers got the lowest possible prescription drug prices and removed tobacco products from the shelves—even though tobacco brought in $2 billion in revenue—because she believes that protecting people’s health is more important than profits.",
        "Helena has been working hard to improve our state, partnering with the mayor of Central Falls to improve their public schools, combatting homelessness and domestic violence as a board member and volunteer at non-profits, and meeting regularly with Rhode Islanders about their concerns.",
        "As Governor, Helena will remain committed to making life better for every Rhode Islander.",
    ],
    "team_leaders_h2": "Transition leadership team",
    "email_label": "Email",
    "leaders": [
        ("Caitlin Molina", "Transition Executive Director"),
        ("RJ Kermes", "Transition Deputy Director, Operations"),
        ("Jon Romano", "Senior Advisor"),
        ("Jon Carvalho", "Transition Communications Director"),
        ("Elisabeth Wales", "Public Engagement Liaison"),
        ("Anthony Aquino", "Public Engagement Liaison"),
    ],
    "team_committee_h2": "Leadership Transition Committee",
    "committee_chairs_h3": "Transition Chairs",
    "chair_title": "Transition Chair",
    "committee_members_h3": "Committee Members",

    "gi_title": "Get Involved",
    "gi_desc": "Tell us you want to serve on a board or commission, or share an idea.",
    "gi_eyebrow": "Get Involved",
    "gi_h1": "Help build an administration that works",
    "gi_lead": "Tell us you want to serve on a board or commission, or share an idea.",
    "gi_about_eyebrow": "About the transition",
    "gi_about_h2": "What guides our work",
    "gi_values": [
        ("Results first", "Residents see real change that measurably improves Rhode Island, lowering costs and expanding opportunity for everyone."),
        ("Open door", "The best ideas come from the residents of Rhode Island and the people who use state services every day. We want to hear from you."),
        ("Ready on day one", "Agency reviews, first-year priorities and key appointments in place by January."),
    ],
    "gi_meet_btn": "Meet the leadership team",
    "gi_action_eyebrow": "Take action",
    "gi_action_h2": "Choose how you'd like to help",

    "form_crumb": "Get Involved",
    "form_next_h2": "What happens next",
    "form_next": "Our team reviews every submission. We'll be in touch to learn more.",
    "form_loading": "Loading the form. If it doesn't appear, make sure JavaScript is on.",
    "idea_page_title": "Share Your Idea",
    "idea_desc": "Share an idea for the first 100 days.",
    "idea_lead": "What could the state fix quickly? Tell us the problem and your idea to help Rhode Island work better for everyone.",
    "idea_label": "Share your idea",
    "serve_page_title": "Serve on a Board",
    "serve_desc": "Express interest in serving on a Rhode Island board or commission.",
    "serve_lead": "Boards and commissions help guide the work of state government, from advising agencies to overseeing programs. If you'd like to serve on one, tell us about yourself below.",
    "serve_label": "Board or commission interest",
    "serve_note": "<strong>Looking for a job with the new administration?</strong> We're no longer collecting resumes for jobs here. State jobs will be posted on the State of Rhode Island job board. We encourage you to watch for postings in your area of interest and apply directly when a position opens.",
    "serve_resume_note": "<strong>Already sent us your resume?</strong> Thank you. We will share it with the leadership of the agencies you're interested in, for consideration as positions open.",
    "serve_jobs_btn": "See state jobs",
    "invite_page_title": "Invite the Governor-elect",
    "invite_desc": "Request the Governor-elect for your event.",
    "invite_lead": "Request the Governor-elect or a member of the transition team for your event.",
    "invite_label": "Event request",

    "plans_title": "Plans",
    "plans_desc": "Helena Foulkes's plans for Rhode Island.",
    "plans_eyebrow": "Plans",
    "plans_h1": "Helena’s plans for Rhode Island",
    "plans_lead": "Helena ran a policy-focused campaign on getting things done for Rhode Islanders and improving their lives. These are the plans she will work to implement as Governor.",
    "plans_note": "",
    "plans_btn": "Read the plan",

    "inaug_title": "Inauguration",
    "inaug_desc": "Celebrate the inauguration of Governor-elect Helena Foulkes and support the Inaugural Committee.",
    "inaug_eyebrow": "Inauguration",
    "inaug_h1": "Celebrate a new chapter for Rhode Island",
    "inaug_lead": "Join us in January as Helena Foulkes is sworn in as Governor of Rhode Island.",
    "inaug_donate_eyebrow": "Support the inauguration",
    "inaug_donate_h2": "Help make the inauguration happen",
    "inaug_donate_text": "Contributions to the Inaugural Committee help pay for inaugural events the state doesn't cover.",
    "inaug_donate_btn": "Donate",
    "inaug_donate_large": "Giving on behalf of a company or organization? Email",
    "inaug_leaders_h2": "Inaugural Leadership Team",
    "inaug_committee_h2": "Inaugural Committee",
    "inaug_chairs_h3": "Inaugural Chairs",
    "inaug_director_title": "Executive Director",
    "inaug_finance_title": "Finance Director",
    "inaug_chair_title": "Inaugural Chair",
    "inaug_thanks_h2": "Thank you",
    "inaug_thanks_lead": "These people and organizations are making the inauguration possible.",
    "inaug_people_h3": "People",
    "inaug_orgs_h3": "Organizations",
    "inaug_attend_eyebrow": "Join us",
    "inaug_attend_h2": "Attend the inauguration",
    "inaug_attend_text": "Be there as Helena Foulkes is sworn in as Rhode Island's next Governor.",
    "inaug_attend_btn": "Attend",
    "inaug_attend_fine": "Reserve your spot.",
    "inaug_when": "When:",
    "inaug_where": "Where:",
    "inaug_time": "Time",
    "inaug_place": "Location",
    "inaug_date": "January 5, 2027",
    "inaug_host_h2": "Host Committee",
    "inaug_host_note": "(and growing!)",
    "inaug_details_h2": "Inaugural Details",
    # Inauguration week events, from the Dec 18, 2026 press release: (weekday, date, title, details, place, note). Empty note = none.
    "inaug_events": [
        ("Tuesday", "January 5", "Inauguration Day", "Inaugural Ceremony, 12:00 p.m.", "South Steps, Rhode Island State House, 82 Smith Street, Providence", ""),
        ("Thursday", "January 7", "Torches of Hope Celebration", "A Celebratory Procession from the State House to Waterplace Basin, 4:30 p.m.", "Waterplace Park Basin, Providence", "Reception to follow at Track 15, 1 Union Station, Providence."),
        ("Friday", "January 8", "Inaugural Celebration", "7:00 p.m.", "Cranston Street Armory, 310 Cranston Street, Providence", ""),
        ("Saturday", "January 9", "Children’s Inaugural Ball", "9:30 a.m. to 4:30 p.m.", "Providence Children’s Museum, 100 South Street, Providence", ""),
        ("Sunday", "January 10", "Hope Takes Flight: Arts Explorer Day", "Day of celebrations and activation for children and families", "The United Theatre, 5 Canal Street, Westerly", ""),
    ],
    "ph_photo": "Photo",
    "ph_name": "Name",
    "ph_org": "Organization",

    "news_title": "News",
    "news_desc": "News from the Helena Foulkes transition.",
    "news_eyebrow": "News",
    "news_h1": "Transition News",
    "news_lead": "Press releases and announcements from the transition.",
    "news_empty": "No press releases yet.",
}
TEXT = {"en": EN, "es": ES}
_missing = sorted(k for k in EN if k not in ES and k != "get_involved_menu")
if _missing:
    raise SystemExit(f"_build/es.py is missing these entries: {', '.join(_missing)}")

PH = '<span class="ph">{}</span>'


def ph(text):
    return PH.format(text)


def lang_switch(lang, en_href, es_href, extra=""):
    """EN | ES toggle. The current language is highlighted; the other is a link."""
    if lang == "es":
        en = f'<a href="{en_href}" lang="en" hreflang="en">EN</a>'
        es = '<span aria-current="true" lang="es">ES</span>'
    else:
        en = '<span aria-current="true" lang="en">EN</span>'
        es = f'<a href="{es_href}" lang="es" hreflang="es">ES</a>'
    label = TEXT[lang]["lang_group"]
    return f'<div class="lang{extra}" role="group" aria-label="{label}">{en}{es}</div>'


def page(path, title, body, desc="", forms=False, lang="en"):
    """Write one page. path is the English path (e.g. "team/"); Spanish pages go to es/<path>."""
    t = TEXT[lang]
    out_path = ("es/" + path) if lang == "es" else path
    depth = out_path.count("/")
    pre = "../" * depth                       # back to the site root
    home = pre + ("es/" if lang == "es" else "")  # root of this language
    has_es = path in ES_PAGES
    en_href = pre + path
    # English-only pages: ES goes to the Spanish news page from a press release, otherwise the Spanish home page.
    es_href = pre + "es/" + (path if has_es else ("news/" if path.startswith("news/") else ""))

    def link(p):
        """Link to page p in this language, or to the English page when there's no Spanish one."""
        return (home if p in ES_PAGES else pre) + p

    nav_items = [("", t["nav_home"]), ("team/", t["nav_team"]), ("plans/", t["nav_plans"]), ("inauguration/", t["nav_inaug"]), ("news/", t["nav_news"])]
    nav = []
    for href, label in nav_items:
        cur = ' aria-current="page"' if href == path or (href and path.startswith(href)) else ""
        nav.append(f'<a href="{link(href)}"{cur}>{label}</a>')
    nav_html = "\n      ".join(nav)
    gi_cur = ' aria-current="page"' if path.startswith("get-involved/") else ""
    gi_menu = t.get("get_involved_menu", t["get_involved_btn"])
    menu_html = "\n          ".join(nav + [f'<a href="{link("get-involved/")}"{gi_cur}>{gi_menu}</a>'])
    script = f'\n<script src="{pre}assets/forms.js" defer></script>' if forms else ""
    full_title = t["title_suffix"] if not title else f"{title} | {t['title_suffix']}"
    alt = ""
    if has_es:
        alt = (f'\n<link rel="alternate" hreflang="en" href="{en_href}">'
               f'\n<link rel="alternate" hreflang="es" href="{pre}es/{path}">')
    switch = lang_switch(lang, en_href, es_href)
    switch_m = lang_switch(lang, en_href, es_href, " lang-m")
    html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_title}</title>
<meta name="description" content="{desc}">
{alt}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@600;800&family=Montserrat:wght@400;500;700;800&display=swap">
<link rel="icon" type="image/png" sizes="32x32" href="{pre}assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{pre}assets/favicon-16.png">
<link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{pre}assets/site.css">{script}
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>

<header class="top">
  <div class="wrap">
    <a class="logo" href="{home}" aria-label="{t["logo_aria"]}"><img src="{pre}assets/logo-governor-elect.png" alt="" width="600" height="314"></a>
    <nav class="links" aria-label="Main">
      {nav_html}
      <a class="btn btn-green" href="{link("get-involved/")}"{gi_cur}>{t["get_involved_btn"]}</a>
      {switch}
    </nav>
    <div class="top-right">
      {switch_m}
      <details class="menu">
        <summary>{t["menu"]}</summary>
        <nav class="panel" aria-label="Main">
            {menu_html}
        </nav>
      </details>
    </div>
  </div>
</header>

<main id="main">
{body.replace("{home}", home).replace("{pre}", pre)}
</main>

<footer>
  <div class="wrap">
    <div>
      <a class="logo logo-foot" href="{home}"><img src="{pre}assets/logo-governor-elect.png" alt="{t["logo_alt"]}" width="600" height="314"></a>
    </div>
    <div>
      <h4>{t["contact"]}</h4>
      <p><a href="mailto:info@helenatransition.com">info@helenatransition.com</a></p>
      <p><a href="mailto:press@helenatransition.com">press@helenatransition.com</a></p>
      <p><a href="{link("invitehelena/")}">{t["invite_link"]}</a></p>
    </div>
    <div>
      <h4>{t["follow"]}</h4>
      <ul>
        <li><a href="https://www.facebook.com/helena4RI" target="_blank" rel="noopener">Facebook</a></li>
        <li><a href="https://www.instagram.com/helenabfoulkes/" target="_blank" rel="noopener">Instagram</a></li>
        <li><a href="https://x.com/HelenaBFoulkes" target="_blank" rel="noopener">X</a></li>
      </ul>
    </div>
    <div class="legal">
      <p class="paid">{t["built_by"]}</p>
      <p><a href="{pre}privacy-policy/">{t["privacy"]}</a></p>
    </div>
  </div>
</footer>
</body>
</html>
"""
    out = ROOT / out_path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT.parent))


# ---------- news: one file per press release in _build/news/ ----------
# File name = web address: _build/news/2026-11-04-some-title.txt -> news/2026-11-04-some-title/
# See "How to post a press release" in the README.

NEWS_SRC = ROOT / "_build" / "news"
NEWS_OUT = ROOT / "news"
SLUG_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+$")


def _fmt_date(d):
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def _inline(text):
    """Escape text, then allow [link text](https://...) links."""
    t = _esc(text)
    return re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|mailto:[^)\s]+)\)",
                  lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)


def _body_html(text):
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l.rstrip() for l in block.strip().splitlines() if l.strip()]
        if not lines:
            continue
        if lines[0].startswith("## "):
            out.append(f"<h3>{_inline(lines[0][3:])}</h3>")
            lines = lines[1:]
            if not lines:
                continue
        if all(l.startswith("- ") for l in lines):
            items = "".join(f"<li>{_inline(l[2:])}</li>" for l in lines)
            out.append(f"<ul>{items}</ul>")
        else:
            out.append(f"<p>{_inline(' '.join(lines))}</p>")
    return "\n        ".join(out)


def load_news():
    items = []
    for f in sorted(NEWS_SRC.glob("*.txt")):
        slug = f.stem
        if not SLUG_RE.match(slug):
            raise SystemExit(f"News file name must look like 2026-11-04-short-title.txt (lowercase, dashes): {f.name}")
        raw = f.read_text(encoding="utf-8")
        if "\n---" not in raw:
            raise SystemExit(f"{f.name}: put a line with --- between the details and the release text")
        meta_txt, body = raw.split("\n---", 1)
        meta = {}
        for line in meta_txt.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip()
        for k in ("title", "summary"):
            if not meta.get(k):
                raise SystemExit(f"{f.name}: missing '{k}:' line")
        d = _date.fromisoformat(meta.get("date") or slug[:10])
        items.append({
            "slug": slug, "date": d, "title": meta["title"], "summary": meta["summary"],
            "type": meta.get("type", "Press release"),
            "body": body.lstrip("-").strip(),
        })
    items.sort(key=lambda i: (i["date"], i["slug"]), reverse=True)
    return items


NEWS = load_news()


def news_list(items, empty="No press releases yet."):
    if not items:
        return f'      <li><div></div><div><p>{empty}</p></div></li>'
    out = []
    for i in items:
        out.append(f"""      <li><div class="when">{_fmt_date(i["date"])}</div><div><span class="tag">{_esc(i["type"])}</span><h3><a href="{{pre}}news/{i["slug"]}/">{_esc(i["title"])}</a></h3><p>{_esc(i["summary"])}</p></div></li>""")
    return "\n".join(out)


def release_page(i):
    return f"""  <section class="hero slim">
    <div class="wrap">
      <p class="eyebrow"><a href="{{pre}}news/" style="color:inherit">News</a> / {_esc(i["type"])}</p>
      <h1>{_esc(i["title"])}</h1>
      <p class="lead">{_fmt_date(i["date"])}</p>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <div class="prose release">
        {_body_html(i["body"])}
        <p class="release-back"><a href="{{pre}}news/">&larr; All news</a></p>
      </div>
    </div>
  </section>
"""


# Plans from helenafoulkes.com/plans (Oct 22, 2026). PDFs are copied into plans/files/ so they
# keep working after the campaign site is replaced. Links are relative to the plans/ page.
PLANS = [
    ("Healthcare", "July 6", "Reimagining Rhode Island Healthcare",
     "Making Quality, Affordable Healthcare Accessible for All Rhode Islanders",
     "files/Reimagining-Rhode-Island-Healthcare.pdf"),
    ("Jobs/Economy", "June 4", "Believe in Rhode Island Part 3",
     "Creating & Growing Good-Paying Jobs",
     "files/Believe-in-Rhode-Island-Creating-Growing-Good-Paying-Jobs.pdf"),
    ("Jobs/Economy", "May 20", "Believe in Rhode Island Part 2",
     "Childcare and Transportation for Working Families",
     "files/Childcare-Transportation.pdf"),
    ("Jobs/Economy", "May 13", "Believe in Rhode Island Part 1",
     "$100 Million Proposal for Career and Technical Education",
     "files/Classroom-to-Career.pdf"),
    ("Energy", "April 2", "No False Choices",
     "Affordable Utility Bills and a Clean Energy Future",
     "files/No-False-Choices.pdf"),
    ("Housing", "March 2", "The Rhode Home Program",
     "Increasing Supply and Making Housing Affordable for all Rhode Islanders",
     "files/The-Rhode-Home-Program.pdf"),
    ("RIDOT Reform", "January 13", "Never Again: Accountability and Expertise to Stop the Next Bridge Disaster",
     "A Plan to Create the Office of Safety and Accountability, Putting Taxpayers and Safety Ahead of Contractor Profits",
     "files/Department-of-Transportation.pdf"),
    ("Ethics Reform", "January 12", "You Shouldn\u2019t Have to Know a Guy",
     "Ensuring the State House Works for All Rhode Islanders, Not Just the Insiders",
     "files/You-Shouldnt-Have-to-Know-a-Guy.pdf"),
]


def plan_cards(t, lang):
    out = []
    for i, (cat, date, title, desc, url) in enumerate(PLANS):
        if lang == "es":
            cat, title, desc = t["plans"][i]
        out.append(f"""      <div class="card">
        <p class="who">{cat}</p>
        <h3>{title}</h3>
        <p>{desc}</p>
        <div class="spacer"></div>
        <a class="btn btn-blue" href="{{pre}}plans/{url}" target="_blank" rel="noopener"{' hreflang="en"' if lang == "es" else ""}>{t["plans_btn"]}</a>
      </div>""")
    return "\n".join(out)


# ---------- shared content ----------

# The two forms promoted across the site (Home, Get Involved). Serve comes first.
# Invite the Governor-elect (invitehelena/) is linked only from the footer Contact section.
def action_cards(t):
    cards = []
    for href, title, text, primary in (
        ("serve/", t["serve_title"], t["serve_card"], True),
        ("share-an-idea/", t["idea_title"], t["idea_card"], False),
    ):
        cls = "card primary" if primary else "card"
        btn = "btn-green" if primary else "btn-blue"
        cards.append(f"""      <div class="{cls}">
        <h3>{title}</h3>
        <p>{text}</p>
        <div class="spacer"></div>
        <a class="btn {btn}" href="{{home}}get-involved/{href}">{title}</a>
      </div>""")
    return "\n".join(cards)


# ---------- pages (each takes t = the text for one language) ----------

def home_page(t):
    return f"""  <section class="hero split photo">
    <div class="wrap">
      <div>
        <h1>{t["home_h1"]}</h1>
        <p class="lead">{t["home_lead"]}</p>
        <div class="ctas">
          <a class="btn btn-green" href="{{home}}get-involved/serve/">{t["serve_title"]}</a>
          <a class="btn btn-ghost" href="{{home}}get-involved/share-an-idea/">{t["idea_title"]}</a>
        </div>
      </div>
      <div class="hero-photo">
        <img src="{{pre}}assets/img/helena-hero.webp" alt="{t["home_hero_alt"]}" width="665" height="900">
      </div>
    </div>
  </section>

  <section class="band lav">
    <div class="wrap">
      <div class="sec-head">
        <h2>{t["home_ways"]}</h2>
      </div>
      <div class="cards">
{action_cards(t)}
      </div>
    </div>
  </section>

"""


# Leadership photos, in the same order as "leaders" in EN and ES. Only people in LEADER_EMAILS show an email.
LEADER_PHOTOS = ["caitlin-molina", "rj-kermes", "jon-romano", "jon-carvalho", "elisabeth-wales", "anthony-aquino"]
LEADER_EMAILS = {"caitlin-molina": "caitlin@helenatransition.com", "rj-kermes": "rj@helenatransition.com", "jon-romano": "romano@helenatransition.com", "jon-carvalho": "jon@helenatransition.com", "elisabeth-wales": "elisabeth@helenatransition.com", "anthony-aquino": "anthony@helenatransition.com"}
# Left out of the built pages until they're announced. To bring someone back, remove their photo name here and rebuild.
LEADERS_HIDDEN = set()


# Leadership Transition Committee. Names and organizations are the same in English and Spanish.
# Chairs: (name, photo in assets/img/team/). Members: (name, organization), in Manual slide 11 order.
COMMITTEE_CHAIRS = [("Bari Harlam", "bari-harlam"), ("Mayor Maria Rivera", "maria-rivera")]
COMMITTEE_MEMBERS = [
    ("Donato (“Dan”) A. Bianco, Jr.", "Laborers' International Union of North America"),
    ("Carrie Bridges", "Brown University Health"),
    ("Joanne Chang", "Investor & Strategy Advisor"),
    ("David Cicilline", "Rhode Island Foundation"),
    ("Maria Barry", "RIHousing Board of Commissioners"),
    ("Janet Coit", "Farm Fresh RI"),
    ("Rep. Nathan W. Biah Sr.", "RI House of Representatives"),
    ("Christian Cowan", "Polaris"),
    ("Pat Crowley", "Rhode Island AFL-CIO"),
    ("Senator Lou DiPalma", "RI Senate"),
    ("Dr. Sarah Friedman Lowe", "Education Strategy, City of Central Falls"),
    ("Keith Kelly", "Citizens Bank"),
    ("Billy Libby", "Upper90"),
    ("Jesse Martin", "SEIU Rhode Island State Council"),
    ("Patricia Martinez", "Central Falls School District"),
    ("Cortney Nicolato", "United Way of Rhode Island"),
    ("Paige Parks", "Rhode Island KIDS COUNT"),
    ("Mayor Joe Polisena", "Town of Johnston"),
    ("Dr. Pablo Rodriguez", "Nuestra Salud Productions"),
    ("Sandi Peterson", "Clayton, Dubilier & Rice"),
    ("Mike McNally", "Granite Construction"),
]


def leaders(t):
    if len(t["leaders"]) != len(LEADER_PHOTOS):
        raise SystemExit(f'"leaders" has {len(t["leaders"])} people but LEADER_PHOTOS has {len(LEADER_PHOTOS)} photos')
    out = []
    for (name, title), img in zip(t["leaders"], LEADER_PHOTOS):
        if img in LEADERS_HIDDEN:
            continue
        email = LEADER_EMAILS.get(img)
        mail = f'\n          <p class="email"><a href="mailto:{email}">{t["email_label"]}</a></p>' if email else ""
        out.append(f"""        <div class="person">
          <img class="portrait" src="{{pre}}assets/img/team/{img}.webp" alt="{name}" width="480" height="480" loading="lazy">
          <h3>{name}</h3>
          <p class="role">{title}</p>{mail}
        </div>""")
    return "\n".join(out)


def team_page(t):
    bio = "\n".join(f"        <p>{p}</p>" for p in t["team_bio"])
    chairs = "\n".join(f"""        <div class="person">
          <img class="portrait" src="{{pre}}assets/img/team/{img}.webp" alt="{name}" width="480" height="480" loading="lazy">
          <h3>{name}</h3>
          <p class="role">{t["chair_title"]}</p>
        </div>""" for name, img in COMMITTEE_CHAIRS)
    members = "\n".join(
        f"""        <li><strong>{name}</strong><span>{org}</span></li>""" for name, org in COMMITTEE_MEMBERS)
    committee_section = f"""
  <section class="band">
    <div class="wrap">
      <div class="sec-head wide">
        <h2>{t["team_committee_h2"]}</h2>
      </div>
      <h3 class="sub-h">{t["committee_chairs_h3"]}</h3>
      <div class="people">
{chairs}
      </div>
      <h3 class="sub-h sub-h-next">{t["committee_members_h3"]}</h3>
      <ul class="members">
{members}
      </ul>
    </div>
  </section>
""" if SHOW_COMMITTEE else ""
    return f"""  <section class="hero slim">
    <div class="wrap">
      <p class="eyebrow">{t["team_eyebrow"]}</p>
      <h1>{t["team_h1"]}</h1>
      <p class="lead">{t["team_lead"]}</p>
    </div>
  </section>

  <section class="band">
    <div class="wrap bio">
      <div class="bio-photos">
        <img class="bio-photo" src="{{pre}}assets/img/helena-and-husband.webp" alt="{t["team_photo1_alt"]}" width="1000" height="620">
        <img class="bio-photo" src="{{pre}}assets/img/helena-at-park.webp" alt="{t["team_photo2_alt"]}" width="1000" height="667">
      </div>
      <div class="prose">
        <p class="eyebrow" style="color:var(--green)">{t["team_bio_eyebrow"]}</p>
        <h2 style="font-size:clamp(32px,4.6vw,48px);color:var(--blue);margin-bottom:18px">{t["team_bio_h2"]}</h2>
{bio}
      </div>
    </div>
  </section>

  <section class="band soft">
    <div class="wrap">
      <div class="sec-head">
        <h2>{t["team_leaders_h2"]}</h2>
      </div>
      <div class="people">
{leaders(t)}
      </div>
    </div>
  </section>
{committee_section}"""


# ---------- Inauguration page ----------
# Donate link from the payment processor (to be decided). Empty = the button shows as a placeholder.
INAUG_DONATE_URL = ""
# Email for company and organization gifts. Empty = placeholder.
INAUG_EMAIL = ""
# Legal name and disclaimer line under the Donate button, from counsel. Empty = placeholder.
INAUG_DISCLAIMER = ""
# Director and co-chairs: (name, photo in assets/img/team/ or "", title key). Empty name = placeholder card.
INAUG_LEADERS = [
    ("Nora Barre", "nora-barre", "inaug_director_title"),
    ("Kate Ramstad", "kate-ramstad", "inaug_finance_title"),
    ("Lisa Andoscia", "lisa-andoscia", "inaug_chair_title"),
    ("Donna Paolino Coia", "donna-paolino", "inaug_chair_title"),
    ("Frank DiGiammarino", "frank-digiammarino", "inaug_chair_title"),
    ("Dr. Saira Hussein", "saira-hussein", "inaug_chair_title"),
    ("Julie Owens", "julie-owens", "inaug_chair_title"),
    ("Senator Ana Quezada", "ana-quezada", "inaug_chair_title"),
    ("Navyn Salem", "navyn-salem", "inaug_chair_title"),
    ("Michael Stephens", "michael-stephens", "inaug_chair_title"),
]
# RSVP or ticket link (Fillout). Empty = the Attend button shows as a placeholder.
INAUG_ATTEND_URL = ""
# Event details for the Attend box. Empty = placeholder.
INAUG_DATE = "January 5, 2027"
INAUG_TIME = ""
INAUG_PLACE = ""
# Sections. "Inaugural Details" (the week's events, "inaug_events" in EN and ES) always shows, above the leadership team.
# 11/11: scope cut to leadership (no payments on the site, per Bill). Donate/Attend/Thank you
# stay in the code, switched off; set to True to bring one back.
INAUG_SHOW_DONATE = False
INAUG_SHOW_ATTEND = False
INAUG_SHOW_THANKS = False
INAUG_SHOW_HOST = True
# Inaugural Host Committee: names only, one string per person. Same card style as Committee Members on Meet the Team.
# Empty = placeholder cards. Same in English and Spanish.
INAUG_HOST_COMMITTEE = [
    "Carol Acosta",
    "Kristen Adamo",
    "Suzy Alba",
    "Gladys M. Alvarez-Arceo",
    "Councilman Andy Andujar",
    "Angie Bannerman Ankoma",
    "Reverend Antonio Aquino",
    "Kennedy Arias",
    "Gerina Auguste",
    "Collin Bailey",
    "Ting Barnard",
    "Emelda Benitez",
    "Gil Bianchi",
    "David Black",
    "Alexandra Borges",
    "Lisa Bortolotti",
    "Chris Bove",
    "Margaret Brassard",
    "Wanda Brown",
    "Maria Bucci",
    "Susan Cicilline Buonanno",
    "Raisa Burgos",
    "Melissa Cardin",
    "Kathleen Breen Combes",
    "Angie Cooper",
    "Rep. Cherie Cruz",
    "Meredith Curren",
    "Abby Deaza",
    "Ginny Deaza",
    "Cameron Deutsch",
    "Rep. Grace Diaz",
    "Renu Englehart",
    "Travis Escobar",
    "Councilman Pedro Espinal",
    "Kayla Febles",
    "Niurka Ferreira",
    "Crisolita Figueroa",
    "Jenn Freitas",
    "Rich Fuka",
    "Yaremi Grullon",
    "Tina Guenette",
    "Brian Guzman",
    "Iasha Hall",
    "Earl Hazard",
    "Maura Healy",
    "Nelly Hoffens-Vargas",
    "Cameron Hudson",
    "Nicole Issa",
    "Jackie Jackson-Askie",
    "David Kaloupek",
    "Tom Kane",
    "Rep. Rebecca Kislak",
    "Rosalie Kosnitsky",
    "Lubicristin Lora",
    "Garrett Mancieri",
    "Frank Manfredi Jr.",
    "Chris Marsella",
    "Vincent Marzullo",
    "Dania Mateo",
    "Steve McAllister",
    "Jenn McGee",
    "Senator Mark McKenney",
    "Carina Monge",
    "Betsy Liliana Montes",
    "Councilor Andrew W. Iriarte Moore",
    "Marina Morrissey",
    "Laurel Mulherin",
    "Juan Carlos Payero",
    "Belkys Pena",
    "Vanna Phin",
    "Lisa Pina-Warren",
    "Sue Piras",
    "Mayor Joseph Polisena Sr.",
    "Pin Prum",
    "Upine Inthaphone Prum",
    "Santiago and Tania Quezada",
    "Farouk Rajab",
    "Perry Raso",
    "Jessica Ricci",
    "Councilman Alberto Rivas",
    "Riley Rivas",
    "Johandry Rodriguez",
    "Kenny San Antonio",
    "Juana Santana",
    "Simon Sarkisian",
    "Tuni Schartner",
    "Jake Schiffman",
    "Asher Schofield",
    "Lisa Scorpio",
    "Rep. Scott Slater",
    "Roungrut Sonevong",
    "Councilman Franklin Solano",
    "Rep. Tina Spears",
    "Matt Stone",
    "Roger Suchite",
    "Olinda Suchite-Mendez",
    "Felix Taveras",
    "Councilman Jim Taylor",
    "Tiana Ochoa Teo",
    "Hillary Thilavong",
    "Leomary Toribio",
    "Senator Lammis Vargas",
    "Annisha Vasquez",
    "Emilia Vaziri",
    "Dale Venturi",
    "Sandra Victorino",
    "Maliyphone Aymee Vongprachanh",
]
# Thank-you lists. Names only, same in English and Spanish. Empty = placeholder rows for the mock.
INAUG_THANKS_PEOPLE = []
INAUG_THANKS_ORGS = []


def inaug_person(t, name, img, title_key):
    if img:
        pic = f'<img class="portrait" src="{{pre}}assets/img/team/{img}.webp" alt="{name}" width="480" height="480" loading="lazy">'
    else:
        pic = f'<div class="portrait" aria-hidden="true">{t["ph_photo"]}</div>'
    shown = name or t["ph_name"]
    return f"""        <div class="person">
          {pic}
          <h3>{shown}</h3>
          <p class="role">{t[title_key]}</p>
        </div>"""


def thanks_list(items, placeholder, n=6):
    rows = items or [ph(placeholder)] * n
    return "\n".join(f"        <li><strong>{x}</strong></li>" for x in rows)


def inauguration_page(t):
    leaders_html = "\n".join(inaug_person(t, *p) for p in INAUG_LEADERS if p[2] != "inaug_chair_title")
    chairs_html = "\n".join(inaug_person(t, *p) for p in INAUG_LEADERS if p[2] == "inaug_chair_title")
    if INAUG_DONATE_URL:
        donate_btn = f'<a class="btn btn-green" href="{INAUG_DONATE_URL}" target="_blank" rel="noopener">{t["inaug_donate_btn"]}</a>'
    else:
        donate_btn = f'<a class="btn btn-green" href="#donate">{t["inaug_donate_btn"]}</a> {ph("Link from payment processor")}'
    email = f'<a href="mailto:{INAUG_EMAIL}">{INAUG_EMAIL}</a>' if INAUG_EMAIL else ph("email")
    fine = INAUG_DISCLAIMER or ph("Committee legal name and disclaimer from counsel")
    if INAUG_ATTEND_URL:
        attend_btn = f'<a class="btn btn-green" href="{INAUG_ATTEND_URL}" target="_blank" rel="noopener">{t["inaug_attend_btn"]}</a>'
    else:
        attend_btn = f'<a class="btn btn-green" href="#attend">{t["inaug_attend_btn"]}</a> {ph("RSVP or ticket link")}'
    hero = f"""  <section class="hero slim">
    <div class="wrap">
      <p class="eyebrow">{t["inaug_eyebrow"]}</p>
      <h1>{t["inaug_h1"]}</h1>
      <p class="lead">{t["inaug_lead"]}</p>
    </div>
  </section>
"""
    donate = f"""
  <section class="band lav" id="donate">
    <div class="wrap">
      <div class="donate">
        <div>
          <p class="eyebrow" style="color:var(--green)">{t["inaug_donate_eyebrow"]}</p>
          <h2>{t["inaug_donate_h2"]}</h2>
          <p>{t["inaug_donate_text"]}</p>
        </div>
        <div class="donate-act">
          <p>{donate_btn}</p>
          <p class="fine">{t["inaug_donate_large"]} {email}.</p>
          <p class="fine">{fine}</p>
        </div>
      </div>
"""
    attend = f"""      <div class="donate" id="attend">
        <div>
          <p class="eyebrow" style="color:var(--green)">{t["inaug_attend_eyebrow"]}</p>
          <h2>{t["inaug_attend_h2"]}</h2>
          <p>{t["inaug_attend_text"]}</p>
          <ul class="event-facts">
            <li><strong>{t["inaug_when"]}</strong> {t["inaug_date"] if INAUG_DATE else ph(t["inaug_when"])}{", " + INAUG_TIME if INAUG_TIME else " " + ph(t["inaug_time"])}</li>
            <li><strong>{t["inaug_where"]}</strong> {INAUG_PLACE or ph(t["inaug_place"])}</li>
          </ul>
        </div>
        <div class="donate-act">
          <p>{attend_btn}</p>
          <p class="fine">{t["inaug_attend_fine"]}</p>
        </div>
      </div>
"""
    give_close = """    </div>
  </section>
"""
    events = "\n".join(f"""        <li>
          <p class="day"><span>{day}</span>{date}</p>
          <div>
            <h3>{title}</h3>
            <p class="what">{what}</p>
            <p>{place}</p>{f"""
            <p>{note}</p>""" if note else ""}
          </div>
        </li>""" for day, date, title, what, place, note in t["inaug_events"])
    details = f"""
  <section class="band soft" id="details">
    <div class="wrap">
      <div class="sec-head wide">
        <h2>{t["inaug_details_h2"]}</h2>
      </div>
      <ul class="events">
{events}
      </ul>
    </div>
  </section>
"""
    leaders = f"""
  <section class="band">
    <div class="wrap">
      <div class="sec-head wide">
        <h2>{t["inaug_leaders_h2"]}</h2>
      </div>
      <div class="people">
{leaders_html}
      </div>
    </div>
  </section>
"""
    host_rows = INAUG_HOST_COMMITTEE or [t["ph_name"]] * 6
    host_members = "\n".join(f"""        <li><strong>{name}</strong></li>""" for name in host_rows)
    host = f"""
  <section class="band soft">
    <div class="wrap">
      <div class="sec-head wide">
        <h2>{t["inaug_committee_h2"]}</h2>
      </div>
      <h3 class="sub-h">{t["inaug_chairs_h3"]}</h3>
      <div class="people">
{chairs_html}
      </div>
      <h3 class="sub-h sub-h-next">{t["inaug_host_h2"]}</h3>
      <ul class="members">
{host_members}
      </ul>
    </div>
  </section>
"""
    thanks = f"""
  <section class="band soft">
    <div class="wrap">
      <div class="sec-head wide">
        <h2>{t["inaug_thanks_h2"]}</h2>
        <p>{t["inaug_thanks_lead"]}</p>
      </div>
      <h3 class="sub-h">{t["inaug_people_h3"]}</h3>
      <ul class="members">
{thanks_list(INAUG_THANKS_PEOPLE, t["ph_name"])}
      </ul>
      <h3 class="sub-h sub-h-next">{t["inaug_orgs_h3"]}</h3>
      <ul class="members">
{thanks_list(INAUG_THANKS_ORGS, t["ph_org"])}
      </ul>
    </div>
  </section>
"""
    parts = [hero]
    if INAUG_SHOW_DONATE or INAUG_SHOW_ATTEND:
        give = donate if INAUG_SHOW_DONATE else '\n  <section class="band lav" id="donate">\n    <div class="wrap">\n'
        if INAUG_SHOW_ATTEND:
            give += attend
        parts.append(give + give_close)
    parts.append(details)
    parts.append(leaders)
    if INAUG_SHOW_HOST:
        parts.append(host)
    if INAUG_SHOW_THANKS:
        parts.append(thanks)
    return "".join(parts)


def get_involved_page(t):
    values = "\n".join(f"        <li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["gi_values"])
    return f"""  <section class="hero slim">
    <div class="wrap">
      <p class="eyebrow">{t["gi_eyebrow"]}</p>
      <h1>{t["gi_h1"]}</h1>
      <p class="lead">{t["gi_lead"]}</p>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <div class="sec-head">
        <p class="eyebrow">{t["gi_about_eyebrow"]}</p>
        <h2>{t["gi_about_h2"]}</h2>
      </div>
      <ul class="values">
{values}
      </ul>
      <p style="margin-top:32px"><a class="btn btn-line" href="{{home}}team/">{t["gi_meet_btn"]}</a></p>
    </div>
  </section>

  <section class="band lav" id="forms">
    <div class="wrap">
      <div class="sec-head">
        <p class="eyebrow">{t["gi_action_eyebrow"]}</p>
        <h2>{t["gi_action_h2"]}</h2>
      </div>
      <div class="cards">
{action_cards(t)}
      </div>
    </div>
  </section>
"""


def form_page(t, lang, key, eyebrow, title, lead, side_html, label, crumb=True, top_html=""):
    trail = f'<a href="{{home}}get-involved/" style="color:inherit">{t["form_crumb"]}</a> / {eyebrow}' if crumb else eyebrow
    return f"""  <section class="hero slim">
    <div class="wrap">
      <p class="eyebrow">{trail}</p>
      <h1>{title}</h1>
      <p class="lead">{lead}</p>
    </div>
  </section>

  <section class="band lav">{top_html}
    <div class="wrap form-layout">
      <div class="form-side">
        <h2 style="font-size:clamp(28px,3.6vw,38px);color:var(--blue);margin-bottom:14px">{t["form_next_h2"]}</h2>
        {side_html}
      </div>
      <div data-form="{key}" data-lang="{lang}" data-label="{label}">
        <p class="note">{t["form_loading"]}</p>
      </div>
    </div>
  </section>
"""


def idea_page(t, lang):
    return form_page(t, lang, "idea", t["idea_title"], t["idea_title"], t["idea_lead"],
                     f"<p>{t['form_next']}</p>", t["idea_label"])


def invite_page(t, lang):
    return form_page(t, lang, "event", t["invite_page_title"], t["invite_page_title"], t["invite_lead"],
                     f"<p>{t['form_next']}</p>", t["invite_label"], crumb=False)


# The State of Rhode Island page on how to apply for state jobs. The Serve page sends job seekers here.
STATE_JOBS_URL = "https://hr.ri.gov/jobapplicant/apply/"


def serve_page(t, lang):
    return form_page(t, lang, "serve", t["serve_title"], t["serve_title"], t["serve_lead"],
                     f"<p>{t['form_next']}</p>", t["serve_label"], top_html=f"""
    <div class="wrap jobs-wrap">
      <div class="jobs-note">
        <p>{t["serve_note"]}</p>
        <a class="btn btn-blue" href="{STATE_JOBS_URL}" target="_blank" rel="noopener">{t["serve_jobs_btn"]}</a>
        <p class="jobs-more">{t["serve_resume_note"]}</p>
      </div>
    </div>""")


def plans_page(t, lang):
    note = f'\n      <p class="note" style="margin-bottom:28px">{t["plans_note"]}</p>' if t["plans_note"] else ""
    return f"""  <section class="hero slim">
    <div class="wrap">
      <p class="eyebrow">{t["plans_eyebrow"]}</p>
      <h1>{t["plans_h1"]}</h1>
      <p class="lead">{t["plans_lead"]}</p>
    </div>
  </section>

  <section class="band soft">
    <div class="wrap">{note}
      <div class="cards">
{plan_cards(t, lang)}
      </div>
    </div>
  </section>
"""


def news_page(t, lang):
    # The list of press releases is always English (lang="en" on Spanish pages).
    list_lang = ' lang="en"' if lang == "es" else ""
    return f"""  <section class="hero slim">
    <div class="wrap">
      <p class="eyebrow">{t["news_eyebrow"]}</p>
      <h1>{t["news_h1"]}</h1>
      <p class="lead">{t["news_lead"]}</p>
    </div>
  </section>

  <section class="band">
    <div class="wrap">
      <ul class="news"{list_lang}>
{news_list(NEWS, t["news_empty"])}
      </ul>
    </div>
  </section>
"""

PRIVACY_PAGE = f"""  <section class="hero slim">
    <div class="wrap">
      <h1>Privacy Policy</h1>
    </div>
  </section>

  <section class="band">
    <div class="wrap legal-text">
{(ROOT / "_build" / "privacy.html").read_text(encoding="utf-8")}
    </div>
  </section>
"""



def redirect(path, target):
    """Small page that forwards an old address to its new one."""
    out = ROOT / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"><title>Moved</title></head><body><p>This page has moved: <a href="{target}">continue</a>.</p></body></html>
""", encoding="utf-8")
    print("wrote", out.relative_to(ROOT.parent), "->", target)


def build_news():
    keep = {i["slug"] for i in NEWS}
    for i in NEWS:
        page(f"news/{i['slug']}/", _esc(i["title"]), release_page(i), _esc(i["summary"]))
    # Remove pages for releases whose file was deleted.
    for d in NEWS_OUT.iterdir():
        if d.is_dir() and SLUG_RE.match(d.name) and d.name not in keep:
            shutil.rmtree(d)
            print("removed", d.relative_to(ROOT.parent))



def build_lang(lang):
    t = TEXT[lang]
    page("", "", home_page(t), t["home_desc"], lang=lang)
    page("team/", t["team_title"], team_page(t), t["team_desc"], lang=lang)
    page("inauguration/", t["inaug_title"], inauguration_page(t), t["inaug_desc"], lang=lang)
    page("get-involved/", t["gi_title"], get_involved_page(t), t["gi_desc"], lang=lang)
    page("get-involved/share-an-idea/", t["idea_page_title"], idea_page(t, lang), t["idea_desc"], forms=True, lang=lang)
    page("invitehelena/", t["invite_page_title"], invite_page(t, lang), t["invite_desc"], forms=True, lang=lang)
    page("get-involved/serve/", t["serve_page_title"], serve_page(t, lang), t["serve_desc"], forms=True, lang=lang)
    page("plans/", t["plans_title"], plans_page(t, lang), t["plans_desc"], lang=lang)
    page("news/", t["news_title"], news_page(t, lang), t["news_desc"], lang=lang)


if __name__ == "__main__":
    build_lang("en")
    build_lang("es")
    redirect("get-involved/invite/", "../../invitehelena/")
    page("privacy-policy/", "Privacy Policy", PRIVACY_PAGE, "Privacy Policy and Terms of Use.")
    build_news()
