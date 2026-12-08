"""Writes every page from one shared head and the body parts below.
Run: python build_tools/make_pages.py   (from the site folder)
Content itself lives in assets/js/data.js, so this only needs running when a layout changes."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://inkhavens.github.io/stephanie-reyes-highlights/"
FONTS = "https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=Barlow:wght@400;500;600&family=Mr+Dafoe&display=swap"
BOOT = ("<script>(function(d,s){var r=d.documentElement;r.classList.add('js');"
        "if(matchMedia('(prefers-reduced-motion: reduce)').matches){r.classList.add('ready');return}"
        "try{if(!s.getItem('sr-seen'))r.classList.add('intro');else if(s.getItem('sr-wipe'))r.classList.add('arrive');s.removeItem('sr-wipe')}catch(e){}"
        "})(document,sessionStorage)</script>")
ARROW = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
DOWN = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v14M6 12l6 6 6-6"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" fill="#fff"><path d="M7 4.5v15a1 1 0 0 0 1.5.86l12.5-7.5a1 1 0 0 0 0-1.72L8.5 3.64A1 1 0 0 0 7 4.5z"/></svg>'

def page(fname, key, title, desc, body, base=""):
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{base}<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#060d24">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}assets/img/og.jpg">
<meta property="og:url" content="{SITE}{'' if fname == 'index.html' else fname}">
<meta name="twitter:card" content="summary_large_image">
{BOOT}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body data-page="{key}">
<main>
{body.strip()}
</main>
<script src="assets/js/data.js"></script>
<script src="assets/js/site.js"></script>
</body>
</html>
"""
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", fname)

def hero(ghost, crumb, kicker, title, lead, extra="", cut=""):
    return f"""
<section class="page-hero">
  <div class="ghost" data-parallax="-0.15">{ghost}</div>
  {cut}
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Home</a> &nbsp;/&nbsp; {crumb}</div>
    <div class="kicker" data-reveal>{kicker}</div>
    <h1 class="h-xl split" data-manual>{title}</h1>
    <p class="lead" data-reveal data-delay="0.4" style="margin-top:24px">{lead}</p>
    {extra}
  </div>
</section>"""

# ------------------------------------------------------------------ HOME
home = f"""
<section class="hero">
  <div class="hero-visual" aria-hidden="true">
    <div class="layer photo" data-depth="0.25" data-scale="1.08"><img src="assets/img/hero_bg.webp" alt="" fetchpriority="high"></div>
    <div class="layer tint"></div>
    <div class="layer cm" data-depth="0.6">CM</div>
    <div class="layer her" data-depth="0.9"><img src="assets/img/hero_her.webp" alt=""></div>
  </div>
  <span class="side-text l">CENTER MIDFIELD &nbsp;&#10022;&nbsp; NEWCASTLE, ENGLAND</span>
  <span class="side-text r">PLAYER OF THE YEAR 2025</span>
  <div class="wrap hero-inner">
    <div class="kicker split" data-manual data-delay="0.2">Football player profile</div><br>
    <div class="script"><span class="ink">Stephanie</span></div>
    <h1 class="surname split" data-manual data-delay="0.6" data-stagger="0.07">REYES</h1>
    <div class="pos split" data-manual data-delay="1">Center Midfield &nbsp;|&nbsp; Box to box &nbsp;|&nbsp; Captain</div>
    <div class="bar"></div>
    <div class="badges" data-render="badges" data-reveal data-delay="1.2"></div>
    <div class="hero-ctas" data-reveal data-delay="1.4">
      <a class="btn" href="highlights.html" data-video-open data-t="0">Watch highlights <span class="ico">{PLAY.replace('viewBox','width="12" height="12" viewBox')}</span></a>
      <a class="btn ghost" href="assets/docs/Stephanie_Reyes_CV.pdf" download>Download CV <span class="ico">{DOWN}</span></a>
    </div>
  </div>
  <div class="scroll-cue"><i></i>SCROLL</div>
</section>

<div class="marquee" aria-hidden="true"><div class="track">
  <span>Center Midfield</span><span class="o">Team Captain</span><span>Player of the Year 2025</span><span class="o">Box to Box</span><span>Mexico</span><span class="o">USA</span><span>i2i International Soccer Academy</span><span class="o">Two Footed</span>
  <span>Center Midfield</span><span class="o">Team Captain</span><span>Player of the Year 2025</span><span class="o">Box to Box</span><span>Mexico</span><span class="o">USA</span><span>i2i International Soccer Academy</span><span class="o">Two Footed</span>
</div></div>

<section class="section statement">
  <div class="wrap">
    <div class="kicker" data-reveal>01 &nbsp; The player</div>
    <p style="margin-top:28px">A box to box midfielder who <span class="hl">controls the tempo</span>, carries the ball through pressure, <span class="hl">arrives in the box to finish</span> and <span class="rd">wins it straight back.</span> Captain. Player of the Year. Ready for the next level.</p>
    <div style="margin-top:44px" data-reveal><a class="btn ghost" href="profile.html">Full profile <span class="ico">{ARROW}</span></a></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <div><div class="kicker" data-reveal>02 &nbsp; By the numbers</div><h2 class="h-lg split">Engine of the team</h2></div>
      <a class="btn small ghost" href="stats.html" data-reveal>All stats <span class="ico">{ARROW}</span></a>
    </div>
    <div class="stats" data-render="stats"></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="reel" data-reveal="zoom">
      <video class="bgv" src="assets/video/reel_loop.mp4" poster="assets/video/reel_loop.jpg" muted loop playsinline preload="metadata"></video>
      <div class="in">
        <div class="kicker">03 &nbsp; Highlight reel 2025/26</div>
        <h2 class="h-xl split">Watch her play</h2>
        <button class="play" data-video-open data-t="0" aria-label="Play highlight reel">{PLAY}</button>
        <p style="margin:0;color:var(--muted)">24 clips &nbsp;|&nbsp; 4 minutes &nbsp;|&nbsp; Jump straight to a section</p>
        <div class="chapters" data-render="chips"></div>
        <div style="margin-top:26px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
          <a class="btn small ghost" href="highlights.html">Highlights page <span class="ico">{ARROW}</span></a>
          <a class="btn small ghost" data-href="player.fullDownload" href="#">Download 1080p <span class="ico">{DOWN}</span></a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="journey" aria-label="Career journey">
  <div class="pin">
    <div class="wrap sec-head" style="margin-bottom:40px">
      <div><div class="kicker" data-reveal>04 &nbsp; The journey</div><h2 class="h-lg split">From Las Vegas to England</h2></div>
      <p class="lead" data-reveal style="max-width:420px;margin:0">Ten years of academy, varsity and university football across two countries.</p>
    </div>
    <div class="rail" data-render="journey"></div>
    <div class="meter"><i></i></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <div><div class="kicker" data-reveal>05 &nbsp; Gallery</div><h2 class="h-lg split">On the pitch</h2></div>
      <a class="btn small ghost" href="gallery.html" data-reveal>All photos <span class="ico">{ARROW}</span></a>
    </div>
    <div class="mosaic" data-render="mosaic" data-keys="sunset,dribble,trophy,strike"></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div><div class="kicker" data-reveal>06 &nbsp; Honours</div><h2 class="h-lg split">Leading from the middle</h2></div></div>
    <div class="honours" data-render="honours"></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <div><div class="kicker" data-reveal>07 &nbsp; Latest</div><h2 class="h-lg split">News</h2></div>
      <a class="btn small ghost" href="news.html" data-reveal>All news <span class="ico">{ARROW}</span></a>
    </div>
    <div class="news-grid" data-render="news" data-limit="2" data-soon="1"></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="cta-band" data-reveal="zoom">
      <div class="kicker">Recruiting</div>
      <h2 class="h-xl split" style="max-width:900px">Ready for the <span class="grad">next challenge</span></h2>
      <p class="lead" style="margin-top:20px">Clubs, coaches and universities can reach Stephanie directly. Her CV and full highlight reel are one click away.</p>
      <div class="hero-ctas">
        <a class="btn" href="contact.html">Get in touch <span class="ico">{ARROW}</span></a>
        <a class="btn ghost" href="cv.html">View CV <span class="ico">{ARROW}</span></a>
      </div>
    </div>
  </div>
</section>
"""
page("index.html", "home", "Stephanie Reyes | Center Midfield",
     "Stephanie Reyes, box to box center midfielder and captain at i2i International Soccer Academy. Highlights, profile, stats and CV.", home)

# ------------------------------------------------------------------ PROFILE
pitch = """
<svg class="pitch-svg" viewBox="0 0 600 390" role="img" aria-label="Position map, center midfield, box to box">
  <defs>
    <radialGradient id="heat" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#e8262f" stop-opacity=".75"/><stop offset=".45" stop-color="#e8262f" stop-opacity=".3"/><stop offset="1" stop-color="#4a9be0" stop-opacity="0"/></radialGradient>
    <marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#9fd0ff"/></marker>
  </defs>
  <rect x="0" y="0" width="600" height="390" rx="14" fill="rgba(74,155,224,.06)"/>
  <g class="heat"><ellipse cx="300" cy="195" rx="190" ry="120" fill="url(#heat)"/><ellipse cx="420" cy="170" rx="80" ry="60" fill="url(#heat)" opacity=".6"/><ellipse cx="190" cy="220" rx="70" ry="55" fill="url(#heat)" opacity=".5"/></g>
  <rect class="ln" x="15" y="15" width="570" height="360" rx="4"/>
  <line class="ln" x1="300" y1="15" x2="300" y2="375"/>
  <circle class="ln" cx="300" cy="195" r="52"/>
  <rect class="ln" x="15" y="105" width="85" height="180"/><rect class="ln" x="500" y="105" width="85" height="180"/>
  <rect class="ln" x="15" y="155" width="32" height="80"/><rect class="ln" x="553" y="155" width="32" height="80"/>
  <path class="ln" d="M100 160 A52 52 0 0 1 100 230"/><path class="ln" d="M500 160 A52 52 0 0 0 500 230"/>
  <path class="arrow" d="M285 195 C 230 195 180 200 130 210" stroke="#9fd0ff" stroke-width="2.5" fill="none" marker-end="url(#ah)"/>
  <path class="arrow" d="M315 195 C 380 190 430 180 475 175" stroke="#9fd0ff" stroke-width="2.5" fill="none" marker-end="url(#ah)"/>
  <g class="pl"><circle cx="300" cy="195" r="24" fill="#e8262f" stroke="#fff" stroke-width="3"/><text x="300" y="203" text-anchor="middle" font-family="Barlow Condensed, sans-serif" font-weight="800" font-size="22" fill="#fff">CM</text></g>
  <text x="130" y="245" font-family="Barlow Condensed, sans-serif" font-size="15" letter-spacing="2" fill="#9fd0ff">DEFEND</text>
  <text x="430" y="215" font-family="Barlow Condensed, sans-serif" font-size="15" letter-spacing="2" fill="#9fd0ff">ATTACK</text>
</svg>"""
profile = hero("PROFILE", "Profile", "Player profile", "The <span class='outline'>Midfield</span> engine",
               "Captain, Player of the Year 2025 and a two footed box to box midfielder with experience across the USA and England.",
               cut='<img class="cut" src="assets/img/her_dribble.webp" alt="Stephanie Reyes dribbling" data-reveal="right" data-delay="0.3">') + f"""
<section class="section" style="padding-top:40px">
  <div class="wrap two">
    <div>
      <div class="kicker" data-reveal>About</div>
      <h2 class="h-lg split">Who she is</h2>
      <p class="lead" data-reveal data-bind="bio" style="margin-top:24px"></p>
      <div class="facts" data-render="facts"></div>
    </div>
    <div>
      <div class="kicker" data-reveal>Position</div>
      <h2 class="h-lg split">Box to box</h2>
      <div class="pitch-box" data-reveal="zoom" style="margin-top:26px">{pitch}</div>
      <p class="note">Covers the whole pitch. Drops in to collect, drives forward and arrives late in the box.</p>
      <div class="kicker" data-reveal style="margin-top:34px">Languages</div>
      <div style="margin-top:16px" data-render="languages"></div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div><div class="kicker" data-reveal>Strengths</div><h2 class="h-lg split">What she brings</h2></div></div>
    <div class="skills-grid" data-render="skills"></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <div><div class="kicker" data-reveal>Career</div><h2 class="h-lg split">Football experience</h2></div>
      <p class="lead" data-reveal style="max-width:420px;margin:0">From the National League in Las Vegas to captaining in England.</p>
    </div>
    <div class="timeline" data-render="timeline"></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="cta-band" data-reveal="zoom">
      <h2 class="h-lg split">See it on the pitch</h2>
      <div class="hero-ctas">
        <a class="btn" href="highlights.html">Watch highlights <span class="ico">{ARROW}</span></a>
        <a class="btn ghost" href="cv.html">View CV <span class="ico">{ARROW}</span></a>
      </div>
    </div>
  </div>
</section>
"""
page("profile.html", "profile", "Profile | Stephanie Reyes", "Player profile of Stephanie Reyes, center midfielder and captain.", profile)

# ------------------------------------------------------------------ HIGHLIGHTS
hl = hero("REEL", "Highlights", "Highlight reel 2025/26", "Every <span class='outline'>touch</span> tracked",
          "Twenty four clips of shooting, passing and defending. Pick a section to jump straight to it.") + f"""
<section class="section" style="padding-top:20px">
  <div class="wrap">
    <div class="player" data-reveal="zoom">
      <video data-main-video controls playsinline preload="metadata" poster="poster.jpg" src="Stephanie_Reyes_Highlights.mp4"></video>
    </div>
    <div class="ch-list" data-render="chapters"></div>
    <div class="hero-ctas" data-reveal>
      <a class="btn" data-href="player.fullDownload" href="#">Download full 1080p <span class="ico">{DOWN}</span></a>
      <a class="btn ghost" href="Stephanie_Reyes_Highlights.mp4" download>Download web version <span class="ico">{DOWN}</span></a>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head">
      <div><div class="kicker" data-reveal>Clips</div><h2 class="h-lg split">Single moments</h2></div>
      <p class="lead" data-reveal style="max-width:420px;margin:0">Individual goals, assists and match clips. New ones are added through the season.</p>
    </div>
    <div class="clip-grid" data-render="clips"></div>
  </div>
</section>
"""
page("highlights.html", "highlights", "Highlights | Stephanie Reyes", "Watch and download the Stephanie Reyes highlight reel.", hl)

# ------------------------------------------------------------------ GALLERY
gal = hero("GALLERY", "Gallery", "Photos", "Moments in <span class='outline'>frame</span>",
           "Match day, training and silverware. Click any photo to open it full size.") + """
<section class="section" style="padding-top:10px">
  <div class="wrap">
    <div class="filters" data-render-filters data-reveal style="margin-bottom:34px"></div>
    <div class="masonry" data-render="gallery"></div>
  </div>
</section>
"""
page("gallery.html", "gallery", "Gallery | Stephanie Reyes", "Photos of Stephanie Reyes in match and training.", gal)

# ------------------------------------------------------------------ STATS
stats = hero("STATS", "Stats", "Numbers", "Data and <span class='outline'>honours</span>",
             "Tracked match data, awards and season by season numbers.") + """
<section class="section" style="padding-top:20px">
  <div class="wrap">
    <div class="stats" data-render="stats"></div>
    <p class="note" data-reveal>Distance and speed from GPS tracked matches.</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div><div class="kicker" data-reveal>Honours</div><h2 class="h-lg split">Silverware and awards</h2></div></div>
    <div class="honours" data-render="honours"></div>
  </div>
</section>

<section class="section" style="padding-top:0" data-hide-empty>
  <div class="wrap two">
    <div><div class="kicker" data-reveal>Attributes</div><h2 class="h-lg split">Player ratings</h2></div>
    <div class="bars" data-render="attributes"></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div><div class="kicker" data-reveal>Season by season</div><h2 class="h-lg split">Match record</h2></div></div>
    <div class="table-wrap" data-reveal data-render="seasons"></div>
    <p class="note" data-reveal>Season numbers are being collected and will be added soon.</p>
  </div>
</section>
"""
page("stats.html", "stats", "Stats | Stephanie Reyes", "Stats, honours and season record of Stephanie Reyes.", stats)

# ------------------------------------------------------------------ NEWS
news = hero("NEWS", "News", "Updates", "Latest <span class='outline'>news</span>",
            "Match reports, awards and announcements.") + """
<section class="section" style="padding-top:20px">
  <div class="wrap">
    <div class="news-grid" data-render="news" data-featured data-soon="2"></div>
  </div>
</section>
"""
page("news.html", "news", "News | Stephanie Reyes", "News and updates from Stephanie Reyes.", news)

# ------------------------------------------------------------------ CV
cv = hero("CV", "CV", "Football CV", "The one <span class='outline'>page</span> CV",
          "Everything a coach needs on one page: profile, experience, stats, skills and contact.") + f"""
<section class="section" style="padding-top:20px">
  <div class="wrap two" style="align-items:center">
    <div class="cv-stage" data-reveal="zoom">
      <a class="cv-paper" href="assets/docs/Stephanie_Reyes_CV.pdf" target="_blank" rel="noopener">
        <img src="assets/img/cv_preview.webp" alt="Stephanie Reyes football CV" loading="lazy">
      </a>
    </div>
    <div>
      <div class="kicker" data-reveal>Download</div>
      <h2 class="h-lg split">Take it with you</h2>
      <p class="lead" data-reveal style="margin-top:20px">Print ready PDF for emails and applications, or a high resolution image for sharing on WhatsApp and social media.</p>
      <div class="dl-list">
        <a class="dl" data-href="player.cvPdf" href="#" download data-reveal data-delay="0.1"><span class="ft">PDF</span><div><b>CV as PDF</b><span>A4, print ready</span></div><span class="arr">{DOWN}</span></a>
        <a class="dl" data-href="player.cvJpg" href="#" download data-reveal data-delay="0.2"><span class="ft">JPG</span><div><b>CV as image</b><span>2382 x 3369, for sharing</span></div><span class="arr">{DOWN}</span></a>
        <a class="dl" href="highlights.html" data-reveal data-delay="0.3"><span class="ft">MP4</span><div><b>Highlight reel</b><span>Watch or download</span></div><span class="arr">{ARROW}</span></a>
      </div>
    </div>
  </div>
</section>
"""
page("cv.html", "cv", "CV | Stephanie Reyes", "Download the football CV of Stephanie Reyes.", cv)

# ------------------------------------------------------------------ CONTACT
contact = hero("CONTACT", "Contact", "Get in touch", "Let us <span class='outline'>talk</span>",
               "For clubs, coaches, scouts and universities. Stephanie replies to every message.") + f"""
<section class="section" style="padding-top:20px">
  <div class="wrap">
    <div class="contact-cards" data-render="contact"></div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap two">
    <div>
      <div class="kicker" data-reveal>Message</div>
      <h2 class="h-lg split">Send an enquiry</h2>
      <p class="lead" data-reveal style="margin-top:20px">Fill this in and it opens a ready made email in your mail app.</p>
      <div class="facts" style="grid-template-columns:1fr" >
        <div class="fact" data-reveal><div class="l">Based in</div><div class="v" data-bind="player.location"></div></div>
        <div class="fact" data-reveal data-delay="0.1"><div class="l">Current club</div><div class="v" style="font-size:20px" data-bind="player.club"></div></div>
      </div>
    </div>
    <form class="form" data-mail-form data-reveal>
      <div class="field"><input id="f-name" name="name" placeholder=" " required><label for="f-name">Your name</label></div>
      <div class="field"><input id="f-org" name="org" placeholder=" "><label for="f-org">Club or school</label></div>
      <div class="field full"><input id="f-email" name="email" type="email" placeholder=" " required><label for="f-email">Your email</label></div>
      <div class="field full"><textarea id="f-msg" name="msg" placeholder=" " required></textarea><label for="f-msg">Message</label></div>
      <div class="field full"><button class="btn" type="submit">Send message <span class="ico">{ARROW}</span></button>
      <p class="note" data-form-ok hidden>Your mail app should now be open with the message ready to send.</p></div>
    </form>
  </div>
</section>
"""
page("contact.html", "contact", "Contact | Stephanie Reyes", "Contact Stephanie Reyes by email or WhatsApp.", contact)

# ------------------------------------------------------------------ 404
nf = f"""
<section class="nf">
  <div class="wrap">
    <div class="big">4<span style="position:relative;display:inline-block">0<span class="ball"></span></span>4</div>
    <h1 class="h-lg split" data-manual>Off target</h1>
    <p class="lead" style="margin:18px auto 30px">This page went wide. Head back to the home page.</p>
    <a class="btn" href="index.html">Back home <span class="ico">{ARROW}</span></a>
  </div>
</section>
"""
page("404.html", "404", "Page not found | Stephanie Reyes", "Page not found.", nf,
     base='<base href="/stephanie-reyes-highlights/">\n')
