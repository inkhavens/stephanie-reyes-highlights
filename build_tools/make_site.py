"""Builds every page of the site as plain HTML from content/content.json.

Run from the site folder:   python build_tools/make_site.py
Pages work with scripts turned off. assets/js/site.js only adds the video
chapter jumps, the photo viewer and the contact form email."""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "content", "content.json"), encoding="utf-8"))
P = C["player"]
SITE = "https://inkhavens.github.io/stephanie-reyes-highlights/"
FONTS = "https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&display=swap"
NAV = [("index.html", "Home"), ("profile.html", "Profile"), ("highlights.html", "Highlights"), ("gallery.html", "Gallery"),
       ("stats.html", "Stats"), ("news.html", "News"), ("cv.html", "CV"), ("contact.html", "Contact")]
e = lambda s: html.escape(str(s), quote=True)
FLAGS = '<img src="assets/img/logos/flag_mx.svg" alt="Mexico" width="21" height="14"><img src="assets/img/logos/flag_us.svg" alt="USA" width="27" height="14">'
STAR = '<svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l2.9 6.6 7.1.6-5.4 4.7 1.6 7L12 17.3 5.8 20.9l1.6-7L2 9.2l7.1-.6z"/></svg>'
CUP = '<svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 3h10v2h3v3a4 4 0 0 1-4 4h-.3A5 5 0 0 1 13 14.9V17h3v3H8v-3h3v-2.1A5 5 0 0 1 8.3 12H8a4 4 0 0 1-4-4V5h3V3zm10 4v3a2 2 0 0 0 1-1.7V7h-1zM6 7v1.3A2 2 0 0 0 7 10V7H6z"/></svg>'
BAND = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M16 7a5 5 0 1 0 0 10"/></svg>'


def fmt_time(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def page(fname, title, desc, body, base=""):
    cur = fname
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{n}</a>' for h, n in NAV)
    full_title = f"{title} | {P['name']}" if title else f"{P['name']} | {P['position']}"
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{base}<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#060d24">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}assets/img/og.jpg">
<meta property="og:url" content="{SITE}{'' if fname == 'index.html' else fname}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html">{e(P['name'])}<small>{e(P['position'])}</small></a>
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
        <h4>{e(P['name'])}</h4>
        <p>{e(P['position'])}. {e(C['summary'])}</p>
        <div class="logos"><img src="assets/img/logos/i2i_logo_white.webp" alt="i2i International Soccer Academy" width="46" height="40"><img src="assets/img/logos/nu_logo_white.webp" alt="Northumbria University" width="132" height="40"></div>
      </div>
      <div>
        <h4>Pages</h4>
        {"".join(f'<a href="{h}">{n}</a>' for h, n in NAV)}
      </div>
      <div>
        <h4>Contact</h4>
        <a href="mailto:{e(P['email'])}">{e(P['email'])}</a>
        <a href="{e(P['whatsappLink'])}" target="_blank" rel="noopener">WhatsApp {e(P['whatsapp'])}</a>
        <a href="{e(P['cvPdf'])}" download>Download CV (PDF)</a>
        <a href="{e(P['fullDownload'])}">Download highlights (1080p)</a>
      </div>
    </div>
    <div class="base">&copy; 2026 {e(P['name'])}. All rights reserved.</div>
  </div>
</footer>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    print("wrote", fname)


def head(title, text, crumb):
    return f"""
<section class="page-head">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Home</a> / {e(crumb)}</div>
    <h1>{e(title)}</h1>
    <p>{e(text)}</p>
  </div>
</section>"""


# ---------------- shared blocks ----------------
def facts():
    items = [("Position", P["position"]), ("Role", P["role"] + ", captain"), ("Club", "i2i Academy"),
             ("Based in", P["location"]), ("Nationality", "Mexico and USA"), ("Languages", P["languages"])]
    return '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{e(b)}</dd></div>" for a, b in items) + "</dl>"


def video_block():
    ch = "".join(f'<a href="{e(P["video"])}#t={c["t"]}" data-t="{c["t"]}"><b>{fmt_time(c["t"])}</b>{e(c["label"])}</a>' for c in C["chapters"])
    return f"""<div class="video"><video data-video controls playsinline preload="metadata" poster="{e(P['poster'])}" src="{e(P['video'])}">Your browser cannot play this video. <a href="{e(P['video'])}">Download it here</a>.</video></div>
    <nav class="chapters" aria-label="Video sections">{ch}</nav>"""


def stats():
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="v">{e(s["value"])}{"<small>" + e(s["unit"]) + "</small>" if s["unit"] else ""}</div><div class="l">{e(s["label"])}</div><div class="n">{e(s["note"])}</div></div>'
        for s in C["stats"]) + "</div>"


def career():
    rows = []
    for c in C["clubs"]:
        rows.append(f"""<li{' class="current"' if c.get('current') else ''}>
      <div class="crest"><img src="{e(c['logo'])}" alt="{e(c['name'])} crest" loading="lazy"></div>
      <div><h3>{e(c['name'])}{'<span class="badge-now">CURRENT</span>' if c.get('current') else ''}</h3><p>{e(c['league'])}, {e(c['country'])}{'. ' + e(c['notes']) if c.get('notes') else ''}</p></div>
      <div class="years">{e(c['years'])}</div>
    </li>""")
    return '<ol class="career">' + "".join(rows) + "</ol>"


def honours():
    icons = [STAR, BAND, CUP]
    return '<div class="honours">' + "".join(
        f'<div class="honour{" first" if i == 0 else (" last" if i == 2 else "")}"><div class="icon">{icons[i % 3]}</div><div><h3>{e(h["title"])}</h3><p>{e(h["detail"])}</p></div></div>'
        for i, h in enumerate(C["honours"])) + "</div>"


def photos(items, cls="", captions=False):
    out = []
    for g in items:
        img = f'<a href="assets/img/gallery/{g["key"]}.webp" data-photo data-caption="{e(g["caption"])}"><img src="assets/img/gallery/{g["key"]}_s.webp" alt="{e(g["caption"])}" loading="lazy" width="900" height="600"></a>'
        out.append(f"<figure>{img}" + (f"<figcaption>{e(g['caption'])}</figcaption>" if captions else "") + "</figure>")
    return f'<div class="photos {cls}">' + "".join(out) + "</div>"


def news(items):
    out = []
    for n in items:
        inner = (f'<div class="img"><img src="{e(n["image"])}" alt="" loading="lazy" width="900" height="560"></div>' if n.get("image") else "") + \
                f'<div class="body"><div class="meta"><b>{e(n["tag"])}</b>{e(n["date"])}</div><h3>{e(n["title"])}</h3><p>{e(n["text"])}</p></div>'
        out.append(f'<a class="post" href="{e(n["link"])}">{inner}</a>' if n.get("link") else f'<article class="post">{inner}</article>')
    return '<div class="news">' + "".join(out) + "</div>"


def cta():
    return f"""
<section class="section dark on-dark">
  <div class="wrap cta">
    <div><h2>Get in touch</h2><p>Clubs, coaches, scouts and universities can contact Stephanie directly.</p></div>
    <div class="btns"><a class="btn" href="contact.html">Contact</a><a class="btn outline" href="{e(P['cvPdf'])}" download>Download CV</a></div>
  </div>
</section>"""


# ---------------- HOME ----------------
first, last = P["name"].split(" ", 1)
home = f"""
<section class="hero on-dark">
  <div class="wrap">
    <div>
      <p class="eyebrow">Football player profile</p>
      <h1>{e(first)} <span>{e(last)}</span></h1>
      <p class="role">{e(P['position'])} &nbsp;|&nbsp; {e(P['club'])}</p>
      <p class="intro">{e(C['summary'])}</p>
      <ul class="tags">
        <li class="gold">Player of the Year 2025</li>
        <li>Team Captain</li>
        <li>BUCS Northern Conference champions</li>
        <li>{FLAGS} Mexican and American</li>
      </ul>
      <div class="btns"><a class="btn" href="#highlights">Watch highlights</a><a class="btn outline" href="{e(P['cvPdf'])}" download>Download CV</a></div>
    </div>
    <div class="hero-photo"><img src="assets/img/gallery/sunset.webp" alt="Stephanie Reyes in training" width="1334" height="2000"></div>
  </div>
</section>

<div class="facts-band"><div class="wrap">{facts()}</div></div>

<section class="section" id="highlights">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Highlight reel</p><h2>Watch her play</h2></div><a class="more" href="highlights.html">Highlights page</a></div>
    {video_block()}
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Match data</p><h2>Key numbers</h2></div><a class="more" href="stats.html">All stats</a></div>
    {stats()}
    <p class="note">{e(C['statsNote'])}</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Career</p><h2>Football experience</h2></div><a class="more" href="profile.html">Full profile</a></div>
    {career()}
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Honours</p><h2>Achievements</h2></div></div>
    {honours()}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Gallery</p><h2>Photos</h2></div><a class="more" href="gallery.html">All photos</a></div>
    {photos(C['gallery'][1:5], 'four')}
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Latest</p><h2>News</h2></div><a class="more" href="news.html">All news</a></div>
    {news(C['news'][:3])}
  </div>
</section>
{cta()}
"""
page("index.html", "", f"{P['name']}, {C['summary']} Highlights, profile, stats and CV.", home)

# ---------------- PROFILE ----------------
pitch = """<svg viewBox="0 0 600 390" role="img" aria-label="Position map: center midfield, box to box">
  <rect x="0" y="0" width="600" height="390" fill="#0b1a44"/>
  <g fill="none" stroke="#9fd0ff" stroke-opacity=".7" stroke-width="2">
    <rect x="15" y="15" width="570" height="360"/><line x1="300" y1="15" x2="300" y2="375"/><circle cx="300" cy="195" r="52"/>
    <rect x="15" y="105" width="85" height="180"/><rect x="500" y="105" width="85" height="180"/>
    <rect x="15" y="155" width="32" height="80"/><rect x="553" y="155" width="32" height="80"/>
  </g>
  <rect x="160" y="110" width="280" height="170" fill="#4a9be0" fill-opacity=".18" stroke="#4a9be0" stroke-dasharray="6 6" stroke-opacity=".7"/>
  <g stroke="#ffffff" stroke-width="3" fill="none"><path d="M276 195H150"/><path d="M324 195H450"/></g>
  <path d="M150 187l-14 8 14 8z M450 187l14 8-14 8z" fill="#ffffff"/>
  <circle cx="300" cy="195" r="24" fill="#e8262f" stroke="#ffffff" stroke-width="3"/>
  <text x="300" y="203" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="20" fill="#ffffff">CM</text>
  <text x="160" y="300" font-family="Arial, sans-serif" font-size="14" fill="#ffffff">Main area of play</text>
</svg>"""
info_rows = [("Position", P["position"]), ("Role", P["role"] + ", captain"), ("Current club", P["club"]),
             ("Based in", P["location"]), ("Nationality", FLAGS + " " + e(P["nationality"])),
             ("Languages", ", ".join(f"{l['name']} ({l['level'].lower()})" for l in C["languageList"]))]
info = '<table class="table info">' + "".join(
    f"<tr><th scope=\"row\">{a}</th><td>{b if a == 'Nationality' else e(b)}</td></tr>" for a, b in info_rows) + "</table>"
skills = '<div class="skills">' + "".join(f'<div class="skill"><h3>{e(s["name"])}</h3><p>{e(s["text"])}</p></div>' for s in C["skills"]) + "</div>"
profile = head("Profile", C["summary"], "Profile") + f"""
<section class="section">
  <div class="wrap split">
    <div>
      <h2>About Stephanie</h2>
      {"".join(f"<p>{e(p)}</p>" for p in C['bio'])}
      <div class="btns" style="margin-top:24px"><a class="btn" href="highlights.html">Watch highlights</a><a class="btn outline" href="cv.html">View CV</a></div>
    </div>
    <div>
      <h2>Player details</h2>
      {info}
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div>
      <h2>Position</h2>
      <p>A box to box center midfielder who covers the whole pitch. She drops in to collect the ball, drives forward and arrives late in the box, then presses to win the ball back.</p>
    </div>
    <div class="pitch">{pitch}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Strengths</p><h2>Playing style</h2></div></div>
    {skills}
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Career</p><h2>Football experience</h2></div></div>
    {career()}
  </div>
</section>
{cta()}
"""
page("profile.html", "Profile", f"Player profile of {P['name']}, {P['position'].lower()}.", profile)

# ---------------- HIGHLIGHTS ----------------
clips = C["clips"]
if clips:
    clip_html = '<div class="news">' + "".join(
        f'<article class="post"><div class="img"><video src="{e(c["src"])}" {"poster=" + chr(34) + e(c["poster"]) + chr(34) if c.get("poster") else ""} controls preload="none" style="width:100%;height:100%;object-fit:cover"></video></div><div class="body"><div class="meta"><b>{e(c.get("tag", "Clip"))}</b>{e(c.get("date", ""))}</div><h3>{e(c["title"])}</h3></div></article>'
        for c in clips) + "</div>"
else:
    clip_html = '<p class="lead">Single match clips will be added here during the season.</p>'
hl = head("Highlights", "The 2025/26 highlight reel. Choose a section below the video to jump straight to it.", "Highlights") + f"""
<section class="section">
  <div class="wrap">
    {video_block()}
    <div class="btns" style="margin-top:28px"><a class="btn" href="{e(P['fullDownload'])}">Download full video (1080p)</a><a class="btn outline" href="{e(P['video'])}" download>Download smaller version</a></div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Clips</p><h2>Single moments</h2></div></div>
    {clip_html}
  </div>
</section>
"""
page("highlights.html", "Highlights", f"Watch and download the {P['name']} highlight reel.", hl)

# ---------------- GALLERY ----------------
gal = head("Gallery", "Match day, training and silverware. Select a photo to view it full size.", "Gallery") + f"""
<section class="section">
  <div class="wrap">{photos(C['gallery'], captions=True)}</div>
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
        elif k in ("season", "club"):
            tds += f"<td{' class=\"num\"' if k == 'season' else ''}>{e(v)}</td>"
        else:
            tds += f'<td class="num">{e(v)}</td>'
    trs += f"<tr>{tds}</tr>"
table = '<div class="table-scroll"><table class="table"><thead><tr>' + "".join(f'<th scope="col">{n}</th>' for _, n in cols) + f"</tr></thead><tbody>{trs}</tbody></table></div>"
attrs = ""
if C["attributes"]:
    attrs = '<section class="section"><div class="wrap split"><div><h2>Player ratings</h2></div><div>' + "".join(
        f'<div class="attr"><div class="row"><span>{e(a["name"])}</span><span>{e(a["value"])}</span></div><div class="bar"><i style="width:{int(a["value"])}%"></i></div></div>'
        for a in C["attributes"]) + "</div></div></section>"
stats_page = head("Stats", "Tracked match data, honours and season by season numbers.", "Stats") + f"""
<section class="section">
  <div class="wrap">
    {stats()}
    <p class="note">{e(C['statsNote'])}</p>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Honours</p><h2>Achievements</h2></div></div>
    {honours()}
  </div>
</section>
{attrs}
<section class="section">
  <div class="wrap">
    <div class="section-head"><div><p class="eyebrow">Season by season</p><h2>Match record</h2></div></div>
    {table}
    <p class="note">Season numbers will be added soon.</p>
  </div>
</section>
"""
page("stats.html", "Stats", f"Stats, honours and season record of {P['name']}.", stats_page)

# ---------------- NEWS ----------------
news_page = head("News", "Match reports, awards and announcements.", "News") + f"""
<section class="section">
  <div class="wrap">{news(C['news'])}</div>
</section>
"""
page("news.html", "News", f"News and updates from {P['name']}.", news_page)

# ---------------- CV ----------------
cv = head("CV", "A one page football CV with profile, experience, key numbers, skills and contact details.", "CV") + f"""
<section class="section">
  <div class="wrap split">
    <a class="cv-preview" href="{e(P['cvPdf'])}" target="_blank" rel="noopener"><img src="assets/img/cv_preview.webp" alt="Preview of the CV of {e(P['name'])}" width="1400" height="1979"></a>
    <div>
      <h2>Download</h2>
      <p>Use the PDF for emails and applications, or the image for sharing on WhatsApp and social media.</p>
      <ul class="files">
        <li><a href="{e(P['cvPdf'])}" download><span class="type">PDF</span><span><b>CV as PDF</b>A4, ready to print</span></a></li>
        <li><a href="{e(P['cvJpg'])}" download><span class="type">JPG</span><span><b>CV as image</b>High resolution, for sharing</span></a></li>
        <li><a href="highlights.html"><span class="type">MP4</span><span><b>Highlight reel</b>Watch or download</span></a></li>
      </ul>
    </div>
  </div>
</section>
"""
page("cv.html", "CV", f"Download the football CV of {P['name']}.", cv)

# ---------------- CONTACT ----------------
contact = head("Contact", "For clubs, coaches, scouts and universities.", "Contact") + f"""
<section class="section">
  <div class="wrap">
    <div class="contact-list">
      <a class="contact-item" href="mailto:{e(P['email'])}"><span>Email</span><strong>{e(P['email'])}</strong></a>
      <a class="contact-item" href="{e(P['whatsappLink'])}" target="_blank" rel="noopener"><span>WhatsApp</span><strong>{e(P['whatsapp'])}</strong></a>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap split">
    <div>
      <h2>Send a message</h2>
      <p>Fill in the form and your email app opens with the message ready to send.</p>
      <p><strong>Based in:</strong> {e(P['location'])}<br><strong>Current club:</strong> {e(P['club'])}</p>
    </div>
    <form class="form" data-mail-form action="mailto:{e(P['email'])}" method="post" enctype="text/plain">
      <div><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
      <div><label for="f-org">Club or school</label><input id="f-org" name="org" autocomplete="organization"></div>
      <div class="full"><label for="f-email">Your email</label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
      <div class="full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required></textarea></div>
      <div class="full"><button class="btn" type="submit">Send message</button></div>
    </form>
  </div>
</section>
"""
page("contact.html", "Contact", f"Contact {P['name']} by email or WhatsApp.", contact)

# ---------------- 404 ----------------
nf = """
<section class="notfound">
  <div class="wrap">
    <h1>404</h1>
    <p class="lead" style="margin:10px auto 26px">This page does not exist.</p>
    <div class="btns"><a class="btn" href="index.html">Back to home</a></div>
  </div>
</section>
"""
page("404.html", "Page not found", "Page not found.", nf, base='<base href="/stephanie-reyes-highlights/">\n')
