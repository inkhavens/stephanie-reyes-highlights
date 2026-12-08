/* Small helpers only. Every page works without this file. */
(function () {
  "use strict";

  /* Video section links jump inside the video on the same page */
  var video = document.querySelector("[data-video]");
  var links = document.querySelectorAll(".chapters a[data-t]");
  if (video && links.length) {
    var times = [];
    for (var i = 0; i < links.length; i++) {
      times.push(parseFloat(links[i].getAttribute("data-t")));
      links[i].addEventListener("click", function (ev) {
        ev.preventDefault();
        var t = parseFloat(this.getAttribute("data-t"));
        var go = function () { video.currentTime = t; var p = video.play(); if (p && p.catch) p.catch(function () {}); };
        if (video.readyState > 0) go(); else { video.addEventListener("loadedmetadata", go, { once: true }); video.load(); }
      });
    }
    video.addEventListener("timeupdate", function () {
      var cur = 0;
      for (var j = 0; j < times.length; j++) if (video.currentTime >= times[j]) cur = j;
      for (var k = 0; k < links.length; k++) links[k].classList.toggle("active", k === cur && video.currentTime > 0);
    });
  }

  /* Photo viewer */
  var photos = document.querySelectorAll("a[data-photo]");
  if (photos.length) {
    var box = document.createElement("div");
    box.className = "lightbox";
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-label", "Photo viewer");
    box.innerHTML = '<img alt=""><p></p><button class="close" aria-label="Close">&times;</button><button class="prev" aria-label="Previous photo">&#8249;</button><button class="next" aria-label="Next photo">&#8250;</button>';
    document.body.appendChild(box);
    var img = box.querySelector("img"), cap = box.querySelector("p"), idx = 0;
    var show = function (n) {
      idx = (n + photos.length) % photos.length;
      img.src = photos[idx].getAttribute("href");
      img.alt = photos[idx].getAttribute("data-caption") || "";
      cap.textContent = (idx + 1) + " of " + photos.length + "   " + (photos[idx].getAttribute("data-caption") || "");
    };
    var close = function () { box.classList.remove("open"); document.body.style.overflow = ""; };
    for (var m = 0; m < photos.length; m++) {
      (function (n) {
        photos[n].addEventListener("click", function (ev) { ev.preventDefault(); show(n); box.classList.add("open"); document.body.style.overflow = "hidden"; });
      })(m);
    }
    box.querySelector(".close").addEventListener("click", close);
    box.querySelector(".prev").addEventListener("click", function () { show(idx - 1); });
    box.querySelector(".next").addEventListener("click", function () { show(idx + 1); });
    box.addEventListener("click", function (ev) { if (ev.target === box) close(); });
    document.addEventListener("keydown", function (ev) {
      if (!box.classList.contains("open")) return;
      if (ev.key === "Escape") close();
      if (ev.key === "ArrowRight") show(idx + 1);
      if (ev.key === "ArrowLeft") show(idx - 1);
    });
  }

  /* Contact form opens a ready made email */
  var form = document.querySelector("[data-mail-form]");
  if (form) {
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var v = function (n) { return (form.elements[n] && form.elements[n].value) || ""; };
      var subject = "Enquiry for Stephanie Reyes" + (v("org") ? " from " + v("org") : "");
      var body = "Name: " + v("name") + "\nClub or school: " + v("org") + "\nEmail: " + v("email") + "\n\n" + v("message");
      window.location.href = form.getAttribute("action") + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    });
  }
})();
