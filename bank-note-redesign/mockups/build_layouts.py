"""Builds the Bank Note layout-options gallery (Dec. 11, 2026, content, six hierarchies).

Writes bank-note-layout-options.html next to this script. Images live in ./images.
Run: python3 build_layouts.py
"""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
EDU = "https://www.iowabankers.com/education"
IMG = "images/"

# ---------------------------------------------------------------- content
DATE = "Thursday, Dec. 11, 2026"

TAGS = {
    "policy": ("Policy", "#e6f0fb", "#0b4f96"),
    "reg": ("Regulation", "#e8ecf7", "#2a3f7a"),
    "industry": ("Industry", "#e5f4ec", "#21653f"),
    "ag": ("Ag and economy", "#eef6e1", "#4a6b12"),
    "iba": ("IBA at work", "#fdf1dc", "#8a5a12"),
}

TOP = {
    "emoji": "🏛️",
    "hed": "Who’ll steer bank bills in 2027",
    "update": "Legislative leaders are staying put for the session that opens Jan. 11, but the two "
              "committees that matter most to banks have new chairs.",
    "why": "Committee chairs decide which bills get a hearing and when they move. Commerce is the "
           "first stop for banking, financial services and insurance bills.",
    "zoom": [
        "<b>Commerce:</b> Sen. Kara Warme (R-Ames) succeeds Sen. Mike Bousselot. Rep. Taylor Collins "
        "(R-Mediapolis) takes the House gavel.",
        "<b>State Government:</b> Sen. Jason Schultz (R-Schleswig), a past IBA Legislator of the Year, and "
        "Rep. Brent Siegrist (R-Council Bluffs). This committee handled IBA-backed public funds legislation in 2026.",
    ],
    "nums": "Republicans hold 56-44 in the House and 32-18 in the Senate, with Gov.-elect Rob Sand’s veto "
            "pen on the other side.",
    "next": "The IBA is building relationships with returning and new lawmakers before the gavel drops.",
    "cta": "See every chair and leader",
    "teaser": "New Commerce chairs in both chambers, and what divided government means for bank bills.",
    "one": "New Commerce Committee chairs in both chambers will decide which bank bills get a hearing in 2027.",
}

NEWS = [
    {"tag": "policy", "emoji": "🌾", "hed": "Farm bill deal would double guaranteed loan limits",
     "update": "House and Senate ag leaders unveiled a bipartisan five-year farm bill, the first full one "
               "since 2018. It would raise guaranteed farm ownership loans from $1.75 million to $3.5 million "
               "and operating loans from $1.75 million to $3 million, and allow year-round E15.",
     "why": "Bigger guarantees give ag lenders more room to serve larger operations.",
     "next": "Congress is pushing to pass it before year-end.",
     "cta": "Read the deal details", "cta2": "Urge Congress to pass it",
     "teaser": "Guaranteed loan limits would roughly double. Congress wants it done by year-end.",
     "one": "A bipartisan five-year farm bill would raise guaranteed farm loan limits to as much as $3.5 million."},
    {"tag": "reg", "emoji": "📋", "hed": "CAMELS ratings shift from paperwork to real risk",
     "update": "Federal regulators finalized CAMELS changes that weigh risks to a bank’s financial condition "
               "more than its policies, procedures and documentation.",
     "why": "Exam ratings should track what can actually hurt your bank. The OCC plans its own proposal soon.",
     "cta": "Read what changed",
     "teaser": "Final changes put risk ahead of documentation. The OCC has its own proposal coming.",
     "one": "Final CAMELS changes put real financial risk ahead of documentation in exam ratings."},
    {"tag": "iba", "emoji": "🏦", "hed": "Just 4.4% of $2.68 billion in public funds stays with Iowa banks",
     "update": "In a “Bank News” column, IBA President and CEO Adam Gregg cites a Common Sense Institute report: "
               "two public investment trusts grew to $2.68 billion in fiscal 2026, while the share invested with "
               "Iowa-based institutions fell to 4.4%.",
     "why": "Public deposits held locally fund local loans. It’s a likely 2027 legislative issue.",
     "cta": "Read Gregg’s column",
     "teaser": "Public trusts hit $2.68 billion. Iowa institutions hold just 4.4%.",
     "one": "Public trusts grew to $2.68 billion, but only 4.4% sits with Iowa institutions."},
    {"tag": "ag", "emoji": "📈", "hed": "Iowa farmland up 3.1%, down after inflation",
     "update": "Iowa State University’s 2026 survey puts the average acre at $11,912, up 3.1%. Adjusted for "
               "inflation, values fell 0.9%.",
     "why": "Higher rates, input costs and lower commodity prices weighed on values, while strong demand and "
            "yields held them up. Watch collateral in your ag book.",
     "cta": "Read the ISU report",
     "teaser": "$11,912 an acre, up 3.1%, but down 0.9% after inflation.",
     "one": "ISU’s survey puts Iowa farmland at $11,912 an acre, up 3.1% but down 0.9% after inflation."},
    {"tag": "industry", "emoji": "🤝", "hed": "ABA names a new ag and rural banking lead",
     "update": "The ABA named Lilia Horder senior vice president for agricultural and rural banking. She brings "
               "nearly 20 years in ag policy, including more than a decade at the USDA.",
     "why": "She’ll lead ABA’s ag advocacy and its Agricultural and Rural Bankers Committee, a direct line for "
            "Iowa ag lenders.",
     "cta": "Meet Horder", "img": "horder.jpg",
     "teaser": "Lilia Horder, a USDA veteran, now leads ABA’s ag advocacy.",
     "one": "ABA hired USDA veteran Lilia Horder to lead its ag and rural banking advocacy."},
]

PP = [
    ("🔄", "<b>Bank Midwest</b>, Spirit Lake: CEO Mary Kay Bates will retire at the end of 2026 after 32 years. "
           "She stays on as board chair."),
    ("🔄", "<b>West Iowa Bank</b>, West Bend: SVP David Rayner retired Dec. 4 after 36 years."),
    ("👋", "<b>First Interstate Bank</b>: Krunal Thakor, commercial relationship manager, Ames."),
    ("👋", "<b>CBI Bank & Trust</b>, Muscatine: Katie Hoopes, vice president, digital marketing manager."),
    ("👋", "<b>Luana Savings Bank</b>, Luana: Michael Jones, assistant controller."),
]

WEBINARS = [
    ("Mon", "Dec. 14", "Excel Explained: What’s New in Microsoft 365"),
    ("Tue", "Dec. 15", "Deposit Year End Wrap-Up"),
    ("Tue", "Dec. 15", "Exposing Invisible Risk: Safeguard Your CECL Model from Validation Failure"),
    ("Wed", "Dec. 16", "Community Bank HMDA Workshop"),
    ("Wed", "Dec. 16", "Motivating and Managing Your Team"),
    ("Thu", "Dec. 17", "HMDA and Its Data Points"),
    ("Thu", "Dec. 17", "Suspicious Activity Reporting: Writing a Good Narrative"),
]

EVENTS = [
    ("Jan. 10-12", "Mid-Winter Management Conference", "Indian Wells, Calif.", True),
    ("Feb. 2", "Risk, Security and Business Continuity Workshop", "Johnston", False),
    ("Feb. 9-10", "Bank Management and Policy Conference", "Des Moines", True),
    ("Feb. 17", "Mortgage Sales Seminar", "Johnston", True),
    ("Feb. 25", "Numbers Talk & Bankers Need to Listen! Seminar", "Johnston", False),
]

DEADLINES = [
    ("🌾", "Tell Congress to pass the farm bill", "ABA’s grassroots campaign runs until Congress adjourns.", "Take action"),
    ("🏨", "Mid-Winter Conference early rate ends Dec. 19", "Sample deadline to show the format.", "Register"),
]

# ---------------------------------------------------------------- building blocks
def tag(k):
    name, bg, fg = TAGS[k]
    return f'<span class="tag" style="background:{bg};color:{fg}">{name}</span>'


def lnk(t):
    return f'<a class="lnk" href="#">{t} →</a>'


def btn(t, cls=""):
    return f'<a class="btn {cls}" href="#">{t} →</a>'


def sec(emoji, title, sub=""):
    s = f'<p class="sub">{sub}</p>' if sub else ""
    return f'<div class="sec"><h2><span class="em-o">{emoji}</span> {title}</h2>{s}</div>'


AUDIO = ('<a class="audio" href="#"><span class="play">▶</span><span class="atxt"><b>Short on time? Listen instead.</b>'
         '<span>A 4-minute audio recap of this week’s edition.</span></span><span class="dur">4:12</span></a>')


def mast(read="3-minute read", hello=True):
    h = ('<p class="hello">👋 Good morning. The 2027 session is a month out, and we know who’s holding the gavels. '
         'Here’s what matters this week.</p>') if hello else ""
    return (f'<div class="mast"><div class="word">Bank Note<span>.</span></div>'
            f'<div class="meta">{DATE} · ⏱️ {read} · Iowa Bankers Association</div>{h}{AUDIO}</div>')


def ad(src, sponsor):
    return (f'<div class="ad"><small>A message from {sponsor}</small>'
            f'<img src="{IMG}{src}" alt="{sponsor} ad"></div>')


def top_story(compact=False, label="1 big thing"):
    t = TOP
    zoom = "".join(f"<li>{z}</li>" for z in t["zoom"])
    extra = "" if compact else (
        f'<p><b class="lab">By the numbers:</b> {t["nums"]}</p>'
        f'<p><b class="lab">What’s next:</b> {t["next"]}</p>')
    pics = "" if compact else (f'<div class="two tight"><img src="{IMG}commerce-chairs.jpg" alt="Commerce chairs">'
                               f'<img src="{IMG}stategov-chairs.jpg" alt="State Government chairs"></div>')
    return (f'<div class="st top"><p class="kick">{t["emoji"]} {label}</p><h3 class="big">{t["hed"]}</h3>'
            f'<img class="hero" src="{IMG}capitol.jpg" alt="Iowa State Capitol">'
            f'<p><b class="lab">The update:</b> {t["update"]}</p>'
            f'<p><b class="lab">Why Iowa bankers should care:</b> {t["why"]}</p>'
            f'<p><b class="lab">Zoom in:</b></p><ul>{zoom}</ul>{pics}{extra}{btn(t["cta"])}</div>')


def story(n, show_tag=True):
    tg = tag(n["tag"]) + " " if show_tag else ""
    nxt = f'<p><b class="lab">What’s next:</b> {n["next"]}</p>' if n.get("next") else ""
    links = lnk(n["cta"]) + (f' &nbsp; {lnk(n["cta2"])}' if n.get("cta2") else "")
    body = (f'<p><b class="lab">The update:</b> {n["update"]}</p>'
            f'<p><b class="lab">Why it matters:</b> {n["why"]}</p>{nxt}<p>{links}</p>')
    if n.get("img"):
        body = f'<div class="side"><img src="{IMG}{n["img"]}" alt=""><div>{body}</div></div>'
    return f'<div class="st">{tg}<h3>{n["emoji"]} {n["hed"]}</h3>{body}</div>'


def news_block(title="Banking briefs", sub="Policy, regulation and industry news in one place, most urgent first.",
               emoji="⚡", tags=True):
    return sec(emoji, title, sub) + "".join(story(n, tags) for n in NEWS)


def news_sorted():
    groups = [("🏛️ Policy and regulation", ["policy", "reg"]),
              ("🏦 IBA at work", ["iba"]),
              ("📈 Industry and economy", ["ag", "industry"])]
    out = sec("⚡", "Banking briefs", "One news section, sorted into three quick shelves.")
    for g, keys in groups:
        out += f'<p class="shelf">{g}</p>' + "".join(story(n, False) for n in NEWS if n["tag"] in keys)
    return out


def community(iba_item=True, photo=False):
    out = sec("🌽", "Across Iowa’s banking industry", "Your peers, your communities and the IBA.")
    if iba_item:
        out += (f'<div class="st"><div class="side wide"><img src="{IMG}portrait.jpg" alt="Portrait unveiling">'
                f'<div><h3>🖼️ A portrait for the Capitol</h3><p>IBA President and CEO Adam Gregg joined Gov. Kim '
                f'Reynolds for the unveiling of her official portrait. The IBA was a lead donor, and Gregg led the '
                f'fundraising.</p></div></div></div>')
    out += (f'<div class="st"><p class="kick">❤️ Banking in the Community</p><div class="side wide">'
            f'<img src="{IMG}homestate.jpg" alt="Home State Bank check presentation"><div>'
            f'<h3>A $50,000 goal for Polk City</h3><p><b>Home State Bank</b> committed $50,000 to the Polk City '
            f'Regional Park and named the Home State Bank Soccer Complex, opening spring 2028.</p>'
            f'<p class="fine">Iowa banks give $50.4 million and 300,000 volunteer hours a year. '
            f'<a class="lnk" href="#">Send us yours →</a></p></div></div></div>')
    pp = "".join(f"<li><span>{e}</span><span>{t}</span></li>" for e, t in PP)
    out += (f'<div class="st"><p class="kick">🤝 People and Places</p><ul class="pp">{pp}</ul>'
            f'<p class="fine"><a class="lnk" href="#">Share your bank’s news →</a></p></div>')
    if photo:
        out += photo_week()
    return out


def sponsor_banner(where="below"):
    return (f'<div class="assoc"><div class="logo">IOWA<br>BUSINESS<br>GROWTH</div><div><b>Brought to you by '
            f'Iowa Business Growth</b>, an IBA associate member providing SBA 504 loan financing for Iowa '
            f'businesses and lenders.</div></div>')


def spotlight():
    return (sec("⭐", "Member Spotlight") +
            f'<div class="card cream"><div class="side"><img class="round" src="{IMG}wittrock.jpg" alt="Nicole Wittrock">'
            f'<div><h3>Nicole Wittrock welcomes the growing pains</h3><p class="fine">Business development and strategy '
            f'specialist, Westside State Bank</p></div></div>'
            f'<p class="quote">💬 “If you don’t feel imposter syndrome, you’re probably not challenging yourself '
            f'enough. Welcome it, it’s a sign you’re growing.”</p>'
            f'<p><b class="lab">Fun fact:</b> She backpacked through seven countries at 23, and if she could master one '
            f'thing overnight, it’d be upholstery.</p>{btn("Read her story", "gold")}'
            f'{sponsor_banner()}<p class="fine">Know a banker we should feature? '
            f'<a class="lnk" href="#">Nominate them →</a></p></div>')


def photo_week():
    return (sec("📸", "Photo of the week") +
            f'<div class="st"><img class="hero" src="{IMG}photo-of-week.jpg" alt="IBA board of directors">'
            f'<p>The 2026-27 IBA board of directors met for the first time at First Iowa State Bank in Albia, '
            f'hosted by IBA Chair Melissa Spurgin. <a class="lnk" href="#">See who’s pictured →</a></p></div>')


def signoff():
    return ('<div class="sign"><p>💌 <b>That’s a wrap.</b> Got news, a promotion or a great community story? '
            'Reply to this email or write <b>editor@iowabankers.com</b>.</p>'
            '<p class="fine">Published by the Iowa Bankers Association · Johnston, Iowa</p></div>')


# ---------------------------------------------------------------- dates and deadlines (3 flavors)
def deadlines():
    cards = "".join(f'<div class="dl"><b>{e} {h}</b><span>{s}</span>{lnk(c)}</div>' for e, h, s, c in DEADLINES)
    return f'<p class="shelf">⏰ Deadlines and reminders</p><div class="two">{cards}</div>'


def resources():
    return ('<div class="links"><a href="#">🗓️ Full calendar</a><a href="#">🎓 Education and training</a>'
            '<a href="#">🧰 Training tool of the week</a><a href="#">✉️ Contact IBA Education</a></div>')


def dates_cards(title=True):
    """Flavor 1: the ChatGPT concept, pared down."""
    web = "".join(f'<div class="wb"><span class="d">{d} {dt}</span><b>{t}</b>{lnk("Register")}</div>'
                  for d, dt, t in WEBINARS)
    ev = "".join(f'<div class="evr"><span class="d">{dt}</span><div><b>{t}</b><span class="fine">📍 {p}</span></div>'
                 f'{lnk("Details")}</div>' for dt, t, p, f in EVENTS if f)
    return ((sec("🗓️", "Dates and deadlines", "Webinars, events and to-dos, all in one place.") if title else "") +
            '<div class="pad">' + deadlines() +
            f'<p class="shelf">💻 Upcoming webinars <span class="count">all 7</span></p><div class="wgrid">{web}</div>'
            f'<p class="shelf">✨ Featured events</p>{ev}<p>{lnk("See all upcoming events")}</p>{resources()}</div>')


def dates_calendar(title=True):
    """Flavor 2: grouped by day with date chips."""
    days = {}
    for d, dt, t in WEBINARS:
        days.setdefault((d, dt), []).append(t)
    rows = ""
    for (d, dt), ts in days.items():
        items = "".join(f'<li>{t} <a class="lnk" href="#">Register →</a></li>' for t in ts)
        rows += (f'<div class="cal"><div class="chip"><span>{d}</span><b>{dt.split()[1]}</b><span>Dec.</span></div>'
                 f'<ul>{items}</ul></div>')
    ev = "".join(f'<li><b>{dt}</b> · {t}, {p} <a class="lnk" href="#">Details →</a></li>'
                 for dt, t, p, f in EVENTS[:3])
    return ((sec("🗓️", "On the calendar", "Every IBA webinar, plus what’s coming up.") if title else "") +
            '<div class="pad">' + deadlines() +
            f'<div class="card sky flat"><p class="shelf top0">🎓 Credit Hours: webinars next week</p>{rows}</div>'
            f'<p class="shelf">🏫 Seminars and conferences</p><ul class="evl">{ev}</ul>'
            f'<p>{lnk("See all upcoming events")}</p>{resources()}</div>')


def dates_compact(title=True):
    """Flavor 3: one tight list, the fewest pixels."""
    web = "".join(f'<tr><td class="d">{d} {dt}</td><td><a href="#">{t}</a></td></tr>' for d, dt, t in WEBINARS)
    ev = "".join(f'<tr><td class="d">{dt}</td><td><a href="#">{t}</a> <span class="fine">{p}</span></td></tr>'
                 for dt, t, p, f in EVENTS)
    return ((sec("🗓️", "Dates and deadlines") if title else "") +
            f'<div class="pad">{deadlines()}<p class="shelf">💻 Webinars</p>'
            f'<table class="tbl">{web}</table><p class="shelf">🏫 Events</p><table class="tbl">{ev}</table>'
            f'{resources()}</div>')


# ---------------------------------------------------------------- previews
def toc_plain():
    items = [("🏛️", "1 big thing", "Who’ll steer bank bills in 2027"),
             ("⚡", "Banking briefs", "Farm bill deal, CAMELS changes, public funds, land values, ABA’s ag hire"),
             ("🌽", "Across Iowa", "A $50,000 park gift and five people moves"),
             ("⭐", "Spotlight", "Nicole Wittrock, Westside State Bank"),
             ("🗓️", "Dates", "7 webinars next week and 3 events to plan for")]
    li = "".join(f'<li><span>{e}</span><span><b>{a}:</b> {b}</span></li>' for e, a, b in items)
    return f'<div class="card toc"><p class="shelf top0">📬 What’s in this edition</p><ul>{li}</ul></div>'


def toc_teasers():
    rows = [(TOP["emoji"], TOP["hed"], TOP["teaser"], "1 big thing")]
    rows += [(n["emoji"], n["hed"], n["teaser"], "Banking briefs") for n in NEWS[:3]]
    rows += [("❤️", "A $50,000 goal for Polk City", "Home State Bank names a new soccer complex.", "Across Iowa"),
             ("⭐", "Nicole Wittrock welcomes the growing pains", "Her best career advice, and a fun fact.", "Spotlight"),
             ("🎓", "7 webinars next week", "HMDA, CECL, SARs and more. Every one is listed.", "Dates")]
    li = "".join(f'<li><span class="em-o">{e}</span><div><b>{h}</b><span>{t}</span>'
                 f'<span class="where">↓ {w}</span></div></li>' for e, h, t, w in rows)
    return (f'<div class="card teasers"><p class="shelf top0">📬 What’s in this edition</p><ul>{li}</ul>'
            f'<p class="fine">Scroll for the full story on each.</p></div>')


def sixty():
    items = [TOP] + NEWS
    li = "".join(f'<li><b>{n["emoji"]}</b> {n["one"]}</li>' for n in items)
    return (f'<div class="card navy"><p class="shelf top0">⏱️ The 60-second version</p><ul>{li}</ul>'
            f'<p class="fine">Only have a minute? You’re caught up. Details below.</p></div>')


def glance():
    return ('<div class="card glance"><p class="shelf top0">✅ Your week at a glance</p><div class="g3">'
            '<div><b>2</b><span>to-dos</span><a class="lnk" href="#">Farm bill, Mid-Winter</a></div>'
            '<div><b>7</b><span>webinars next week</span><a class="lnk" href="#">HMDA, CECL, SARs</a></div>'
            '<div><b>1</b><span>big story</span><a class="lnk" href="#">New Commerce chairs</a></div>'
            '</div></div>')


def quick_hits():
    li = "".join(f'<li>{tag(n["tag"])}<br><b>{n["emoji"]} {n["hed"]}.</b> {n["why"].split(". ")[0]}. '
                 f'{lnk(n["cta"])}</li>' for n in NEWS)
    return sec("⚡", "Quick hits", "One line each. Click what you need.") + f'<ul class="hits">{li}</ul>'


def community_compact():
    pp = "".join(f"<li><span>{e}</span><span>{t}</span></li>" for e, t in PP[:3])
    return (sec("🌽", "Across Iowa") +
            f'<ul class="hits"><li><b>❤️ Home State Bank</b> gave $50,000 to Polk City’s new park and named its soccer '
            f'complex. {lnk("See the photo")}</li><li><b>🖼️ Gov. Reynolds’ portrait</b> was unveiled at the Capitol, '
            f'with the IBA as a lead donor. {lnk("Read more")}</li></ul>'
            f'<div class="st"><p class="kick">🤝 People and Places</p><ul class="pp">{pp}</ul>'
            f'<p>{lnk("All 5 moves this week")}</p></div>')


# ---------------------------------------------------------------- variants
A_ADS = [ad("ad-shazam.jpg", "SHAZAM"), ad("ad-bok.jpg", "BOK Financial"),
         ad("ad-bankchain.jpg", "Bankchain Alliance"), ad("ad-printshop.jpg", "the IBA print shop")]

VARIANTS = [
    {
        "id": "stories-first", "name": "A. Stories first",
        "pitch": "Open with the news itself. No preview, the 1 big thing starts on the first screen.",
        "parts": [("mast", mast()), ("top", top_story()), ("ad", A_ADS[0]), ("news", news_block()),
                  ("ad", A_ADS[1]), ("community", community()), ("spot", spotlight()),
                  ("dates", dates_cards()), ("ad", A_ADS[2]), ("closer", photo_week() + signoff())],
        "good": ["The most important story is visible without scrolling, which helps it earn the top click.",
                 "Simplest to build and edit each week. No summary to keep in sync with the stories.",
                 "Policy and industry news sit together in one stretch, with small tags."],
        "watch": ["Readers can’t see what’s further down, so Spotlight and Dates may get fewer clicks.",
                  "Webinars sit low. Watch their clicks closely in the first month."],
        "best": "Weeks with one clearly dominant story.",
    },
    {
        "id": "preview-first", "name": "B. Preview first",
        "pitch": "A short “What’s in this edition” list of teasers, then the full stories below.",
        "parts": [("mast", mast()), ("preview", toc_teasers()), ("top", top_story()), ("ad", A_ADS[0]),
                  ("news", news_block()), ("ad", A_ADS[1]), ("community", community()), ("spot", spotlight()),
                  ("dates", dates_cards()), ("ad", A_ADS[2]), ("closer", photo_week() + signoff())],
        "good": ["Readers see the whole issue in 10 seconds and choose. This matches the “In this issue” decision.",
                 "Spotlight and webinars get a mention on the first screen, which should lift their clicks.",
                 "Each teaser says where it is (↓ Banking briefs), so it works without jump links."],
        "watch": ["The teaser list is more writing every week. Cap it at 7 lines.",
                  "The 1 big thing moves down by about one phone screen."],
        "best": "Most weeks. This is my pick as the default.",
    },
    {
        "id": "sixty-seconds", "name": "C. 60-second version",
        "pitch": "Every story as one sentence at the top, then “Go deeper” with full write-ups.",
        "parts": [("mast", mast("1-minute or 4-minute read", hello=False)), ("preview", sixty()),
                  ("top", top_story(label="Go deeper: 1 big thing")), ("ad", A_ADS[0]),
                  ("news", news_block("Go deeper: banking briefs", "")), ("ad", A_ADS[1]),
                  ("community", community()), ("spot", spotlight()), ("dates", dates_compact()),
                  ("closer", photo_week() + signoff())],
        "good": ["Readers who stop after the box still got the news, the Axios “Smart Brevity count” idea.",
                 "Great on phones and for bankers who skim on the way to a meeting."],
        "watch": ["Readers may feel caught up and not click. Expect fewer news clicks, more trust.",
                  "Each story is written twice: one sentence and full."],
        "best": "Testing whether brevity builds habit, or very busy news weeks.",
    },
    {
        "id": "quick-hits", "name": "D. Quick hits",
        "pitch": "The shortest issue. One full story, then every other item in one line with a link.",
        "parts": [("mast", mast("2-minute read")), ("preview", toc_plain()), ("top", top_story(compact=True)),
                  ("ad", A_ADS[0]), ("news", quick_hits()), ("community", community_compact()),
                  ("spot", spotlight()), ("dates", dates_cards()), ("ad", A_ADS[1]),
                  ("closer", photo_week() + signoff())],
        "good": ["Hits the 900-word target with room to spare. Fastest to produce.",
                 "Every link is a click to the source, which is the success measure."],
        "watch": ["Less room for “why it matters” on secondary stories.",
                  "Fewer ad slots between sections. Sponsors may want placement guarantees."],
        "best": "Slow news weeks, holiday weeks or a test against B.",
    },
    {
        "id": "sorted-news", "name": "E. Sorted news desk",
        "pitch": "One news section with three shelves: policy and regulation, IBA at work, industry and economy.",
        "parts": [("mast", mast()), ("preview", toc_plain()), ("top", top_story()), ("ad", A_ADS[0]),
                  ("news", news_sorted()), ("ad", A_ADS[1]), ("community", community()), ("spot", spotlight()),
                  ("dates", dates_calendar()), ("ad", A_ADS[2]), ("closer", photo_week() + signoff())],
        "good": ["Keeps all the news together, as you wanted, while still showing the type of each item.",
                 "Compliance readers can jump straight to policy, lenders to industry."],
        "watch": ["Shelves can force a weaker story above a stronger one. Thin weeks leave a shelf with one item.",
                  "Shelf labels add length. Tags (option A) do the same job in less space."],
        "best": "Weeks with six or more news items.",
    },
    {
        "id": "action-first", "name": "F. Action first",
        "pitch": "Open with what readers need to do this week, then the news.",
        "parts": [("mast", mast()), ("preview", glance()), ("top", top_story()), ("ad", A_ADS[0]),
                  ("news", news_block()), ("dates", dates_calendar()), ("ad", A_ADS[1]),
                  ("community", community()), ("spot", spotlight()), ("closer", photo_week() + signoff())],
        "good": ["Puts registrations, the revenue driver, near the top, where clicks are highest.",
                 "Dates sit right after the news, so the issue still ends on the lighter member stories."],
        "watch": ["It can feel like a sales email if the to-do box runs long. Keep it to 3 tiles.",
                  "Member stories drop lower, which may hurt the popular People and Places."],
        "best": "Weeks with a big registration push or an Education deadline.",
    },
]

# ---------------------------------------------------------------- no-preview family (G-J)
BRIEF = [
    ("House and Senate ag leaders reached a bipartisan deal on a five-year farm bill, the first full one since "
     "2018. It would raise guaranteed farm ownership loans to $3.5 million and operating loans to $3 million, "
     "giving ag lenders room to serve larger operations. Congress wants it done by year-end.",
     ["See what’s in the deal", "Urge Congress to pass it"]),
    ("Federal regulators finalized CAMELS changes that weigh real risks to a bank’s financial condition over its "
     "policies, procedures and documentation. The OCC plans its own proposal soon.",
     ["See the final CAMELS changes"]),
    ("Two public investment trusts grew to $2.68 billion in fiscal 2026, but just 4.4% sits with Iowa-based "
     "institutions, according to a Common Sense Institute report cited by IBA President and CEO Adam Gregg. "
     "Expect public deposits to come up in the 2027 session.",
     ["Read Gregg’s case for local deposits"]),
    ("Iowa State University’s 2026 survey puts the average acre at $11,912, up 3.1%. After inflation, values "
     "fell 0.9% as higher rates, input costs and lower crop prices weighed on the market.",
     ["Explore the county-by-county values"]),
    ("The ABA named Lilia Horder senior vice president for agricultural and rural banking. The USDA veteran will "
     "lead ABA’s ag advocacy and its Agricultural and Rural Bankers Committee.",
     ["Meet ABA’s new ag lead"]),
]
WHY_SPLIT = [  # (what happened, why it matters) for the labeled style
    ("A bipartisan five-year farm bill deal would raise guaranteed farm ownership loans to $3.5 million and "
     "operating loans to $3 million.", "More room for ag lenders to serve larger operations, if Congress passes it by year-end."),
    ("Regulators finalized CAMELS changes that weigh financial risk over policies and paperwork.",
     "Ratings should track what can actually hurt your bank. The OCC has its own proposal coming."),
    ("Public investment trusts hit $2.68 billion, but just 4.4% sits with Iowa institutions, Adam Gregg writes.",
     "Local public deposits fund local loans, and it’s a likely 2027 legislative issue."),
    ("ISU puts Iowa farmland at $11,912 an acre, up 3.1%, but down 0.9% after inflation.",
     "Watch collateral values in your ag book."),
    ("The ABA named USDA veteran Lilia Horder its SVP for agricultural and rural banking.",
     "A direct line to ABA advocacy for Iowa ag lenders."),
]


def links(ls):
    return " &nbsp; ".join(lnk(l) for l in ls)


def briefs_prose():
    out = sec("⚡", "Banking briefs")
    for n, (txt, ls) in zip(NEWS, BRIEF):
        out += f'<div class="st"><h3>{n["emoji"]} {n["hed"]}</h3><p>{txt}</p><p>{links(ls)}</p></div>'
    return out


def briefs_labeled():
    out = sec("⚡", "Banking briefs", "Policy, regulation and industry news, most urgent first.")
    for n, (what, why), (_, ls) in zip(NEWS, WHY_SPLIT, BRIEF):
        out += (f'<div class="st">{tag(n["tag"])}<h3>{n["emoji"]} {n["hed"]}</h3><p>{what} '
                f'<b class="lab">Why it matters:</b> {why}</p><p>{links(ls)}</p></div>')
    return out


def briefs_numbered():
    out = sec("⚡", "Banking briefs", "Five things Iowa bankers should know this week.")
    for i, (n, (txt, ls)) in enumerate(zip(NEWS, BRIEF), 1):
        out += (f'<div class="st num"><span class="n">{i}</span><div><h3>{n["hed"]}</h3><p>{txt}</p>'
                f'<p>{links(ls)}</p></div></div>')
    return out


def briefs_cards():
    out = sec("⚡", "Banking briefs")
    for n, (txt, ls) in zip(NEWS, BRIEF):
        pills = "".join(f'<a class="pill" href="#">{l} →</a>' for l in ls)
        out += (f'<div class="card bc">{tag(n["tag"])}<h3>{n["emoji"]} {n["hed"]}</h3><p>{txt}</p>'
                f'<div class="pills">{pills}</div></div>')
    return out


def mast_bare(teeup):
    return (f'<div class="mast"><div class="word">Bank Note<span>.</span></div>'
            f'<div class="meta">{DATE} · Iowa Bankers Association</div>{teeup}{AUDIO}</div>')


TEE_LINE = '<p class="teeup">⏱️ <b>4-minute read.</b> 1 big story, 5 briefs and 7 webinars to register for.</p>'
TEE_HELLO = ('<p class="hello">👋 Good morning. The 2027 session is a month out, and we now know who’s holding the '
             'gavels. Plus: a farm bill deal and CAMELS changes.</p>'
             '<p class="teeup soft">📏 Today’s Bank Note: about 900 words, a 4-minute read.</p>')
TEE_NOTE = ('<div class="note"><p>✍️ <b>From the editor:</b> Short one this week, about 4 minutes. The Capitol '
            'is filling its committee chairs, and two of them will shape every bank bill in 2027. Start there.</p>'
            '<p class="fine">— The Bank Note team</p></div>')
TEE_STATS = ('<div class="stats"><div><b>4</b><span>min read</span></div><div><b>5</b><span>briefs</span></div>'
             '<div><b>7</b><span>webinars</span></div><div><b>2</b><span>deadlines</span></div></div>')


def no_toc(teeup, briefs, closer_extra=""):
    return [("mast", mast_bare(teeup)), ("top", top_story()), ("ad", A_ADS[0]), ("news", briefs),
            ("ad", A_ADS[1]), ("community", community()), ("spot", spotlight()), ("dates", dates_compact()),
            ("ad", A_ADS[2]), ("closer", photo_week() + signoff())]


VARIANTS += [
    {"id": "straight", "name": "G. Straight to it", "family": "No preview",
     "pitch": "A one-line tee-up, then the 1 big thing. Briefs are 2-3 sentences of plain prose with specific links.",
     "parts": no_toc(TEE_LINE, briefs_prose()),
     "good": ["The top story is on the first screen, right under one line that sets expectations.",
              "Briefs read like a person wrote them, with no labels to scan past.",
              "Every link says what you get: “See what’s in the deal,” “Explore the county-by-county values.”"],
     "watch": ["No labels means the “why it matters” has to be in the second sentence every time.",
               "Readers can’t see Spotlight or Dates until they scroll, so watch those clicks."],
     "best": "My pick in this family. Closest to Axios with the least to write."},
    {"id": "hello", "name": "H. Hello and why", "family": "No preview",
     "pitch": "A two-sentence greeting that teases the top stories, a length note, then tagged briefs with a "
              "bold “Why it matters.”",
     "parts": no_toc(TEE_HELLO, briefs_labeled()),
     "good": ["The greeting does a preview’s job in two sentences, without a list.",
              "“Why it matters” is always in the same spot, so skimmers find it.",
              "Tags show policy vs. industry without splitting the news."],
     "watch": ["The greeting needs a fresh line each week.",
               "Tags plus labels add a little visual noise."],
     "best": "Weeks with two or three stories worth teasing."},
    {"id": "editor", "name": "I. Editor’s note", "family": "No preview",
     "pitch": "A short editor’s note says how long the issue is and where to start. Briefs are numbered 1 to 5.",
     "parts": no_toc(TEE_NOTE, briefs_numbered()),
     "good": ["Feels personal, and tells readers what matters most this week.",
              "Numbers make the briefs feel finite: five things, done."],
     "watch": ["A note that runs long becomes the old feature intro. Keep it to 2 sentences.",
               "Numbering means the order is the ranking, so be deliberate."],
     "best": "Weeks where one story clearly matters most."},
    {"id": "stat-bar", "name": "J. Stat bar", "family": "No preview",
     "pitch": "A slim bar of four numbers as the tee-up. Briefs sit in light cards with link buttons.",
     "parts": no_toc(TEE_STATS, briefs_cards()),
     "good": ["Length and the webinar count are visible at a glance, which nudges Education clicks.",
              "Button-style links are easy to tap on a phone."],
     "watch": ["Cards take more vertical space than plain rows.",
               "The bar needs four honest numbers every week."],
     "best": "Phone-heavy audiences, and weeks with a big webinar slate."},
]


KIND = {  # label, colour for the hierarchy strip
    "mast": ("Masthead", "#c7cdd6"), "preview": ("Preview", "#7f8ba0"), "top": ("1 big thing", "#002e5d"),
    "news": ("News", "#0054a6"), "community": ("Across Iowa", "#2f855a"), "spot": ("Spotlight", "#b7791f"),
    "dates": ("Dates", "#5aa0e6"), "ad": ("Ad", "#e3e7ee"), "closer": ("Closer", "#c05680"),
}


def words(html):
    txt = re.sub(r"<[^>]+>", " ", html)
    return len(re.findall(r"[A-Za-z0-9’'$%.,-]+", txt))


# ---------------------------------------------------------------- page
def strip(v):
    total = sum(words(h) for k, h in v["parts"] if k != "ad")
    segs = ""
    for k, h in v["parts"]:
        w = 40 if k == "ad" else max(words(h), 25)
        lab, col = KIND[k]
        segs += f'<div class="seg k-{k}" style="flex:{w};background:{col}" title="{lab}"><span>{lab}</span></div>'
    return total, segs


# ---------------------------------------------------------------- top-slot formats (slow-week fallbacks)
def k(label, emoji="🏛️"):
    return f'<p class="kick">{emoji} 1 big thing · {label}</p>'


def nextup():
    return ('<div class="nextup"><p class="sec-mini">⚡ Banking briefs</p>'
            '<p class="ghost">🌾 Farm bill deal would double guaranteed loan limits…</p></div>')


TS_STANDARD = (f'<div class="st top">{k("Standard", "🌾")}<h3 class="big">Farm bill deal would double guaranteed '
               f'loan limits</h3><p><b class="lab">The update:</b> House and Senate ag leaders unveiled a bipartisan '
               f'five-year farm bill, the first full one since 2018.</p><p><b class="lab">Why Iowa bankers should '
               f'care:</b> Guaranteed farm ownership loans would rise from $1.75 million to $3.5 million, and operating '
               f'loans to $3 million. That’s more room to serve larger operations.</p><p><b class="lab">Zoom in:</b> '
               f'It also allows year-round E15. Congress wants it passed by year-end.</p>'
               f'{btn("See what’s in the deal")} &nbsp; {lnk("Urge Congress to pass it")}</div>')

TS_SHORT = (f'<div class="st top">{k("Short", "⏰")}<h3 class="big">Seven webinars, one week</h3>'
            f'<p>Next week’s slate covers HMDA, CECL validation, SAR narratives and year-end deposits. Every one is '
            f'listed in Dates and deadlines below.</p>{lnk("Jump to the full webinar list")}</div>')

TS_NUMBER = (f'<div class="st top">{k("The big number", "📊")}<div class="bn"><div class="bignum">4.4%</div>'
             f'<p class="bnlab">of $2.68 billion in Iowa public investment trust funds sits with Iowa-based '
             f'financial institutions.</p></div><p><b class="lab">Why it matters:</b> Public deposits held locally '
             f'fund local loans. That share fell in fiscal 2026 even as the trusts grew, according to a Common Sense '
             f'Institute report.</p><p><b class="lab">What’s next:</b> Expect public deposits to come up in the 2027 '
             f'session.</p>{btn("Read Gregg’s case for local deposits")}</div>')

nums = [("56-44", "Republican House majority"), ("32-18", "Republican Senate majority"),
        ("Jan. 11", "Session opens"), ("2", "Committees with new chairs that handle bank bills")]
TS_BYNUM = (f'<div class="st top">{k("By the numbers", "🔢")}<h3 class="big">The 2027 session, by the numbers</h3>'
            f'<div class="ngrid">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in nums) +
            f'</div><p><b class="lab">Why it matters:</b> Republicans control both chambers, but Gov.-elect Rob Sand’s '
            f'veto ends the trifecta. Committee chairs will decide which bank bills move.</p>'
            f'{btn("See every chair and leader")}</div>')

TS_QUOTE = (f'<div class="st top">{k("Quote of the week", "💬")}<blockquote class="qw">“Committee chairs decide '
            f'which bills get a hearing. That’s why we’re meeting them now, before the session starts.”</blockquote>'
            f'<p class="who">Speaker name, title · <span class="samp">Sample quote</span></p>'
            f'<p><b class="lab">The context:</b> New chairs lead the Commerce and State Government committees in '
            f'2027, the first stops for banking and public funds bills.</p>{lnk("See every chair and leader")}</div>')

TS_EXPLAIN = (f'<div class="st top">{k("What it means for your bank", "❓")}<h3 class="big">CAMELS changes, in 3 '
              f'questions</h3><div class="qa"><p class="q">What changed?</p><p>Federal regulators finalized updates '
              f'that tie ratings more closely to a bank’s financial condition and risk profile.</p>'
              f'<p class="q">What didn’t?</p><p>The rating system keeps its existing structure.</p>'
              f'<p class="q">What should I watch?</p><p>Less weight on policies, procedures and documentation, more on '
              f'risks that could hurt safety and soundness. The OCC plans its own proposal soon.</p></div>'
              f'{btn("See the final CAMELS changes")}</div>')

TS_THREEQ = (f'<div class="st top">{k("3 questions with…", "🎤")}<div class="side"><div class="avatar">Photo</div>'
             f'<div><h3>3 questions with IBA government relations</h3><p class="fine">Staff name, title · '
             f'<span class="samp">Sample Q&amp;A</span></p></div></div><div class="qa">'
             f'<p class="q">1. What’s the first thing you do when a session opens?</p><p>Introduce ourselves to new '
             f'committee members and the staff who write the bills.</p>'
             f'<p class="q">2. What’s one issue bankers should watch?</p><p>Where public deposits are held, and how '
             f'much stays in Iowa.</p><p class="q">3. How can a banker help?</p><p>Call your legislators before '
             f'the session. A local banker’s voice carries.</p></div>{lnk("Find your legislators")}</div>')

TS_DEADLINE = (f'<div class="st top">{k("Deadline spotlight", "⏰")}<div class="dlbig"><div class="cd"><b>8</b>'
               f'<span>days left</span></div><div><h3>Mid-Winter Conference early rate ends Dec. 19</h3><p class="fine">'
               f'Jan. 10-12, 2027 · Indian Wells, Calif. · <span class="samp">Sample deadline</span></p></div></div>'
               f'<p><b class="lab">Why go:</b> Three days with bank leaders from across Iowa, '
               f'with sessions built for management teams.</p>{btn("Register at the early rate")}</div>')

TS_QUIET = (f'<div class="st top"><p class="teeup">🌤️ <b>Quick one this week.</b> No single big story, so we’re '
            f'going straight to the briefs. About a 2-minute read.</p></div>')

TOPSLOTS = [
    ("Full", "Real news or a ready feature. Photo, Zoom in, By the numbers.", "1 to 2 hours",
     "Title, image, text with bold lead-ins, button", top_story(label="1 big thing · Full")),
    ("Standard: a promoted brief", "Most weeks. Take the strongest brief and give it more room.", "20 minutes",
     "Title, text with bold lead-ins, button", TS_STANDARD),
    ("Short", "Quiet weeks with one clear thing to say.", "5 minutes", "Title, 2-line text, link", TS_SHORT),
    ("📊 The big number", "A stat that stops the scroll: SBOI, land values, deposit data.", "15 minutes",
     "Big text (64px, IBA blue) or a number image, then text", TS_NUMBER),
    ("🔢 By the numbers", "A story told in 3 to 4 figures.", "15 minutes",
     "Two-column text blocks for the figures, then text", TS_BYNUM),
    ("💬 Quote of the week", "A regulator, lawmaker or IBA leader said something bankers should hear.",
     "10 minutes", "Text block with a left border, attribution line", TS_QUOTE),
    ("❓ What it means for your bank", "A rule or trend that needs a plain-English answer.", "30 minutes",
     "Title, Q&A as bold lines plus text, button", TS_EXPLAIN),
    ("🎤 3 questions with…", "Rotate an IBA, IBMC or IBIS staffer. Easy to collect by email.", "20 minutes",
     "Image plus text, Q&A lines, link", TS_THREEQ),
    ("⏰ Deadline spotlight", "A registration, comment period or survey that closes soon.", "10 minutes",
     "Two-column: countdown image or big text, then details and button", TS_DEADLINE),
    ("🌤️ Quiet week", "Rare. Nothing passes the talker test, so skip the slot and say so.", "1 minute",
     "One text line under the masthead; briefs start next", TS_QUIET),
]


# ---------------------------------------------------------------- dates: horizontal variations
def _head():
    return sec("🗓️", "Dates and deadlines") + f'<div class="pad">{deadlines()}'


def _wl(d, dt, t):
    return f'<a href="#">{t}</a>'


def _days():
    days = {}
    for d, dt, t in WEBINARS:
        days.setdefault((d, dt), []).append(t)
    return days


def hd_two_col():
    days = list(_days().items())
    def col(ds):
        return "".join(f'<p class="dh2">{d}, {dt}</p>' + "".join(f'<a class="wt" href="#">{t}</a>' for t in ts)
                       for (d, dt), ts in ds)
    ev = "".join(f'<li><span class="d">{dt}</span><a href="#">{t}</a></li>' for dt, t, p, f in EVENTS)
    return (_head() + f'<p class="shelf">💻 Webinars next week</p><div class="hcols"><div>{col(days[:2])}</div>'
            f'<div>{col(days[2:])}</div></div><p class="shelf">🏫 Events</p><ul class="hl ev2">{ev}</ul>'
            f'{resources()}</div>')


def hd_by_day():
    rows = "".join(f'<p class="dayrow"><b>{d}, {dt}:</b> ' + " · ".join(f'<a href="#">{t}</a>' for t in ts) + '</p>'
                   for (d, dt), ts in _days().items())
    ev = " · ".join(f'<b>{dt}</b> <a href="#">{t}</a>' for dt, t, p, f in EVENTS)
    return (_head() + f'<p class="shelf">💻 Webinars next week</p>{rows}'
            f'<p class="shelf">🏫 Coming up</p><p class="dayrow">{ev}</p>{resources()}</div>')


def hd_runin():
    web = " · ".join(f'<b>{dt}</b> <a href="#">{t}</a>' for d, dt, t in WEBINARS)
    ev = " · ".join(f'<b>{dt}</b> <a href="#">{t}</a> ({p})' for dt, t, p, f in EVENTS)
    return (_head() + f'<p class="runin"><b class="rl">💻 Webinars:</b> {web}</p>'
            f'<p class="runin"><b class="rl">🏫 Events:</b> {ev}</p>'
            f'<p class="fine">🗓️ <a href="#">Full calendar</a> · 🎓 <a href="#">Education and training</a> · '
            f'✉️ <a href="#">Contact IBA Education</a></p></div>')


def hd_week_strip():
    cols = "".join(f'<div class="dcol"><p class="dh">{d}<b>{dt.split()[1]}</b></p>' +
                   "".join(f'<a href="#">{t}</a>' for t in ts) + '</div>' for (d, dt), ts in _days().items())
    ev = "".join(f'<div class="dcol ev"><p class="dh">{dt}</p><a href="#">{t}</a><span class="fine">{p}</span></div>'
                 for dt, t, p, f in EVENTS if f)
    return (_head() + f'<p class="shelf">💻 Webinars, week of Dec. 14</p><div class="strip">{cols}</div>'
            f'<p class="shelf">🏫 Featured events</p><div class="strip s3">{ev}</div>'
            f'<p>{lnk("See all upcoming events")}</p></div>')


def hd_three_col():
    dl = "".join(f'<li>{e} <a href="#">{h}</a></li>' for e, h, s, c in DEADLINES)
    web = "".join(f'<li><span class="d">{dt}</span><a href="#">{t}</a></li>' for d, dt, t in WEBINARS)
    ev = "".join(f'<li><span class="d">{dt}</span><a href="#">{t}</a></li>' for dt, t, p, f in EVENTS)
    return (sec("🗓️", "Dates and deadlines") +
            f'<div class="pad"><div class="hcols c3"><div><p class="shelf">⏰ Deadlines</p><ul class="hl">{dl}</ul></div>'
            f'<div><p class="shelf">💻 Webinars</p><ul class="hl">{web}</ul></div>'
            f'<div><p class="shelf">🏫 Events</p><ul class="hl">{ev}</ul></div></div>{resources()}</div>')


def hd_title_date():
    web = "".join(f'<li><a href="#">{t}</a> <span class="dd">{dt}</span></li>' for d, dt, t in WEBINARS)
    ev = "".join(f'<li><a href="#">{t}</a> <span class="dd">{dt} · {p}</span></li>' for dt, t, p, f in EVENTS)
    return (_head() + f'<div class="hcols"><div><p class="shelf">💻 Webinars</p><ul class="hl tight">{web}</ul></div>'
            f'<div><p class="shelf">🏫 Events</p><ul class="hl tight">{ev}</ul></div></div>{resources()}</div>')


HDATES = [
    ("Baseline: Flavor 3 (today)", "Your current pick, stacked, for comparison.",
     "Text blocks and a table", dates_compact(), "base"),
    ("1. One line per day", "Each day’s webinars on a single line, separated by dots. Events run together below.",
     "One text block. Bold the day, link each title", hd_by_day(), ""),
    ("2. Run-in paragraph", "Every webinar in one flowing paragraph, events in another. The shortest option.",
     "One text block. Bold the dates, link each title", hd_runin(), ""),
    ("3. Week strip", "Four day columns across, like a mini calendar. Featured events in three columns below.",
     "A four-column layout (or two 2-column rows), plus a three-column layout", hd_week_strip(), ""),
    ("4. Three columns", "Deadlines, webinars and events all side by side. Everything at a glance on desktop.",
     "One three-column layout, a text block in each", hd_three_col(), ""),
    ("5. Title first, date after", "Webinars and events side by side, title first with a small date after. About the "
     "same height as Flavor 3, so pick it for the look, not the space.", "One two-column layout, a text block in each", hd_title_date(), ""),
]


def hdates_pane():
    tiles = "".join(
        f'<div class="fl" data-base="{b}"><h3>{t}</h3><p>{w}<br><b>In Constant Contact:</b> {cc}</p>'
        f'<p class="hmeas"></p><div class="frame"><div class="em">{h}</div></div></div>'
        for t, w, cc, h, b in HDATES)
    return (f'<section class="pane" id="p-hdates" hidden><div class="intro"><h2>Dates and deadlines, laid out '
            f'flatter</h2><p>Five ways to keep Flavor 3’s plain, linked text while using the width instead of '
            f'stacking. Every webinar still has its own link. Heights below are measured live at the current preview '
            f'width. Constant Contact stacks columns on phones, so the savings show up mostly on desktop. The '
            f'one-line options (1 and 2) save space on phones too.</p></div><div class="flavors">{tiles}</div></section>')


def topslot_pane():
    tiles = "".join(
        f'<div class="fl"><h3>{t}</h3><p><b>Use when:</b> {w}<br><b>Time to make:</b> {tm}<br>'
        f'<b>In Constant Contact:</b> {cc}</p><div class="frame"><div class="em">{h}{nextup()}</div></div></div>'
        for t, w, tm, cc, h in TOPSLOTS)
    return (f'<section class="pane" id="p-topslot" hidden><div class="intro"><h2>The 1 big thing, 10 ways</h2>'
            f'<p>Same slot every week, different size and format. Promote a brief most weeks, reach for a fallback '
            f'format on slow ones, and never write something just to fill the space. Each tile shows the slot and '
            f'where Banking briefs pick up.</p></div><div class="flavors">{tiles}</div></section>')


def build():
    tabs, panes, strips = "", "", ""
    for v in VARIANTS:
        total, segs = strip(v)
        v["words"] = total
        mins = max(1, round(total / 230))
        tabs += f'<a class="tab" href="#{v["id"]}" data-id="{v["id"]}">{v["name"]}</a>'
        strips += (f'<a class="col" href="#{v["id"]}"><b>{v["name"]}</b><div class="bar">{segs}</div>'
                   f'<span class="wc">{total:,} words · about {mins} min</span></a>')
        good = "".join(f"<li>{g}</li>" for g in v["good"])
        watch = "".join(f"<li>{g}</li>" for g in v["watch"])
        email = "".join(h for k, h in v["parts"])
        panes += (f'<section class="pane" id="p-{v["id"]}" hidden><div class="work">'
                  f'<div class="frame"><div class="em">{email}</div></div>'
                  f'<aside class="notes"><h2>{v["name"]}</h2><p class="pitch">{v["pitch"]}</p>'
                  f'<div class="bar small">{segs}</div>'
                  f'<p class="stat"><b>{total:,}</b> words of reading · about {mins} min</p>'
                  f'<h3>Why it works</h3><ul>{good}</ul><h3>Watch out for</h3><ul>{watch}</ul>'
                  f'<h3>Best for</h3><p>{v["best"]}</p></aside></div></section>')

    flavors = [("Flavor 1: Cards", "Your ChatGPT concept, pared down. Deadlines as two cards, every webinar in a "
                "two-column grid, three featured events, then quick links.", dates_cards()),
               ("Flavor 2: Calendar", "Webinars grouped by day with date chips, inside the Credit Hours panel. "
                "Easiest to scan for “what’s on Tuesday.”", dates_calendar()),
               ("Flavor 3: Compact list", "Flavor 1’s deadline cards on top, then plain linked rows for every webinar and all five events. "
                "Pairs with the shorter layouts (C and D).", dates_compact())]
    fl = "".join(f'<div class="fl"><h3>{a}</h3><p>{b}</p><div class="frame"><div class="em">{c}</div></div></div>'
                 for a, b, c in flavors)
    panes += (f'<section class="pane" id="p-dates" hidden><div class="intro"><h2>Dates and deadlines, three ways</h2>'
              f'<p>Every webinar keeps its own link in all three, per Education. Events are curated to three, '
              f'with a link to the full calendar. Swap any flavor into any layout.</p></div>'
              f'<div class="flavors">{fl}</div></section>')
    tabs += '<a class="tab" href="#dates" data-id="dates">Dates section ×3</a>'
    panes += hdates_pane()
    tabs += '<a class="tab" href="#hdates" data-id="hdates">Dates, flatter ×5</a>'
    panes += topslot_pane()
    tabs += '<a class="tab" href="#topslot" data-id="topslot">1 big thing ×10</a>'

    legend = "".join(f'<span><i style="background:{c}"></i>{l}</span>' for k, (l, c) in KIND.items())
    overview = f"""
<section class="pane" id="p-compare" hidden>
 <div class="ovw">
  <div class="rec">
   <h2>My pick: B, preview first, with a single tagged news section</h2>
   <p>The preview lets bankers choose in 10 seconds, and it puts Spotlight and the webinars on the first screen
   without moving them up. Keep all the news, policy and industry alike, in one <b>Banking briefs</b> stretch
   ordered by urgency, with a small tag on each item. Use the shelves (E) only when you have six or more items.</p>
   <p><b>Your question, answered:</b> yes, lump the news together. Readers sort by “does this affect my bank,”
   not by “policy vs. industry.” Tags keep the type visible without adding headers. IBA items with a news hook
   (the public funds column) go in the news. Ceremonial IBA items (the portrait) go to Across Iowa.</p>
   <p><b>No-preview family (G-J):</b> if you’d rather skip the table of contents, go with <b>G, Straight to it</b>. One line sets the length, the top story starts on the first screen, and every brief is 2-3 sentences with a link that says exactly what you’ll get.</p>
   <p><b>The arc:</b> each layout runs from serious news to lighter member stories and ends on the Photo of the
   week, so no issue ends dark.</p>
  </div>
  <div class="cmp">
   <h3>Each layout, top to bottom. Block height is reading length.</h3>
   <div class="legend">{legend}</div>
   <div class="cols">{strips}</div>
  </div>
 </div>
</section>"""
    tabs = '<a class="tab" href="#compare" data-id="compare">Compare all</a>' + tabs
    return PAGE.replace("{{TABS}}", tabs).replace("{{PANES}}", overview + panes)


PAGE = """<title>Bank Note layout options</title>
<meta name="claude:search" content="A gallery of six newsletter layout mockups for a weekly bank association email, built from one real week of content. Tabs switch between layouts such as stories first, preview first and quick hits, each shown as an email beside notes on pros and cons. A compare view draws every layout as a stacked bar of its sections, and a separate tab shows three versions of an events and deadlines section.">
<meta name="claude:viewport-fit-sides" content="cover">
<style>
/* VOICE work: a design review of email layouts for a marketing team
   IDEA a proof wall: each layout pinned as a real email beside the editor's notes
   PICTURE the hierarchy strips, each layout drawn as a column of its sections sized by length
   COLOUR white ground, ink, IBA blue #0054a6 leading, navy and gold supporting
   TYPE system sans throughout, matching the email itself
   LAYOUT tabs across the top; email 600px left, sticky notes right; stacks under 900px */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0f1520);--ink:light-dark(#111827,#e8edf4);--soft:light-dark(#5b6577,#9aa6b8);--line:light-dark(#e3e7ee,#263244);--panel:light-dark(#f4f7fb,#172131);--blue:light-dark(#0054a6,#6aa9ec);--desk:light-dark(#eef1f5,#0a0f17)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;overflow-x:clip;margin:0}
.gut{padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
header.top{padding-block:28px 0;border-bottom:1px solid var(--line)}
header h1{font-size:clamp(30px,4vw,44px);line-height:1.05;letter-spacing:-.02em;margin:0 0 8px}
header p{margin:0 0 18px;color:var(--soft);max-width:70ch}
.tabs{display:flex;gap:6px;overflow-x:auto;padding-bottom:12px;scrollbar-width:thin}
.tab{flex:none;white-space:nowrap;text-decoration:none;color:var(--ink);border:1px solid var(--line);border-radius:999px;padding:8px 14px;font-weight:600;font-size:14px}
.tab:hover{border-color:var(--blue)}
.tab.on{background:var(--blue);border-color:var(--blue);color:#fff}
main{background:var(--desk);padding-block:28px 60px;min-height:70vh}
.work{display:grid;grid-template-columns:minmax(0,620px) minmax(0,1fr);gap:32px;align-items:start;max-width:1240px}
.notes{position:sticky;top:16px;background:var(--bg);border:1px solid var(--line);border-radius:14px;padding:22px 24px}
.notes h2{font-size:28px;line-height:1.1;letter-spacing:-.02em;margin:0 0 6px}
.notes h3{font-size:15px;margin:18px 0 6px}
.notes ul{margin:0;padding-left:18px}.notes li{margin-bottom:6px}
.pitch{font-size:17px;margin:0 0 14px}
.stat{color:var(--soft);font-size:14px;margin:8px 0 0}
.stat b{color:var(--ink);font-size:20px}
.bar{display:flex;flex-direction:column;height:420px;gap:2px;border-radius:8px;overflow:hidden}
.bar.small{flex-direction:row;height:22px}
.bar.small .seg span{display:none}
.seg{display:flex;align-items:center;justify-content:center;min-height:3px}
.seg span{font-size:13px;color:#fff;font-weight:600;white-space:nowrap;overflow:hidden}
.k-ad span,.k-mast span{color:#5b6577}
.k-ad{background-image:repeating-linear-gradient(45deg,transparent 0 6px,rgba(0,0,0,.06) 6px 12px)}
.ovw{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:32px;max-width:1240px}
.rec{background:var(--bg);border-radius:14px;padding:24px;border:1px solid var(--line);align-self:start}
.rec h2{font-size:26px;line-height:1.15;letter-spacing:-.02em;margin:0 0 12px}
.cmp h3{margin:0 0 8px;font-size:17px}
.legend{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13px;color:var(--soft);margin-bottom:14px}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(104px,1fr));gap:12px}
.col{text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:8px}
.col b{font-size:14px;line-height:1.25;min-height:2.5em}
.col:hover .bar{outline:2px solid var(--blue);outline-offset:2px}
.wc{font-size:13px;color:var(--soft)}
.intro{max-width:760px;margin-bottom:22px}.intro h2{font-size:30px;letter-spacing:-.02em;line-height:1.1;margin:0 0 8px}
.flavors{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;max-width:1500px;align-items:start}
.fl h3{margin:0 0 4px;font-size:18px}.fl>p{margin:0 0 12px;color:var(--soft);font-size:15px}
@media(max-width:1180px){.flavors{grid-template-columns:minmax(0,1fr)}.fl .frame{max-width:620px}}
@media(max-width:980px){.ovw{grid-template-columns:minmax(0,1fr)}}
@media(max-width:900px){.work{grid-template-columns:minmax(0,1fr)}.notes{position:static;order:-1}}
@media(max-width:600px){.cols{grid-template-columns:repeat(3,minmax(0,1fr))}.bar{height:340px}}

/* ---------- the email ---------- */
.frame{container:email/inline-size;max-width:620px;box-shadow:0 1px 0 var(--line),0 0 0 1px var(--line);border-radius:12px;overflow:hidden}
.em{background:#fff;color:#273142;font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color-scheme:light}
.em img{display:block;width:100%;height:auto;border-radius:10px}
.em p{margin:0 0 12px}
.em ul{margin:0 0 12px;padding-left:20px}
.em h3{color:#111827;font-size:19px;line-height:1.3;margin:6px 0 8px;letter-spacing:-.01em}
.em h3.big{font-size:26px;line-height:1.2;letter-spacing:-.02em}
.em b,.em .lab{color:#111827}
.em a{color:#0054a6}
.mast{padding:26px 28px 6px}
.word{font-size:36px;font-weight:800;color:#111827;letter-spacing:-.03em;line-height:1}
.word span{color:#0054a6}
.meta{font-size:13px;color:#5b6577;margin:8px 0 14px;padding-bottom:14px;border-bottom:1px solid #e3e7ee}
.hello{font-size:17px}
.sec{padding:26px 28px 4px}
.sec h2{font-size:23px;line-height:1.2;color:#111827;margin:0;letter-spacing:-.02em}
.sub{color:#5b6577;font-size:14px;margin:4px 0 0!important}
.st{padding:16px 28px 14px;border-bottom:1px solid #e3e7ee}
.st.top{border:0;padding-top:20px}
.kick{font-weight:700;color:#0054a6;font-size:14px;margin:0 0 4px!important}
.hero{margin:6px 0 14px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:4px 0 14px}
.two.tight{gap:8px}
.side{display:grid;grid-template-columns:96px minmax(0,1fr);gap:16px;align-items:start}
.side.wide{grid-template-columns:180px minmax(0,1fr)}
.round{border-radius:50%!important}
.tag{display:inline-block;font-size:12px;font-weight:700;padding:2px 9px;border-radius:999px;line-height:1.6}
.lnk{font-weight:700;text-decoration:none;white-space:nowrap}
.btn{display:inline-block;background:#0054a6;color:#fff!important;border-radius:999px;padding:10px 18px;font-weight:700;font-size:15px;text-decoration:none;margin:4px 0 6px}
.btn.gold{background:#b7791f}
.ad{padding:18px 28px;text-align:center;background:#f7f8fa}
.ad small{display:block;font-size:12px;color:#5b6577;margin-bottom:6px}
.ad img{max-width:540px;margin:0 auto;border-radius:6px}
.card{margin:14px 28px;background:#f4f7fb;border-radius:14px;padding:18px 20px}
.card.cream{background:#fff8eb}
.card.sky{background:#e6f0fb}
.card.flat{margin:10px 0}
.card.navy{background:#002e5d;color:#e8eef6}
.card.navy b,.card.navy .shelf{color:#fff}
.card.navy .fine{color:#b8c7da}
.card.navy li{margin-bottom:8px}
.shelf{font-weight:800;color:#111827;font-size:16px;margin:20px 0 8px!important;padding:0 28px}
.pad .shelf,.card .shelf{padding:0}
.shelf.top0{margin-top:0!important}
.count{font-size:12px;background:#0054a6;color:#fff;border-radius:999px;padding:2px 8px;margin-left:6px;vertical-align:2px}
.fine{font-size:14px;color:#5b6577}
.quote{font-size:19px;line-height:1.4;color:#111827;font-weight:600;margin:12px 0!important}
.pp{list-style:none;padding:0!important}
.pp li{display:grid;grid-template-columns:26px minmax(0,1fr);margin-bottom:8px}
.toc ul,.teasers ul{list-style:none;padding:0;margin:0}
.toc li{display:grid;grid-template-columns:28px minmax(0,1fr);margin-bottom:6px}
.teasers li{display:grid;grid-template-columns:30px minmax(0,1fr);padding:9px 0;border-top:1px solid #dfe6f0}
.teasers li:first-child{border-top:0}
.teasers li b{display:block;line-height:1.3}
.teasers li span{display:block;font-size:15px}
.teasers .where{font-size:13px;color:#0054a6;font-weight:600}
.em-o{font-style:normal}
.assoc{display:grid;grid-template-columns:88px minmax(0,1fr);gap:14px;align-items:center;background:#fff;border:1px solid #eadfc8;border-radius:10px;padding:12px;margin:14px 0 10px;font-size:14px}
.logo{border:1.5px dashed #b7791f;border-radius:8px;font-size:11px;font-weight:800;line-height:1.2;text-align:center;padding:10px 4px;color:#8a5a12}
.sign{padding:22px 28px 26px;background:#f4f7fb;margin-top:16px}
.pad{padding:0 28px 10px}
.dl{background:#fff8eb;border-radius:12px;padding:12px 14px;display:flex;flex-direction:column;gap:2px}
.dl span{font-size:14px;color:#5b6577}
.wgrid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.wb{background:#e6f0fb;border-radius:12px;padding:10px 12px;display:flex;flex-direction:column;gap:2px;font-size:15px;line-height:1.3}
.wb .lnk{font-size:14px;margin-top:4px}
.d{font-size:12px;font-weight:700;color:#0054a6;white-space:nowrap}
.evr{display:grid;grid-template-columns:76px minmax(0,1fr) auto;gap:10px;align-items:start;padding:10px 0;border-top:1px solid #e3e7ee;font-size:15px}
.evr div{display:flex;flex-direction:column}
.links{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 8px}
.links a{background:#f4f7fb;border-radius:999px;padding:7px 12px;font-size:14px;font-weight:600;text-decoration:none}
.cal{display:grid;grid-template-columns:54px minmax(0,1fr);gap:12px;padding:8px 0;border-top:1px solid #cfe0f3}
.cal ul{list-style:none;padding:0;margin:0;font-size:15px}
.cal li{margin-bottom:6px;line-height:1.35}
.chip{background:#fff;border-radius:10px;text-align:center;padding:4px 0;line-height:1.1;align-self:start}
.chip span{display:block;font-size:11px;color:#5b6577;font-weight:700}
.chip b{display:block;font-size:22px;color:#0054a6!important}
.evl{list-style:none;padding:0!important;font-size:15px}
.evl li{padding:6px 0;border-top:1px solid #e3e7ee}
.dlist{list-style:none;padding:0!important}
.dlist li{margin-bottom:6px}
.tbl{width:100%;border-collapse:collapse;font-size:15px;margin-bottom:6px}
.tbl td{padding:6px 0;border-top:1px solid #e3e7ee;vertical-align:top}
.tbl td.d{width:92px;padding-right:10px}
.tbl a{text-decoration:none;font-weight:600}
.hits{list-style:none;padding:0 28px!important}
.hits li{padding:12px 0;border-bottom:1px solid #e3e7ee}
.glance .g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.glance .g3 div{background:#fff;border-radius:12px;padding:10px 12px;display:flex;flex-direction:column}
.glance .g3 b{font-size:30px;line-height:1;color:#0054a6}
.glance .g3 span{font-size:13px;color:#5b6577;margin-bottom:4px}
.glance .lnk{white-space:normal;font-size:14px}
@container email (max-width:480px){
 .mast,.sec,.st,.ad,.pad,.sign{padding-left:18px;padding-right:18px}
 .card{margin-left:12px;margin-right:12px}
 .shelf{padding:0 18px}.hits{padding:0 18px!important}
 .two,.wgrid,.glance .g3{grid-template-columns:1fr}
 .side.wide{grid-template-columns:1fr}
 .evr{grid-template-columns:1fr auto}.evr .d{grid-column:1/-1}
 .em h3.big{font-size:23px}
}
.teeup{font-size:16px;margin:0 0 6px!important;color:#273142}
.teeup.soft{font-size:14px;color:#5b6577}
.note{background:#fff8eb;border-radius:12px;padding:14px 16px;margin:4px 0 8px}
.note p{margin:0 0 4px!important}
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border:1px solid #e3e7ee;border-radius:12px;margin:2px 0 8px}
.stats div{padding:10px 8px;text-align:center;border-left:1px solid #e3e7ee}
.stats div:first-child{border-left:0}
.stats b{display:block;font-size:24px;line-height:1.1;color:#0054a6}
.stats span{font-size:12px;color:#5b6577}
.num{display:grid;grid-template-columns:40px minmax(0,1fr);gap:8px}
.num .n{font-size:30px;font-weight:800;color:#0054a6;line-height:1.1}
.bc{margin:12px 28px}
.bc h3{margin-top:8px}
.pills{display:flex;flex-wrap:wrap;gap:8px}
.pill{background:#fff;border:1.5px solid #0054a6;border-radius:999px;padding:6px 14px;font-weight:700;font-size:14px;text-decoration:none}
@container email (max-width:480px){.bc{margin-left:12px;margin-right:12px}.num{grid-template-columns:30px minmax(0,1fr)}.num .n{font-size:24px}}
.audio{display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:14px;align-items:center;background:#eef5fc;border:1px solid #d3e3f4;border-radius:12px;padding:12px 16px;margin:10px 0 6px;text-decoration:none}
.play{width:44px;height:44px;border-radius:50%;background:#0b2d5b;color:#fff;display:flex;align-items:center;justify-content:center;font-size:16px;padding-left:3px}
.atxt b{display:block;color:#0b2d5b;font-size:16px;line-height:1.3}
.atxt span{display:block;color:#5b6577;font-size:14px;line-height:1.35}
.dur{font:600 13px/1 ui-monospace,Menlo,Consolas,monospace;color:#0b2d5b;border:1.5px solid #9cc0e6;border-radius:999px;padding:7px 11px;background:#fff}
.nextup{padding:14px 28px 18px;border-top:1px dashed #cfd6e0;opacity:.55}
.sec-mini{font-weight:800;color:#111827;margin:0 0 4px!important}
.ghost{margin:0!important;font-weight:600}
.bn{display:grid;grid-template-columns:auto minmax(0,1fr);gap:18px;align-items:center;margin:6px 0 14px}
.bignum{font-size:68px;font-weight:800;color:#0054a6;letter-spacing:-.04em;line-height:1}
.bnlab{font-size:18px;line-height:1.35;color:#111827;font-weight:600;margin:0!important}
.ngrid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:6px 0 14px}
.ngrid div{background:#f4f7fb;border-radius:12px;padding:12px 14px}
.ngrid b{display:block;font-size:30px;line-height:1.1;color:#0054a6;letter-spacing:-.02em}
.ngrid span{font-size:14px;color:#5b6577}
.qw{margin:8px 0 8px;border-left:4px solid #0054a6;padding:2px 0 2px 16px;font-size:22px;line-height:1.35;font-weight:700;color:#111827}
.who{font-size:14px;color:#5b6577}
.samp{background:#fdf1dc;color:#8a5a12;border-radius:999px;padding:1px 8px;font-size:12px;font-weight:700}
.qa .q{font-weight:800;color:#111827;margin:12px 0 2px!important}
.avatar{width:96px;height:96px;border-radius:50%;background:#e3e7ee;color:#5b6577;font-size:13px;display:flex;align-items:center;justify-content:center}
.dlbig{display:grid;grid-template-columns:96px minmax(0,1fr);gap:16px;align-items:center;margin:6px 0 12px}
.cd{background:#002e5d;color:#fff;border-radius:14px;text-align:center;padding:12px 4px}
.cd b{display:block;font-size:40px;line-height:1;color:#fff!important}
.cd span{font-size:12px}
@container email (max-width:480px){.bn{grid-template-columns:1fr}.bignum{font-size:56px}.nextup{padding-left:18px;padding-right:18px}}
.hcols{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.hcols.c3{grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.hl{list-style:none;padding:0!important;margin:0 0 6px;font-size:15px;line-height:1.35}
.hl li{padding:6px 0;border-top:1px solid #e3e7ee}
.hl .d{display:block}
.hl a{text-decoration:none;font-weight:600}
.hl.tight li{padding:5px 0}
.dd{font-size:13px;color:#5b6577;white-space:nowrap}
.dayrow{font-size:15px;line-height:1.5;margin:0 0 8px!important}
.dayrow a{font-weight:600;text-decoration:none}
.runin{font-size:15px;line-height:1.6}
.runin a{font-weight:600;text-decoration:none}
.rl{display:block;margin-bottom:2px}
.strip{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-bottom:4px}
.strip.s3{grid-template-columns:repeat(3,minmax(0,1fr))}
.dcol{border-top:3px solid #0054a6;padding-top:6px;font-size:14px;line-height:1.3;display:flex;flex-direction:column;gap:8px}
.dcol a{font-weight:600;text-decoration:none}
.dcol.ev{border-top-color:#b7791f;gap:3px}
.dh{margin:0!important;font-size:12px;font-weight:700;color:#5b6577}
.dh b{font-size:20px;color:#111827;margin-left:4px}
#p-hdates .flavors{grid-template-columns:repeat(auto-fill,minmax(min(600px,100%),1fr));max-width:1280px}
#p-hdates .fl .frame{max-width:600px}
.phone #p-hdates .fl .frame{max-width:390px}
.dh2{font-size:13px;font-weight:800;color:#0054a6;margin:8px 0 2px!important}
.wt{display:block;font-size:15px;line-height:1.35;font-weight:600;text-decoration:none;padding:3px 0}
.hl.ev2{display:grid;grid-template-columns:1fr 1fr;column-gap:20px}
@container email (max-width:480px){.hl.ev2{grid-template-columns:1fr}}
.hmeas{font-size:13px!important;font-weight:700;color:var(--blue)!important;min-height:1.4em}
@container email (max-width:480px){.hcols,.hcols.c3,.strip,.strip.s3{grid-template-columns:1fr;gap:0}}
.phone .frame{max-width:390px}
.viewbar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:0 0 14px;font-size:14px;color:var(--soft)}
.viewbar button{flex:none;font:inherit;font-weight:600;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:999px;padding:6px 12px;cursor:pointer}
.viewbar button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
</style>

<header class="top gut">
 <h1>Bank Note layout options</h1>
 <p>The Dec. 11, 2026, issue rebuilt 10 ways, plus three takes on the dates section. G through J skip the preview and go straight to the top story. Same stories in every version, so you’re only judging the order.</p>
 <nav class="tabs" id="tabs">{{TABS}}</nav>
</header>
<main class="gut" id="main">
 <div class="viewbar"><span>Preview at</span><button id="vDesk" aria-pressed="true">Desktop</button><button id="vPhone" aria-pressed="false">Phone</button><span>· Ads and the 1 big thing photo are from the real issue. Two deadlines and the audio length are sample.</span></div>
 {{PANES}}
</main>
<script>
{
 const ids=[...document.querySelectorAll('.tab')].map(t=>t.dataset.id);
 const show=()=>{
  let h=location.hash.slice(1); if(!ids.includes(h)) h='compare';
  document.querySelectorAll('.pane').forEach(p=>p.hidden=p.id!=='p-'+h);
  document.querySelectorAll('.tab').forEach(t=>t.classList.toggle('on',t.dataset.id===h));
  const on=document.querySelector('.tab.on'); if(on) on.scrollIntoView({block:'nearest',inline:'nearest'});
 };
 addEventListener('hashchange',()=>{show();window.scrollTo(0,0)}); show();
 const m=document.getElementById('main'),d=document.getElementById('vDesk'),p=document.getElementById('vPhone');
 const set=ph=>{m.classList.toggle('phone',ph);d.setAttribute('aria-pressed',!ph);p.setAttribute('aria-pressed',ph);try{localStorage.setItem('bn-view',ph?'p':'d')}catch(e){}};
 d.onclick=()=>set(false); p.onclick=()=>set(true);
 try{if(localStorage.getItem('bn-view')==='p')set(true)}catch(e){}

 const meas=()=>{const tiles=[...document.querySelectorAll('#p-hdates .fl')];if(!tiles.length)return;
  const base=tiles.find(t=>t.dataset.base==='base');const bh=base.querySelector('.em').offsetHeight;
  tiles.forEach(t=>{const h=t.querySelector('.em').offsetHeight;if(!h)return;const m=t.querySelector('.hmeas');
   const d=Math.round((1-h/bh)*100);m.textContent=t===base?h+' px tall at this width':h+' px tall · '+(d>0?d+'% shorter than':d<0?(-d)+'% taller than':'same as')+' Flavor 3';});};
 const ro=new ResizeObserver(meas);document.querySelectorAll('#p-hdates .em').forEach(e=>ro.observe(e));
 document.querySelectorAll('.em a[href="#"]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()));
}
</script>
"""

if __name__ == "__main__":
    html = build()
    (OUT / "bank-note-layout-options.html").write_text(html, encoding="utf-8")
    for v in VARIANTS:
        print(f'{v["name"]:<24} {v["words"]:>5} words')
    print(f"{len(html)/1024:.1f} KB")
