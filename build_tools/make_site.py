"""Builds every page of the site as plain HTML from content/content.json.

Run from the site folder:   python build_tools/make_site.py
Pages work with scripts turned off. assets/js/site.js only adds gentle
fades, the video section jumps, the photo viewer and the contact form email."""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "content", "content.json"), encoding="utf-8"))
P = C["player"]
SITE = "https://inkhavens.github.io/stephanie-reyes-highlights/"
FONTS = "https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600&family=Big+Shoulders+Display:wght@700;800;900&display=swap"
NAV = [("index.html", "Home"), ("profile.html", "Profile"), ("highlights.html", "Highlights"), ("gallery.html", "Gallery"),
       ("stats.html", "Stats"), ("news.html", "News"), ("cv.html", "CV"), ("contact.html", "Contact")]
e = lambda s: html.escape(str(s), quote=True)
FIRST, LAST = P["name"].split(" ", 1)
FLAGS = '<img src="assets/img/logos/flag_mx.svg" alt="Mexico" width="18" height="12"><img src="assets/img/logos/flag_us.svg" alt="USA" width="23" height="12">'
ARROW = '<svg width="16" height="10" viewBox="0 0 16 10" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M0 5h14M10 1l4 4-4 4"/></svg>'
CREDIT = C["photoCredit"]


def t(sec):
    sec = int(sec)
    return f"{sec // 60}:{sec % 60:02d}"


def page(fname, title, desc, body, base=""):
    nav = "".join(f'<a href="{h}"' + (' aria-current="page"' if h == fname else "") + f">{n}</a>" for h, n in NAV)
    full = f"{title} | {P['name']}" if title else f"{P['name']} | {P['position']}"
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{base}<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0c1220">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="profile">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}assets/img/og.jpg">
<meta property="og:url" content="{SITE}{'' if fname == 'index.html' else fname}">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.className += " js";</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html"><b>{e(P['name'])}</b><span>{e(P['position'])}</span></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <details class="menu"><summary>Menu</summary><nav aria-label="Main">{nav}</nav></details>
  </div>
</header>
<main id="main">
{body.strip()}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="cols">
      <div>
        <div class="name">{e(P['name'])}</div>
        <p>{e(P['position'])}, {e(P['club'])}.</p>
      </div>
      <div>
        <h4>Pages</h4>
        {"".join(f'<a href="{h}">{n}</a>' for h, n in NAV[:4])}
      </div>
      <div>
        <h4>More</h4>
        {"".join(f'<a href="{h}">{n}</a>' for h, n in NAV[4:])}
        <a href="legal.html">Privacy and legal</a>
      </div>
    </div>
    <div class="base">
      <span class="disclaimer">&copy; 2026 {e(P['name'])}. Personal player profile. Not affiliated with or endorsed by any club, school, league or university named on this site. Club names and crests belong to their owners. <a href="legal.html">Privacy and legal</a></span>
    </div>
  </div>
</footer>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    print("wrote", fname)


def head(key, title, text, crumb):
    img = C["pageImages"].get(key, "drive")
    return f"""
<section class="page-head">
  <div class="bg" aria-hidden="true"><img src="assets/img/gallery/{img}.webp" alt="" width="2000" height="1333"></div>
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Home</a> &nbsp;/&nbsp; {e(crumb)}</div>
    <h1>{e(title)}</h1>
    <p>{e(text)}</p>
  </div>
</section>"""


# ---------------- shared blocks ----------------
def video_block(row=False):
    items = "".join(f'<li><a href="{e(P["video"])}#t={c["t"]}" data-t="{c["t"]}"><b>{t(c["t"])}</b><span>{e(c["label"])}</span></a></li>' for c in C["chapters"])
    vid = f'<div class="video"><video data-video controls playsinline preload="metadata" poster="{e(P["poster"])}" src="{e(P["video"])}">Your browser cannot play this video.</video></div>'
    if row:
        return f'<div class="reel solo">{vid}<ol class="chapters row" aria-label="Video sections">{items}</ol></div>'
    return f'<div class="reel">{vid}<div><p class="label">Jump to</p><ol class="chapters" aria-label="Video sections">{items}</ol></div></div>'


def stats():
    out = []
    for s in C["stats"]:
        unit = f"<small>{e(s['unit'])}</small>" if s["unit"] else ""
        out.append(f'<div class="stat"><div class="v"><span data-count="{e(s["value"])}">{e(s["value"])}</span>{unit}</div><div class="l">{e(s["label"])}</div><div class="n">{e(s["note"])}</div></div>')
    return '<div class="stats reveal">' + "".join(out) + "</div>"


def career_cols():
    out = []
    for c in C["clubs"]:
        out.append(f"""<li{' class="current"' if c.get('current') else ''}>
      <div class="crest"><img src="{e(c['logo'])}" alt="{e(c['name'])} crest" loading="lazy"></div>
      <div class="yrs">{e(c['years'])}</div>
      <h3>{e(c['name'])}</h3>
      <p>{e(c['league'])}, {e(c['country'])}</p>
    </li>""")
    return '<ol class="career reveal">' + "".join(out) + "</ol>"


def career_rows():
    out = []
    for c in C["clubs"]:
        out.append(f"""<li{' class="current"' if c.get('current') else ''}>
      <div class="yrs">{e(c['years'])}</div>
      <img src="{e(c['logo'])}" alt="{e(c['name'])} crest" loading="lazy">
      <div><h3>{e(c['name'])}</h3><p>{e(c['league'])}, {e(c['country'])}{'. ' + e(c['notes']) if c.get('notes') else ''}</p></div>
    </li>""")
    return '<ol class="career-rows reveal">' + "".join(out) + "</ol>"


def honours():
    return '<ul class="honours reveal">' + "".join(
        f'<li><div class="yr">{e(h["year"])}</div><h3>{e(h["title"])}</h3><p>{e(h["detail"])}</p></li>' for h in C["honours"]) + "</ul>"


def photo_link(g, thumb=True, cls=""):
    src = f'assets/img/gallery/{g["key"]}{"_s" if thumb else ""}.webp'
    return f'<a class="{cls}" href="assets/img/gallery/{g["key"]}.webp" data-photo data-caption="{e(g["caption"])}"><img src="{src}" alt="{e(g["caption"])}" loading="lazy"></a>'


def news(items):
    out = []
    for n in items:
        inner = (f'<div class="img"><img src="{e(n["image"])}" alt="" loading="lazy" width="900" height="560"></div>' if n.get("image") else "") + \
                f'<div class="meta"><b>{e(n["tag"])}</b>{e(n["date"])}</div><h3>{e(n["title"])}</h3><p>{e(n["text"])}</p>'
        out.append(f'<a class="post" href="{e(n["link"])}">{inner}</a>' if n.get("link") else f'<article class="post">{inner}</article>')
    return '<div class="news reveal">' + "".join(out) + "</div>"


def enquire():
    return f"""
<section class="section tint">
  <div class="wrap enquire reveal">
    <div><p class="label red">Enquiries</p><h2>Clubs, coaches and scouts</h2></div>
    <div>
      <a class="mail" href="mailto:{e(P['email'])}">{e(P['email'])}</a>
      <a class="btn line" href="contact.html">Contact page {ARROW}</a>
    </div>
  </div>
</section>"""


# ---------------- HOME ----------------
g = {x["key"]: x for x in C["gallery"]}
home = f"""
<section class="hero">
  <div class="hero-media" aria-hidden="true"><img src="assets/img/hero_bg.webp" alt="" width="2000" height="2000" fetchpriority="high"></div>
  <div class="hero-name" aria-hidden="true">{e(LAST)}</div>
  <div class="hero-cut" aria-hidden="true"><img src="assets/img/hero_her.webp" alt="" width="955" height="2000"></div>
  <div class="hero-copy">
    <p class="label red">Football player profile</p>
    <h1>{e(P['name'])}<span>{e(P['position'])}</span></h1>
    <p class="intro">{e(C['summary'])}</p>
    <ul class="hero-facts">
      <li><span>Club</span><b>i2i International Soccer Academy</b></li>
      <li><span>Nationality</span><b>Mexico and USA {FLAGS}</b></li>
      <li><span>Honour</span><b>Player of the Year 2025</b></li>
    </ul>
    <div class="btns"><a class="btn" href="#reel">Watch highlights {ARROW}</a><a class="btn line" href="profile.html">Player profile</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap statement reveal">
    <blockquote>{e(C['statement']).replace('wins it straight back', '<em>wins it straight back</em>')}</blockquote>
    <div>
      <p class="label">The player</p>
      {"".join(f"<p>{e(p)}</p>" for p in C['bio'])}
      <a class="more" href="profile.html">Full profile {ARROW}</a>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Match data</p><h2>By the numbers</h2></div><a class="more" href="stats.html">All stats {ARROW}</a></div>
    {stats()}
    <p class="note">{e(C['statsNote'])}</p>
  </div>
</section>

<section class="section" id="reel">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Highlight reel 2025/26</p><h2>Watch her play</h2></div><a class="more" href="highlights.html">Highlights page {ARROW}</a></div>
    <div class="reveal">{video_block()}</div>
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Career</p><h2>From Las Vegas to England</h2></div><a class="more" href="profile.html">Full career {ARROW}</a></div>
    {career_cols()}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Gallery</p><h2>On the pitch</h2></div><a class="more" href="gallery.html">All photos {ARROW}</a></div>
    <div class="mosaic reveal">{photo_link(g['sunset'], False, 'm1')}{photo_link(g['dribble'], True, 'm2')}{photo_link(g['trophy'], True, 'm3')}{photo_link(g['strike'], True, 'm4')}</div>
    <p class="credit">{e(CREDIT)}</p>
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Honours</p><h2>Achievements</h2></div></div>
    {honours()}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Latest</p><h2>News</h2></div><a class="more" href="news.html">All news {ARROW}</a></div>
    {news(C['news'][:3])}
  </div>
</section>
{enquire()}
"""
page("index.html", "", f"{P['name']}, {C['summary']}", home)

# ---------------- PROFILE ----------------
pitch = """<svg viewBox="0 0 600 390" role="img" aria-label="Position map: center midfield, box to box">
  <rect width="600" height="390" fill="#111a2c"/>
  <g fill="none" stroke="#f5f3ee" stroke-opacity=".35" stroke-width="1.5">
    <rect x="15" y="15" width="570" height="360"/><line x1="300" y1="15" x2="300" y2="375"/><circle cx="300" cy="195" r="52"/>
    <rect x="15" y="105" width="85" height="180"/><rect x="500" y="105" width="85" height="180"/>
    <rect x="15" y="155" width="32" height="80"/><rect x="553" y="155" width="32" height="80"/>
  </g>
  <rect x="150" y="105" width="300" height="180" fill="#c8102e" fill-opacity=".12" stroke="#c8102e" stroke-opacity=".6" stroke-dasharray="5 6"/>
  <g stroke="#f5f3ee" stroke-width="2" fill="none"><path d="M274 195H148"/><path d="M326 195H452"/></g>
  <path d="M150 189l-12 6 12 6z M450 189l12 6-12 6z" fill="#f5f3ee"/>
  <circle cx="300" cy="195" r="24" fill="#c8102e"/>
  <text x="300" y="202" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="19" fill="#ffffff">CM</text>
  <text x="150" y="304" font-family="Arial, sans-serif" font-size="12" letter-spacing="2" fill="#8892a6">MAIN AREA OF PLAY</text>
</svg>"""
rows = [("Position", e(P["position"])), ("Role", e(P["role"]) + ", captain"), ("Current club", e(P["club"])),
        ("Based in", e(P["location"])), ("Nationality", FLAGS + " " + e(P["nationality"])),
        ("Languages", ", ".join(f"{e(l['name'])} ({e(l['level'].lower())})" for l in C["languageList"]))]
details = '<table class="details">' + "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows) + "</table>"
skills = '<ol class="skills reveal">' + "".join(
    f'<li><div class="n">{i + 1:02d}</div><h3>{e(s["name"])}</h3><p>{e(s["text"])}</p></li>' for i, s in enumerate(C["skills"])) + "</ol>"
profile = head("profile", "Profile", C["summary"], "Profile") + f"""
<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <p class="label">About</p>
      <h2>The player</h2>
      {"".join(f"<p>{e(p)}</p>" for p in C['bio'])}
    </div>
    <div class="reveal">
      <p class="label">Details</p>
      <h2>At a glance</h2>
      {details}
    </div>
  </div>
</section>

<section class="section tint">
  <div class="wrap split">
    <div class="reveal">
      <p class="label">Position</p>
      <h2>Box to box</h2>
      <p>A center midfielder who covers the whole pitch. She drops in to collect the ball, drives forward, arrives late in the box and then presses to win the ball back.</p>
    </div>
    <div class="pitch reveal">{pitch}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Strengths</p><h2>Playing style</h2></div></div>
    {skills}
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Career</p><h2>Football experience</h2></div></div>
    {career_rows()}
  </div>
</section>
{enquire()}
"""
page("profile.html", "Profile", f"Player profile of {P['name']}, {P['position'].lower()}.", profile)

# ---------------- HIGHLIGHTS ----------------
clips = C["clips"]
if clips:
    clip_html = '<div class="news reveal">' + "".join(
        f'<article class="post"><div class="img"><video src="{e(c["src"])}"' + (f' poster="{e(c["poster"])}"' if c.get("poster") else "") +
        f' controls preload="none" style="width:100%;height:100%;object-fit:cover"></video></div><div class="meta"><b>{e(c.get("tag", "Clip"))}</b>{e(c.get("date", ""))}</div><h3>{e(c["title"])}</h3></article>'
        for c in clips) + "</div>"
else:
    clip_html = '<p class="reveal">Single match clips will be added here during the season.</p>'
hl = head("highlights", "Highlights", "The 2025/26 highlight reel. Choose a section under the video to jump straight to it.", "Highlights") + f"""
<section class="section">
  <div class="wrap">
    {video_block(row=True)}
  </div>
</section>
<section class="section tint">
  <div class="wrap split">
    <div class="reveal"><p class="label">Download</p><h2>Take the reel with you</h2><p>For club staff who want to keep or share the full reel.</p></div>
    <ul class="files reveal">
      <li><a href="{e(P['fullDownload'])}"><span class="type">HD</span><span><b>Full quality video</b>1080p, about 260 MB</span></a></li>
      <li><a href="{e(P['video'])}" download><span class="type">SD</span><span><b>Smaller version</b>About 90 MB, quicker to download</span></a></li>
    </ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Clips</p><h2>Single moments</h2></div></div>
    {clip_html}
  </div>
</section>
"""
page("highlights.html", "Highlights", f"Watch the {P['name']} highlight reel.", hl)

# ---------------- GALLERY ----------------
figs = "".join(f"<figure>{photo_link(x)}<figcaption>{e(x['caption'])}</figcaption></figure>" for x in C["gallery"])
gal = head("gallery", "Gallery", "Match day, training and silverware. Select a photo to view it full size.", "Gallery") + f"""
<section class="section">
  <div class="wrap">
    <div class="photos reveal">{figs}</div>
    <p class="credit">{e(CREDIT)}</p>
  </div>
</section>
"""
page("gallery.html", "Gallery", f"Photos of {P['name']} in matches and training.", gal)

# ---------------- STATS ----------------
cols = [("season", "Season"), ("club", "Club"), ("apps", "Apps"), ("goals", "Goals"), ("assists", "Assists"), ("minutes", "Minutes")]
trs = ""
for s in C["seasons"]:
    tds = ""
    for k, _ in cols:
        v = s.get(k)
        if v is None:
            tds += '<td><span class="tbc">TBC</span></td>'
        elif k == "club":
            tds += f"<td>{e(v)}</td>"
        else:
            tds += f'<td class="num">{e(v)}</td>'
    trs += f"<tr>{tds}</tr>"
table = '<div class="table-scroll reveal"><table class="record"><thead><tr>' + "".join(f'<th scope="col">{n}</th>' for _, n in cols) + f"</tr></thead><tbody>{trs}</tbody></table></div>"
attrs = ""
if C["attributes"]:
    attrs = '<section class="section"><div class="wrap split"><div><p class="label">Ratings</p><h2>Attributes</h2></div><div class="reveal">' + "".join(
        f'<div class="attr"><div class="row"><span>{e(a["name"])}</span><span>{e(a["value"])}</span></div><div class="bar"><i style="width:{int(a["value"])}%"></i></div></div>'
        for a in C["attributes"]) + "</div></div></section>"
stats_page = head("stats", "Stats", "Tracked match data, honours and season by season numbers.", "Stats") + f"""
<section class="section">
  <div class="wrap">
    {stats()}
    <p class="note">{e(C['statsNote'])}</p>
  </div>
</section>
<section class="section tint">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Honours</p><h2>Achievements</h2></div></div>
    {honours()}
  </div>
</section>
{attrs}
<section class="section">
  <div class="wrap">
    <div class="head-row reveal"><div><p class="label">Season by season</p><h2>Match record</h2></div></div>
    {table}
    <p class="note">Season numbers will be added soon.</p>
  </div>
</section>
"""
page("stats.html", "Stats", f"Stats, honours and season record of {P['name']}.", stats_page)

# ---------------- NEWS ----------------
news_page = head("news", "News", "Match reports, awards and announcements.", "News") + f"""
<section class="section">
  <div class="wrap">{news(C['news'])}</div>
</section>
"""
page("news.html", "News", f"News and updates from {P['name']}.", news_page)

# ---------------- CV ----------------
cv = head("cv", "CV", "A one page football CV with her profile, experience, key numbers, skills and contact email.", "CV") + f"""
<section class="section">
  <div class="wrap split">
    <a class="cv-preview reveal" href="{e(P['cvPdf'])}" target="_blank" rel="noopener"><img src="assets/img/cv_preview.webp" alt="Preview of the football CV of {e(P['name'])}" width="1400" height="1980"></a>
    <div class="reveal">
      <p class="label">Download</p>
      <h2>Football CV</h2>
      <p>The PDF is best for emails and applications. The image is best for sharing on a phone.</p>
      <ul class="files">
        <li><a href="{e(P['cvPdf'])}" download><span class="type">PDF</span><span><b>CV as PDF</b>A4, ready to print</span></a></li>
        <li><a href="{e(P['cvJpg'])}" download><span class="type">JPG</span><span><b>CV as image</b>High resolution</span></a></li>
      </ul>
    </div>
  </div>
</section>
"""
page("cv.html", "CV", f"The football CV of {P['name']}.", cv)

# ---------------- CONTACT ----------------
contact = head("contact", "Contact", "For clubs, coaches, scouts and universities.", "Contact") + f"""
<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <p class="label">Email</p>
      <h2>Get in touch</h2>
      <p>Please email with your name, your club or organisation and what you would like to discuss.</p>
      <div class="enquire" style="display:block;margin-top:30px"><a class="mail" href="mailto:{e(P['email'])}">{e(P['email'])}</a></div>
      <table class="details" style="margin-top:20px">
        <tr><th scope="row">Based in</th><td>{e(P['location'])}</td></tr>
        <tr><th scope="row">Current club</th><td>{e(P['club'])}</td></tr>
      </table>
    </div>
    <form class="form reveal" data-mail-form action="mailto:{e(P['email'])}" method="post" enctype="text/plain">
      <div><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
      <div><label for="f-org">Club or organisation</label><input id="f-org" name="org" autocomplete="organization"></div>
      <div class="full"><label for="f-email">Your email</label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
      <div class="full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required></textarea></div>
      <div class="full"><button class="btn" type="submit">Open in my email app {ARROW}</button>
      <p class="note">This form does not send or store anything. It opens a new email in your own email app, ready for you to send.</p></div>
    </form>
  </div>
</section>
"""
page("contact.html", "Contact", f"Contact {P['name']} by email.", contact)

# ---------------- LEGAL ----------------
legal = head("legal", "Privacy and legal", "How this site handles information, who owns its content, and how to ask for a change.", "Privacy and legal") + f"""
<section class="section">
  <div class="wrap legal">
    <h2>About this site</h2>
    <p>This is the personal player profile of {e(P['name'])}. It is a non commercial site made to share her football career with clubs, coaches and scouts. Nothing on this site is for sale.</p>

    <h2>Privacy</h2>
    <ul>
      <li>This site does not use cookies, analytics, advertising or tracking of any kind, and it has no accounts or sign ups.</li>
      <li>The contact form does not send or store anything. It only opens a new email in your own email app. If you email us, your message and email address are used only to reply to you and are never shared or sold.</li>
      <li>The site is hosted by GitHub Pages. GitHub may record technical information such as IP addresses to keep its service secure. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub privacy statement</a>.</li>
      <li>Text styles are loaded from Google Fonts, so your browser connects to Google servers to fetch them. See the <a href="https://policies.google.com/privacy" rel="noopener">Google privacy policy</a>.</li>
      <li>To ask what information we hold about you, or to have an email deleted, write to <a href="mailto:{e(P['email'])}">{e(P['email'])}</a>.</li>
    </ul>

    <h2>Photos, video and credits</h2>
    <ul>
      <li>{e(CREDIT)}</li>
      <li>The highlight video is made from match footage. The footage, and any music in it, remain the property of their owners.</li>
      <li>Other players may appear in photos and video. If you appear in any of them and would like it removed, email us and it will be taken down.</li>
    </ul>

    <h2>Names, crests and trademarks</h2>
    <p>Club, school, league and university names and crests belong to their owners. They are shown only to describe where {e(FIRST)} has played. This site is not affiliated with, sponsored by or endorsed by any of them.</p>

    <h2>Accuracy</h2>
    <p>Information on this site is shared in good faith and checked as carefully as possible. Match data comes from GPS tracked matches. Details can change over time, so please confirm anything important directly before relying on it.</p>

    <h2>Copyright and takedown requests</h2>
    <p>The text and design of this site are &copy; 2026 {e(P['name'])}. If you own any material on this site and want it credited differently, changed or removed, email <a href="mailto:{e(P['email'])}">{e(P['email'])}</a> with a link to the page. We aim to reply and act within seven days.</p>

    <p class="note">Last updated: December 2026.</p>
  </div>
</section>
"""
page("legal.html", "Privacy and legal", "Privacy notice, credits and legal information for this site.", legal)

# ---------------- 404 ----------------
nf = f"""
<section class="notfound">
  <div class="wrap">
    <h1>404</h1>
    <p style="margin:10px auto 30px">This page does not exist.</p>
    <div class="btns"><a class="btn" href="index.html">Back to home {ARROW}</a></div>
  </div>
</section>
"""
page("404.html", "Page not found", "Page not found.", nf, base='<base href="/stephanie-reyes-highlights/">\n')
