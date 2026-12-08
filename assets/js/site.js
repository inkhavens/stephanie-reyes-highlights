/* ==========================================================================
   Stephanie Reyes | site engine
   Builds the header, footer and every list from data.js, then runs the
   animations. Pages only hold layout and data-render hooks.
   ========================================================================== */
(function () {
  "use strict";
  var SR = window.SR || {}, P = SR.player || {};
  var root = document.documentElement;
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  var page = document.body.getAttribute("data-page") || "";

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function frag(html) { var t = document.createElement("template"); t.innerHTML = html.trim(); return t.content; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function fmtTime(t) { t = Math.floor(t); return Math.floor(t / 60) + ":" + String(t % 60).padStart(2, "0"); }
  function get(path) { return path.split(".").reduce(function (o, k) { return o == null ? o : o[k]; }, SR); }

  var ARROW = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  var DOWN = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v14M6 12l6 6 6-6"/></svg>';
  var PLAY = '<svg viewBox="0 0 24 24" fill="#fff"><path d="M7 4.5v15a1 1 0 0 0 1.5.86l12.5-7.5a1 1 0 0 0 0-1.72L8.5 3.64A1 1 0 0 0 7 4.5z"/></svg>';
  var CUP = '<svg width="34" height="34" viewBox="0 0 24 24" fill="currentColor"><path d="M7 3h10v2h3v3a4 4 0 0 1-4 4h-.3A5 5 0 0 1 13 14.9V17h3v3H8v-3h3v-2.1A5 5 0 0 1 8.3 12H8a4 4 0 0 1-4-4V5h3V3zm10 4v3a2 2 0 0 0 1-1.7V7h-1zM6 7v1.3A2 2 0 0 0 7 10V7H6z"/></svg>';
  var MAIL = '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>';
  var WA = '<svg width="28" height="28" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18a8 8 0 0 1-4.1-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1 1 12 20zm4.4-6c-.2-.1-1.4-.7-1.6-.8s-.4-.1-.5.1l-.7.9c-.1.2-.3.2-.5.1a6.6 6.6 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.7-1.7c-.2-.5-.4-.4-.5-.4h-.5a.9.9 0 0 0-.7.3 2.8 2.8 0 0 0-.9 2.1 4.9 4.9 0 0 0 1 2.6 11.2 11.2 0 0 0 4.3 3.8c1.6.7 2.2.7 3 .6a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3z"/></svg>';

  var NAV = [
    ["index.html", "Home", "home"], ["profile.html", "Profile", "profile"], ["highlights.html", "Highlights", "highlights"],
    ["gallery.html", "Gallery", "gallery"], ["stats.html", "Stats", "stats"], ["news.html", "News", "news"],
    ["cv.html", "CV", "cv"], ["contact.html", "Contact", "contact"]
  ];

  /* ------------------------------------------------------------------
     1. Shared chrome: header, menu, footer, loader, wipe
     ------------------------------------------------------------------ */
  function buildChrome() {
    var links = NAV.filter(function (n) { return n[2] !== "contact"; }).map(function (n) {
      return '<a href="' + n[0] + '"' + (n[2] === page ? ' class="active"' : "") + ">" + n[1] + "</a>";
    }).join("");
    var mlinks = NAV.map(function (n, i) {
      return '<a href="' + n[0] + '"' + (n[2] === page ? ' class="active"' : "") + ' style="transition-delay:' + (0.15 + i * 0.05) + 's"><small>0' + (i + 1) + "</small>" + n[1] + "</a>";
    }).join("");

    document.body.prepend(frag(
      '<div class="bg-fixed"></div>' +
      '<div class="progress"></div>' +
      '<div class="wipe"><i></i><i></i><i></i><i></i></div>' +
      '<header class="site-head"><div class="wrap">' +
        '<a class="brand" href="index.html">STEPHANIE <b>REYES</b></a>' +
        '<nav class="nav">' + links + "</nav>" +
        '<a class="btn small head-cta" href="contact.html">Contact <span class="ico">' + ARROW + "</span></a>" +
        '<button class="burger" aria-label="Open menu"><i></i><i></i><i></i></button>' +
      "</div></header>" +
      '<div class="mobile-menu">' + mlinks +
        '<div class="mm-foot">' + esc(P.position) + ", " + esc(P.club) + "<br>" + esc(P.email) + "</div></div>"
    ));

    var main = $("main") || document.body;
    main.after(frag(
      '<footer class="site-foot"><div class="wrap">' +
        '<div class="huge" data-reveal>Stephanie Reyes</div>' +
        '<div class="foot-grid">' +
          '<div><h4>Center Midfield</h4><p style="margin:0;max-width:380px;color:var(--muted)">Captain and Player of the Year 2025 at ' + esc(P.club) + ". Mexican and American. Open to new opportunities.</p>" +
          '<div class="foot-logos"><img src="assets/img/logos/i2i_logo_white.webp" alt="i2i" loading="lazy"><img src="assets/img/logos/nu_logo_white.webp" alt="Northumbria" loading="lazy"><img class="flag" src="assets/img/logos/flag_mx.svg" alt="Mexico" style="height:22px"><img class="flag" src="assets/img/logos/flag_us.svg" alt="USA" style="height:22px"></div></div>' +
          "<div><h4>Pages</h4>" + NAV.map(function (n) { return '<a href="' + n[0] + '">' + n[1] + "</a>"; }).join("") + "</div>" +
          "<div><h4>Contact</h4>" +
            '<a href="mailto:' + esc(P.email) + '">' + esc(P.email) + "</a>" +
            '<a href="' + esc(P.whatsappLink) + '" target="_blank" rel="noopener">WhatsApp ' + esc(P.whatsapp) + "</a>" +
            '<a href="' + esc(P.cvPdf) + '" download>Download CV</a>' +
            '<a href="' + esc(P.fullDownload) + '">Download highlights 1080p</a>' +
          "</div>" +
        "</div>" +
        '<div class="foot-base"><span>&copy; ' + new Date().getFullYear() + " Stephanie Reyes. All rights reserved.</span>" +
        '<button class="to-top">Back to top &uarr;</button></div>' +
      "</div></footer>"
    ));

    $(".burger").addEventListener("click", function () {
      document.body.classList.toggle("menu-open");
      this.setAttribute("aria-label", document.body.classList.contains("menu-open") ? "Close menu" : "Open menu");
    });
    $(".to-top").addEventListener("click", function () { window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" }); });
  }

  /* loader on the first page of a visit, a colour wipe between pages */
  function intro(done) {
    var wipe = $(".wipe");
    if (root.classList.contains("intro")) {
      sessionStorage.setItem("sr-seen", "1");
      var l = frag('<div class="loader"><div class="panel top"></div><div class="panel bottom"></div><div class="mark">' +
        '<div class="lname">STEPHANIE <b>REYES</b></div>' +
        '<div class="count">LOADING <span>0</span></div><div class="bar"><i></i></div></div></div>');
      document.body.appendChild(l);
      root.classList.remove("intro");
      var loader = $(".loader"), num = $(".loader .count span"), bar = $(".loader .bar i"), t0 = performance.now(), dur = 1500;
      (function tick(now) {
        var p = clamp((now - t0) / dur, 0, 1), e = 1 - Math.pow(1 - p, 3);
        num.textContent = Math.round(e * 100); bar.style.width = e * 100 + "%";
        if (p < 1) return requestAnimationFrame(tick);
        setTimeout(function () {
          loader.classList.add("done"); done();
          setTimeout(function () { loader.classList.add("gone"); }, 1100);
        }, 180);
      })(t0);
    } else if (root.classList.contains("arrive")) {
      wipe.classList.add("in", "out");
      $$("i", wipe).forEach(function (i) { i.style.transition = "none"; });
      root.classList.remove("arrive");
      wipe.offsetHeight;
      $$("i", wipe).forEach(function (i) { i.style.transition = ""; });
      requestAnimationFrame(function () { wipe.classList.remove("in"); done(); });
      setTimeout(function () { wipe.classList.remove("out"); }, 900);
    } else { done(); }

    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a");
      if (!a || reduce || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === "_blank" || a.hasAttribute("download")) return;
      var href = a.getAttribute("href") || "";
      if (!/\.html(\?.*)?$/.test(href) || /^https?:/.test(href)) return;
      e.preventDefault();
      document.body.classList.remove("menu-open");
      sessionStorage.setItem("sr-wipe", "1");
      wipe.classList.remove("out"); wipe.classList.add("in");
      setTimeout(function () { location.href = href; }, 620);
    });
    window.addEventListener("pageshow", function (e) { if (e.persisted) wipe.classList.remove("in", "out"); });
  }

  /* ------------------------------------------------------------------
     2. Renderers: every list on the site comes from data.js
     ------------------------------------------------------------------ */
  var R = {};

  R.badges = function (el) {
    var h = (SR.honours || []).slice(0, 2).map(function (x) {
      var ic = x.icon === "star" ? "&#9733;" : x.icon === "c" ? "C" : "&#9733;";
      return '<span class="badge ' + (x.tone === "gold" ? "gold" : "") + '"><span class="i">' + ic + "</span>" + esc(x.title) + (x.sub && /^\d{4}$/.test(x.sub) ? " " + esc(x.sub) : "") + "</span>";
    }).join("");
    el.innerHTML = h +
      '<span class="badge red"><span class="i">&#9733;</span>BUCS Northern Conference champions</span>' +
      '<span class="badge"><img class="flag" src="assets/img/logos/flag_mx.svg" alt=""><img class="flag" src="assets/img/logos/flag_us.svg" alt="">Mexican and American</span>';
  };

  R.stats = function (el) {
    el.innerHTML = (SR.stats || []).map(function (s, i) {
      return '<div class="stat" data-reveal data-delay="' + i * 0.1 + '"><span class="glow"></span>' +
        '<div class="v"><span data-count="' + s.value + '" data-dec="' + (s.decimals || 0) + '">0</span>' + (s.unit ? "<small>" + esc(s.unit) + "</small>" : "") + "</div>" +
        '<div class="l">' + esc(s.label) + '</div><div class="s">' + esc(s.sub || "") + "</div></div>";
    }).join("");
  };

  R.honours = function (el) {
    el.innerHTML = (SR.honours || []).map(function (x, i) {
      var ic = x.icon === "star" ? "&#9733;" : x.icon === "c" ? "C" : CUP;
      return '<div class="honour ' + esc(x.tone) + '" data-reveal data-delay="' + i * 0.12 + '">' +
        '<span class="ghost-num">0' + (i + 1) + '</span><div class="medal">' + ic + "</div>" +
        '<div class="t">' + esc(x.title) + '</div><div class="s">' + esc(x.sub) + "</div></div>";
    }).join("");
  };

  R.journey = function (el) {
    el.innerHTML = (SR.clubs || []).map(function (c) {
      return '<article class="club-card' + (c.current ? " now" : "") + '">' +
        '<div class="yr">' + esc(String(c.years).split(" ")[0]) + "</div>" +
        '<div class="logo"><img src="' + esc(c.logo) + '" alt="' + esc(c.name) + ' crest" loading="lazy"></div>' +
        '<div class="name">' + esc(c.name) + '</div><div class="lg">' + esc(c.league) + ", " + esc(c.country) + "<br>" + esc(c.years) + "</div>" +
        (c.notes ? '<div class="note">' + esc(c.notes) + "</div>" : '<div class="note">&nbsp;</div>') +
        '<img class="bigbg" src="' + esc(c.logo) + '" alt="" loading="lazy"></article>';
    }).join("");
  };

  R.timeline = function (el) {
    el.innerHTML = '<div class="rail"><i></i></div>' + (SR.clubs || []).map(function (c, i) {
      return '<div class="t-item' + (c.current ? " now" : "") + '" data-reveal="right" data-delay="' + i * 0.08 + '">' +
        '<img src="' + esc(c.logo) + '" alt="" loading="lazy"><div><h3>' + esc(c.name) + "</h3><p>" + esc(c.league) + ", " + esc(c.country) +
        (c.notes ? ". " + esc(c.notes) : "") + '</p></div><span class="yr">' + esc(c.years).toUpperCase() + "</span></div>";
    }).join("");
  };

  R.skills = function (el) {
    el.innerHTML = (SR.skills || []).map(function (s, i) {
      return '<div class="skill" data-reveal data-delay="' + (i % 3) * 0.1 + '"><div class="n">0' + (i + 1) + "</div><h3>" + esc(s.name) + "</h3><p>" + esc(s.text) + "</p></div>";
    }).join("");
  };

  R.languages = function (el) {
    el.innerHTML = (SR.languages || []).map(function (l) {
      var pips = ""; for (var i = 0; i < 5; i++) pips += "<i" + (i < l.dots ? ' class="on"' : "") + "></i>";
      return '<div class="lang" data-reveal><div><b>' + esc(l.name) + "</b><span>" + esc(l.level) + '</span></div><div class="pips">' + pips + "</div></div>";
    }).join("");
  };

  R.facts = function (el) {
    var flags = '<img src="assets/img/logos/flag_mx.svg" alt="Mexico"><img src="assets/img/logos/flag_us.svg" alt="USA">';
    var f = [["Position", P.position], ["Role", P.role + ", Captain"], ["Club", "i2i Academy"], ["Based in", P.location],
      ["Nationality", flags + " MEX and USA"], ["Languages", (SR.languages || []).map(function (l) { return l.name; }).join(" and ")]];
    el.innerHTML = f.map(function (x, i) {
      return '<div class="fact" data-reveal data-delay="' + i * 0.06 + '"><div class="l">' + x[0] + '</div><div class="v">' + (i === 4 ? x[1] : esc(x[1])) + "</div></div>";
    }).join("");
  };

  R.chips = function (el) {
    el.innerHTML = (SR.chapters || []).map(function (c) {
      return '<button class="chip" data-video-open data-t="' + c.t + '"><b>' + fmtTime(c.t) + "</b>" + esc(c.label) + "</button>";
    }).join("");
  };

  R.chapters = function (el) {
    el.innerHTML = (SR.chapters || []).map(function (c, i) {
      return '<button class="ch-btn" data-t="' + c.t + '" data-i="' + i + '"><div class="t">' + fmtTime(c.t) + '</div><div class="n">' + esc(c.label) + '</div><div class="d">' + esc(c.desc) + '</div><span class="fill"></span></button>';
    }).join("");
  };

  R.clips = function (el) {
    var clips = SR.clips || [];
    var html = clips.map(function (c) {
      return '<div class="clip" data-reveal><video src="' + esc(c.src) + '"' + (c.poster ? ' poster="' + esc(c.poster) + '"' : "") + ' muted loop playsinline preload="metadata"></video>' +
        '<div class="meta"><span class="tag">' + esc(c.tag || "Clip") + "</span><h3>" + esc(c.title) + '</h3><div class="note" style="margin:4px 0 0">' + esc(c.date || "") + "</div></div></div>";
    }).join("");
    var soon = Math.max(3 - clips.length % 3, clips.length ? 0 : 3);
    if (clips.length % 3 === 0 && clips.length) soon = 0;
    for (var i = 0; i < soon; i++) html += '<div class="clip soon" data-reveal data-delay="' + i * 0.1 + '"><div><div class="plus">+</div><p>New clip coming soon</p></div></div>';
    el.innerHTML = html;
    $$(".clip video", el).forEach(function (v) {
      var c = v.parentNode;
      c.addEventListener("mouseenter", function () { v.play().catch(function () {}); });
      c.addEventListener("mouseleave", function () { v.pause(); });
      c.addEventListener("click", function () { v.muted = false; if (v.requestFullscreen) v.requestFullscreen(); v.play(); });
    });
  };

  R.mosaic = function (el) {
    var keys = (el.getAttribute("data-keys") || "sunset,dribble,trophy,strike").split(","), cls = ["a", "b", "c", "d"];
    el.innerHTML = keys.map(function (k, i) {
      var g = (SR.gallery || []).filter(function (x) { return x.key === k; })[0] || { caption: "" };
      return '<figure class="' + cls[i] + ' mask-reveal" data-delay="' + i * 0.12 + '"><a href="gallery.html"><img src="assets/img/gallery/' + k + (i === 0 ? "" : "_s") + '.webp" alt="' + esc(g.caption) + '" loading="lazy"></a><figcaption>' + esc(g.caption) + "</figcaption></figure>";
    }).join("");
  };

  R.gallery = function (el) {
    var items = SR.gallery || [];
    el.innerHTML = items.map(function (g, i) {
      return '<figure data-cat="' + esc(g.cat) + '" data-i="' + i + '" data-reveal data-delay="' + (i % 3) * 0.08 + '">' +
        '<img src="assets/img/gallery/' + esc(g.key) + '_s.webp" width="' + g.w + '" height="' + g.h + '" alt="' + esc(g.caption) + '" loading="lazy"><figcaption>' + esc(g.caption) + "</figcaption></figure>";
    }).join("");
    var filters = $("[data-render-filters]");
    if (filters) {
      var cats = ["all", "match", "training", "honours"];
      filters.innerHTML = cats.map(function (c, i) {
        var n = c === "all" ? items.length : items.filter(function (g) { return g.cat === c; }).length;
        return '<button data-f="' + c + '"' + (i === 0 ? ' class="active"' : "") + ">" + c + "<sup>" + n + "</sup></button>";
      }).join("");
      filters.addEventListener("click", function (e) {
        var b = e.target.closest("button"); if (!b) return;
        $$("button", filters).forEach(function (x) { x.classList.toggle("active", x === b); });
        var f = b.getAttribute("data-f");
        $$("figure", el).forEach(function (fig, i) {
          var show = f === "all" || fig.getAttribute("data-cat") === f;
          fig.classList.toggle("hidden", !show);
          if (show) { fig.classList.remove("in"); fig.style.transitionDelay = (i % 6) * 0.05 + "s"; requestAnimationFrame(function () { requestAnimationFrame(function () { fig.classList.add("in"); }); }); }
        });
      });
    }
    lightbox(el, items);
  };

  R.news = function (el) {
    var list = SR.news || [], limit = +el.getAttribute("data-limit") || list.length, featured = el.hasAttribute("data-featured");
    var html = list.slice(0, limit).map(function (n, i) {
      var tagOpen = n.link ? '<a class="post' : '<div class="post';
      return tagOpen + (featured && i === 0 ? " featured" : "") + '"' + (n.link ? ' href="' + esc(n.link) + '"' : "") + ' data-reveal data-delay="' + (i % 3) * 0.1 + '">' +
        (n.image ? '<div class="img"><img src="' + esc(n.image) + '" alt="" loading="lazy"></div>' : "") +
        '<div class="body"><div class="meta"><span class="tag">' + esc(n.tag) + "</span>" + esc(n.date) + "</div><h3>" + esc(n.title) + "</h3><p>" + esc(n.text) + "</p></div>" +
        (n.link ? "</a>" : "</div>");
    }).join("");
    var soon = +el.getAttribute("data-soon") || 0;
    for (var i = 0; i < soon; i++) html += '<div class="post soon" data-reveal data-delay="' + i * 0.1 + '"><div class="body"><div class="plus">+</div><h3>More news soon</h3><p>Match reports and updates land here.</p></div></div>';
    el.innerHTML = html;
  };

  R.seasons = function (el) {
    var cols = [["season", "Season"], ["club", "Club"], ["apps", "Apps"], ["goals", "Goals"], ["assists", "Assists"], ["minutes", "Minutes"]];
    el.innerHTML = '<table class="seasons"><thead><tr>' + cols.map(function (c) { return "<th>" + c[1] + "</th>"; }).join("") + "</tr></thead><tbody>" +
      (SR.seasons || []).map(function (s) {
        return "<tr>" + cols.map(function (c, i) {
          var v = s[c[0]];
          if (v == null) return '<td class="n"><span class="dash">TBC</span></td>';
          return "<td" + (i > 1 ? ' class="n"' : i === 0 ? ' class="n"' : "") + ">" + (i > 1 ? '<span data-count="' + v + '">0</span>' : esc(v)) + "</td>";
        }).join("") + "</tr>";
      }).join("") + "</tbody></table>";
  };

  R.attributes = function (el) {
    var a = SR.attributes || [];
    if (!a.length) { var box = el.closest("[data-hide-empty]"); if (box) box.style.display = "none"; return; }
    el.innerHTML = a.map(function (x, i) {
      return '<div class="row"><div class="top"><span>' + esc(x.name) + "</span><b>" + x.value + '</b></div><div class="track' + (i % 3 === 2 ? " red" : "") + '"><i data-w="' + x.value + '"></i></div></div>';
    }).join("");
  };

  R.contact = function (el) {
    el.innerHTML =
      '<a class="c-card" href="mailto:' + esc(P.email) + '" data-reveal><div class="ic">' + MAIL + '</div><div class="l">Email</div><div class="v">' + esc(P.email) + '</div><span class="go">&rarr;</span></a>' +
      '<a class="c-card" href="' + esc(P.whatsappLink) + '" target="_blank" rel="noopener" data-reveal data-delay="0.1"><div class="ic">' + WA + '</div><div class="l">WhatsApp</div><div class="v">' + esc(P.whatsapp) + '</div><span class="go">&rarr;</span></a>';
  };

  function bindData() {
    $$("[data-bind]").forEach(function (el) { var v = get(el.getAttribute("data-bind")); if (v != null) el.textContent = v; });
    $$("[data-href]").forEach(function (el) { var v = get(el.getAttribute("data-href")); if (v != null) el.setAttribute("href", v); });
    $$("[data-render]").forEach(function (el) { var f = R[el.getAttribute("data-render")]; if (f) f(el); });
  }

  /* ------------------------------------------------------------------
     3. Lightbox and video modal
     ------------------------------------------------------------------ */
  function lightbox(grid, items) {
    var lb = frag('<div class="lightbox" role="dialog" aria-label="Photo viewer"><button class="lb-close" aria-label="Close">&times;</button><button class="lb-btn lb-prev" aria-label="Previous">&larr;</button><img alt=""><button class="lb-btn lb-next" aria-label="Next">&rarr;</button><div class="cap"><span></span><b></b></div></div>');
    document.body.appendChild(lb); lb = $(".lightbox");
    var img = $("img", lb), idx = 0;
    function visible() { return $$("figure:not(.hidden)", grid).map(function (f) { return +f.getAttribute("data-i"); }); }
    function show(i) {
      var g = items[i]; idx = i;
      img.style.opacity = 0;
      var n = new Image(); n.onload = function () { img.src = n.src; img.style.opacity = 1; }; n.src = "assets/img/gallery/" + g.key + ".webp";
      $(".cap span", lb).textContent = String(visible().indexOf(i) + 1).padStart(2, "0") + " / " + String(visible().length).padStart(2, "0");
      $(".cap b", lb).textContent = g.caption;
    }
    function step(d) { var v = visible(), p = v.indexOf(idx); show(v[(p + d + v.length) % v.length]); }
    function close() { lb.classList.remove("open"); document.body.style.overflow = ""; }
    img.style.transition = "opacity .3s, transform .5s var(--ease)";
    grid.addEventListener("click", function (e) { var f = e.target.closest("figure"); if (!f) return; show(+f.getAttribute("data-i")); lb.classList.add("open"); document.body.style.overflow = "hidden"; });
    $(".lb-prev", lb).onclick = function () { step(-1); };
    $(".lb-next", lb).onclick = function () { step(1); };
    $(".lb-close", lb).onclick = close;
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close(); if (e.key === "ArrowRight") step(1); if (e.key === "ArrowLeft") step(-1);
    });
    var sx = 0;
    lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) { var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1); });
  }

  function videoModal() {
    if (!$("[data-video-open]")) return;
    document.body.appendChild(frag('<div class="vmodal" role="dialog" aria-label="Highlight reel"><button class="lb-close" aria-label="Close">&times;</button><div class="box"><video controls playsinline preload="none" poster="' + esc(P.poster) + '"></video><div class="chapters" data-modal-ch></div></div></div>'));
    var m = $(".vmodal"), v = $("video", m), chWrap = $("[data-modal-ch]", m);
    chWrap.innerHTML = (SR.chapters || []).map(function (c) { return '<button class="chip" data-t="' + c.t + '"><b>' + fmtTime(c.t) + "</b>" + esc(c.label) + "</button>"; }).join("");
    function open(t) {
      if (!v.getAttribute("src")) v.src = P.video;
      m.classList.add("open"); document.body.style.overflow = "hidden";
      var go = function () { v.currentTime = t || 0; v.play().catch(function () {}); };
      if (v.readyState > 0) go(); else v.addEventListener("loadedmetadata", go, { once: true });
    }
    function close() { m.classList.remove("open"); v.pause(); document.body.style.overflow = ""; }
    document.addEventListener("click", function (e) {
      var b = e.target.closest("[data-video-open]"); if (b) { e.preventDefault(); open(+b.getAttribute("data-t") || 0); }
    });
    chWrap.addEventListener("click", function (e) { var b = e.target.closest(".chip"); if (b) { v.currentTime = +b.getAttribute("data-t"); v.play(); } });
    v.addEventListener("timeupdate", function () { markChapter($$(".chip", chWrap), v.currentTime); });
    $(".lb-close", m).onclick = close;
    m.addEventListener("click", function (e) { if (e.target === m) close(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && m.classList.contains("open")) close(); });
  }

  function markChapter(btns, t) {
    var ch = SR.chapters || [], cur = 0;
    ch.forEach(function (c, i) { if (t >= c.t) cur = i; });
    btns.forEach(function (b, i) { b.classList.toggle("active", i === cur); });
    return cur;
  }

  /* highlights page player with chapter buttons that fill as it plays */
  function mainPlayer() {
    var v = $("[data-main-video]"), list = $("[data-render='chapters']");
    if (!v || !list) return;
    var btns = $$(".ch-btn", list), ch = SR.chapters || [];
    list.addEventListener("click", function (e) {
      var b = e.target.closest(".ch-btn"); if (!b) return;
      var t = +b.getAttribute("data-t");
      var go = function () { v.currentTime = t; v.play().catch(function () {}); };
      if (v.readyState > 0) go(); else { v.addEventListener("loadedmetadata", go, { once: true }); v.load(); }
      v.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" });
    });
    v.addEventListener("timeupdate", function () {
      var t = v.currentTime, cur = markChapter(btns, t);
      btns.forEach(function (b, i) {
        var s = ch[i].t, e = i + 1 < ch.length ? ch[i + 1].t : (v.duration || s + 1);
        $(".fill", b).style.width = (i < cur ? 100 : i === cur ? clamp((t - s) / (e - s), 0, 1) * 100 : 0) + "%";
      });
    });
  }

  /* ------------------------------------------------------------------
     4. Text effects
     ------------------------------------------------------------------ */
  function splitText(el) {
    var n = 0, step = +(el.getAttribute("data-stagger") || 0.035), base = +(el.getAttribute("data-delay") || 0);
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (c) {
        if (c.nodeType === 3) {
          var parts = c.textContent.split(/(\s+)/), f = document.createDocumentFragment();
          parts.forEach(function (w) {
            if (!w) return;
            if (/^\s+$/.test(w)) { f.appendChild(document.createTextNode(" ")); return; }
            var wd = document.createElement("span"); wd.className = "wd";
            w.split("").forEach(function (ch) {
              var s = document.createElement("span"); s.className = "ch"; s.textContent = ch;
              s.style.transitionDelay = (base + n++ * step).toFixed(3) + "s"; wd.appendChild(s);
            });
            f.appendChild(wd);
          });
          c.parentNode.replaceChild(f, c);
        } else if (c.nodeType === 1 && c.tagName !== "BR") walk(c);
      });
    })(el);
    el.setAttribute("aria-label", el.textContent.replace(/\s+/g, " ").trim());
  }

  function splitWords(el) {
    (function walk(node, cls) {
      Array.prototype.slice.call(node.childNodes).forEach(function (c) {
        if (c.nodeType === 3) {
          var f = document.createDocumentFragment();
          c.textContent.split(/(\s+)/).forEach(function (w) {
            if (!w) return;
            if (/^\s+$/.test(w)) { f.appendChild(document.createTextNode(" ")); return; }
            var s = document.createElement("span"); s.className = "w" + (cls ? " " + cls : ""); s.textContent = w; f.appendChild(s);
          });
          c.parentNode.replaceChild(f, c);
        } else if (c.nodeType === 1) walk(c, c.className || cls);
      });
    })(el, "");
  }

  /* ------------------------------------------------------------------
     5. Reveal, counters, bars
     ------------------------------------------------------------------ */
  function countUp(el) {
    var to = parseFloat(el.getAttribute("data-count")), dec = +(el.getAttribute("data-dec") || 0), t0 = performance.now(), dur = 2000;
    if (reduce) { el.textContent = to.toFixed(dec); return; }
    (function tick(now) {
      var p = clamp((now - t0) / dur, 0, 1), e = p === 1 ? 1 : 1 - Math.pow(2, -10 * p);
      el.textContent = (to * e).toFixed(dec);
      if (p < 1) requestAnimationFrame(tick);
    })(t0);
  }

  function reveals() {
    $$("[data-reveal],.mask-reveal").forEach(function (el) {
      var d = el.getAttribute("data-delay"); if (d && !el.classList.contains("split")) el.style.transitionDelay = d + "s";
    });
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target; el.classList.add("in"); io.unobserve(el);
        /* clip-path hides a masked tile from the observer, so its parent is watched instead */
        if (el.hasAttribute("data-mask-host")) $$(":scope > .mask-reveal", el).forEach(function (m) { m.classList.add("in"); });
        if (el.hasAttribute("data-count")) countUp(el);
        $$("[data-w]", el).forEach(function (i) { i.style.width = i.getAttribute("data-w") + "%"; });
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });
    $$(".mask-reveal").forEach(function (m) { m.parentNode.setAttribute("data-mask-host", ""); });
    $$("[data-reveal],[data-mask-host],.split:not([data-manual]),[data-count],.pitch-svg,.bars").forEach(function (el) { io.observe(el); });
  }

  /* ------------------------------------------------------------------
     6. Mouse position for the hero parallax
     ------------------------------------------------------------------ */
  var mouse = { x: innerWidth / 2, y: innerHeight / 2, nx: 0, ny: 0 };
  function pointer() {
    addEventListener("mousemove", function (e) {
      mouse.x = e.clientX; mouse.y = e.clientY;
      mouse.nx = e.clientX / innerWidth - 0.5; mouse.ny = e.clientY / innerHeight - 0.5;
    }, { passive: true });
  }

  /* ------------------------------------------------------------------
     8. Scroll engine: header, progress, parallax, pinned rail, statement
     ------------------------------------------------------------------ */
  function scrollFx() {
    var head = $(".site-head"), bar = $(".progress"), lastY = scrollY;
    var hero = $(".hero"), layers = $$("[data-depth]");
    var journey = $(".journey"), rail = journey && $(".rail", journey), meter = journey && $(".meter i", journey);
    var tl = $(".timeline"), tlBar = tl && $(".rail i", tl);
    var stWords = $$(".statement .w"), st = $(".statement");
    var para = $$("[data-parallax]");
    var reelV = $(".reel video.bgv");
    var hx = 0, hy = 0;

    function sizeJourney() {
      if (!journey) return;
      if (innerWidth <= 900 || reduce) { journey.style.height = ""; rail.style.transform = ""; return; }
      var extra = rail.scrollWidth - innerWidth;
      journey.style.height = Math.max(extra, 0) + innerHeight + "px";
    }
    sizeJourney(); addEventListener("resize", sizeJourney); addEventListener("load", sizeJourney);

    function frame() {
      var y = scrollY, vh = innerHeight, max = document.documentElement.scrollHeight - vh;
      bar.style.transform = "scaleX(" + (max > 0 ? y / max : 0) + ")";
      head.classList.toggle("solid", y > 40);
      if (!document.body.classList.contains("menu-open")) head.classList.toggle("hide", y > 400 && y > lastY + 2);
      if (y < lastY - 2) head.classList.remove("hide");
      lastY = y;

      if (hero && layers.length && !reduce) {
        hx += (mouse.nx - hx) * 0.06; hy += (mouse.ny - hy) * 0.06;
        var hs = Math.min(y, vh);
        layers.forEach(function (l) {
          var d = +l.getAttribute("data-depth"), s = l.getAttribute("data-scale") || 1;
          l.style.transform = "translate3d(" + (-hx * d * 40) + "px," + (-hy * d * 30 + hs * d * 0.5) + "px,0) scale(" + s + ")";
        });
      }

      if (journey && innerWidth > 900 && !reduce) {
        var r = journey.getBoundingClientRect(), total = journey.offsetHeight - vh;
        var p = total > 0 ? clamp(-r.top / total, 0, 1) : 0;
        rail.style.transform = "translate3d(" + (-p * Math.max(rail.scrollWidth - innerWidth, 0)) + "px,0,0)";
        if (meter) meter.style.width = p * 100 + "%";
      }

      if (tl) {
        var tr = tl.getBoundingClientRect();
        tlBar.style.height = clamp((vh * 0.6 - tr.top) / tr.height, 0, 1) * 100 + "%";
      }

      if (st && stWords.length) {
        var sr = st.getBoundingClientRect(), sp = clamp((vh * 0.85 - sr.top) / (sr.height + vh * 0.35), 0, 1);
        var lit = Math.round(sp * stWords.length * 1.15);
        stWords.forEach(function (w, i) { w.classList.toggle("on", i < lit); });
      }

      if (!reduce) para.forEach(function (el) {
        var r2 = el.getBoundingClientRect(), k = +el.getAttribute("data-parallax");
        el.style.transform = "translate3d(0," + ((r2.top + r2.height / 2 - vh / 2) * k) + "px,0)";
      });

      if (reelV) {
        var rr = reelV.getBoundingClientRect(), vis = rr.bottom > 0 && rr.top < vh;
        if (vis && reelV.paused) reelV.play().catch(function () {}); else if (!vis && !reelV.paused) reelV.pause();
      }
      requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }

  /* ------------------------------------------------------------------
     9. Contact form builds an email (no server needed)
     ------------------------------------------------------------------ */
  function contactForm() {
    var f = $("[data-mail-form]"); if (!f) return;
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(f), subject = "Enquiry for Stephanie Reyes" + (d.get("org") ? " from " + d.get("org") : "");
      var body = "Name: " + d.get("name") + "\nClub or school: " + (d.get("org") || "") + "\nEmail: " + d.get("email") + "\n\n" + d.get("msg");
      location.href = "mailto:" + P.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      var ok = $("[data-form-ok]"); if (ok) ok.hidden = false;
    });
  }

  /* ------------------------------------------------------------------
     Boot
     ------------------------------------------------------------------ */
  buildChrome();
  bindData();
  $$(".split").forEach(splitText);
  $$(".statement p").forEach(splitWords);
  videoModal();
  mainPlayer();
  contactForm();
  pointer();
  scrollFx();
  intro(function () {
    root.classList.add("ready");
    $$(".split[data-manual]").forEach(function (el) { el.classList.add("in"); });
    reveals();
  });
})();
