/* Logos Digital Agency — site.js
   Small, dependency-free. Handles: nav dropdowns, mobile menu, hero search animation,
   form validation + loading state, scroll-in reveals + audit score ring (v1.6), footer year. */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Dropdown menus ---------- */
  var toggles = document.querySelectorAll("[data-menu-toggle]");
  function closeMenus(except) {
    toggles.forEach(function (btn) {
      if (btn === except) return;
      btn.setAttribute("aria-expanded", "false");
      var m = document.getElementById(btn.getAttribute("aria-controls"));
      if (m) m.setAttribute("data-open", "false");
    });
  }
  toggles.forEach(function (btn) {
    var menu = document.getElementById(btn.getAttribute("aria-controls"));
    if (!menu) return;
    var item = btn.parentElement;
    var hoverTimer, hoverOpened = false;
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = btn.getAttribute("aria-expanded") === "true";
      if (open && hoverOpened) { hoverOpened = false; return; } // hover already opened it; a click keeps it open
      closeMenus(btn);
      btn.setAttribute("aria-expanded", open ? "false" : "true");
      menu.setAttribute("data-open", open ? "false" : "true");
    });
    // open on hover for mouse users, close when leaving the whole item
    item.addEventListener("mouseenter", function () {
      clearTimeout(hoverTimer);
      if (btn.getAttribute("aria-expanded") === "true") return;
      closeMenus(btn);
      hoverOpened = true;
      btn.setAttribute("aria-expanded", "true");
      menu.setAttribute("data-open", "true");
    });
    item.addEventListener("mouseleave", function () {
      hoverTimer = setTimeout(function () {
        hoverOpened = false;
        btn.setAttribute("aria-expanded", "false");
        menu.setAttribute("data-open", "false");
      }, 160);
    });
  });
  document.addEventListener("click", function () { closeMenus(null); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") { closeMenus(null); closeMobile(); } });

  /* ---------- Mobile menu ---------- */
  var navToggle = document.querySelector(".nav-toggle");
  var mobileNav = document.getElementById("mobile-nav");
  function closeMobile() {
    if (!navToggle || !mobileNav) return;
    navToggle.setAttribute("aria-expanded", "false");
    mobileNav.setAttribute("data-open", "false");
    document.body.classList.remove("nav-open");
  }
  if (navToggle && mobileNav) {
    navToggle.addEventListener("click", function () {
      var open = navToggle.getAttribute("aria-expanded") === "true";
      navToggle.setAttribute("aria-expanded", open ? "false" : "true");
      mobileNav.setAttribute("data-open", open ? "false" : "true");
      document.body.classList.toggle("nav-open", !open);
    });
    window.addEventListener("resize", function () { if (window.innerWidth >= 1024) closeMobile(); });
  }

  /* ---------- Hero search animation (the one moment) ---------- */
  var phone = document.querySelector(".phone[data-animate]");
  if (phone) {
    var q = phone.querySelector(".srch-q");
    var text = q ? q.getAttribute("data-text") || "" : "";
    if (reduce || !q) {
      if (q) q.textContent = text;
      phone.classList.add("is-results", "is-you", "is-done");
    } else {
      q.textContent = "";
      var i = 0;
      var start = function () {
        var tick = function () {
          if (i <= text.length) {
            q.textContent = text.slice(0, i);
            i++;
            var ch = text.charAt(i - 1);
            setTimeout(tick, ch === " " ? 110 : 45 + Math.random() * 40);
          } else {
            setTimeout(function () { phone.classList.add("is-results"); }, 250);
            if (phone.__climb) { // v1.8: climb to #1 first (defined in the v1.8 block below)
              setTimeout(function () { phone.__climb(function () { phone.classList.add("is-you"); setTimeout(function () { phone.classList.add("is-done"); }, 350); }); }, 1400);
            } else {
              setTimeout(function () { phone.classList.add("is-you"); }, 950);
              setTimeout(function () { phone.classList.add("is-done"); }, 1300);
            }
          }
        };
        setTimeout(tick, 500);
      };
      if ("IntersectionObserver" in window) {
        var seen = false;
        var io = new IntersectionObserver(function (entries) {
          entries.forEach(function (en) { if (en.isIntersecting && !seen) { seen = true; start(); io.disconnect(); } });
        }, { threshold: 0.3 });
        io.observe(phone);
      } else { start(); }
    }
  }

  /* ---------- Forms ---------- */
  document.querySelectorAll("form[data-validate]").forEach(function (form) {
    form.setAttribute("novalidate", "");
    var btn = form.querySelector("button[type=submit]");
    var status = form.querySelector(".form-status");
    function setErr(input, msg) {
      var field = input.closest(".field");
      if (!field) return;
      var err = field.querySelector(".field-error");
      if (msg) {
        field.setAttribute("data-error", "true");
        input.setAttribute("aria-invalid", "true");
        if (err) err.textContent = msg;
      } else {
        field.removeAttribute("data-error");
        input.removeAttribute("aria-invalid");
      }
    }
    form.querySelectorAll("input, textarea, select").forEach(function (inp) {
      inp.addEventListener("input", function () { setErr(inp, ""); });
    });
    form.addEventListener("submit", function (e) {
      var ok = true;
      form.querySelectorAll("[required]").forEach(function (inp) {
        var v = inp.value.trim();
        if (!v) { setErr(inp, "Please fill this in."); ok = false; return; }
        if (inp.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) { setErr(inp, "Please enter a valid email."); ok = false; return; }
        if (inp.name === "website" && !/^[a-z0-9.-]+\.[a-z]{2,}(\/.*)?$/i.test(v.replace(/^https?:\/\//i, "").replace(/^www\./i, ""))) {
          setErr(inp, "Enter your website, like yourbusiness.com."); ok = false; return;
        }
      });
      if (!ok) {
        e.preventDefault();
        var first = form.querySelector("[aria-invalid=true]");
        if (first) first.focus();
        if (status) { status.textContent = "Please check the highlighted fields."; status.className = "form-status is-error"; status.setAttribute("data-show", "true"); }
        return;
      }
      if (status) status.removeAttribute("data-show");
      // Normalize website value so Michael gets a clean URL
      var site = form.querySelector("input[name=website]");
      if (site && site.value && !/^https?:\/\//i.test(site.value)) site.value = "https://" + site.value.trim();
      if (btn) { btn.classList.add("is-loading"); btn.setAttribute("aria-disabled", "true"); btn.dataset.label = btn.textContent; btn.textContent = "Sending…"; }
      // Let the browser POST to Netlify (action=/thank-you.html)
    });
  });

  /* ---------- Phone: header tucks away on scroll-down; bottom bar after the hero ---------- */
  var header = document.querySelector(".header");
  var lastY = window.scrollY, ticking = false;
  function onScroll() {
    var y = window.scrollY;
    if (header && window.innerWidth < 1024 && !document.body.classList.contains("nav-open")) {
      if (y > lastY + 6 && y > 240) header.classList.add("is-tucked");
      else if (y < lastY - 6 || y < 240) header.classList.remove("is-tucked");
    } else if (header) { header.classList.remove("is-tucked"); }
    lastY = y; ticking = false;
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });

  var bar = document.querySelector(".mobile-bar");
  if (bar) {
    if (!("IntersectionObserver" in window)) { document.body.classList.add("bar-on"); }
    else {
      var top = document.querySelector(".hero, .page-hero, .post-head, .center-page");
      var ends = document.querySelectorAll(".closing, .footer, .mobile-bar-off");
      var topVisible = !!top, endVisible = 0;
      var sync = function () { document.body.classList.toggle("bar-on", !topVisible && endVisible === 0); };
      if (top) new IntersectionObserver(function (es) { es.forEach(function (e) { topVisible = e.isIntersecting; }); sync(); }, { rootMargin: "0px 0px -35% 0px" }).observe(top);
      var endIO = new IntersectionObserver(function (es) { es.forEach(function (e) { e.target._in = e.isIntersecting; }); endVisible = 0; ends.forEach(function (el) { if (el._in) endVisible++; }); sync(); });
      ends.forEach(function (el) { endIO.observe(el); });
      sync();
    }
  }

  /* ---------- Preview copy only: banner on the netlify.app address (never shows on logosdigitalagency.com) ---------- */
  if (/\.netlify\.app$/i.test(location.hostname)) {
    var pv = document.createElement("div");
    pv.className = "preview-banner";
    pv.setAttribute("role", "note");
    pv.textContent = "Preview \u2014 not live yet. Designed and built by Elisha Bugasch. Please don\u2019t share this link.";
    document.body.insertBefore(pv, document.body.firstChild);
  }

  /* ---------- v1.6: quiet scroll-in + the audit card scores itself ----------
     Elements with class "rv" (added at build) fade up once. Anything already on screen is marked
     first, then <html> gets "rv-ready" so the CSS only hides what's still below the fold. */
  var rvEls = document.querySelectorAll(".rv, .report, .score");
  if (rvEls.length && !reduce) {
    var vh = window.innerHeight || document.documentElement.clientHeight;
    var ringDone = false;
    function runScore(sc) {
      if (ringDone) return; ringDone = true;
      var target = parseInt(sc.getAttribute("data-score") || "0", 10);
      var n = sc.querySelector(".sc-n");
      sc.style.setProperty("--pct", (target / 100).toString());
      if (!n) return;
      var t0 = null, dur = 1300;
      var step = function (ts) {
        if (!t0) t0 = ts;
        var k = Math.min(1, (ts - t0) / dur); k = 1 - Math.pow(1 - k, 3);
        n.textContent = Math.round(target * k);
        if (k < 1) requestAnimationFrame(step);
      };
      n.textContent = "0";
      setTimeout(function () { requestAnimationFrame(step); }, 250);
    }
    function mark(el) {
      el.classList.add("is-in");
      var sc = el.classList.contains("score") ? el : el.querySelector(".score");
      if (sc) { sc.classList.add("is-in"); runScore(sc); }
    }
    rvEls.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < vh * 0.9 && r.bottom > 0) mark(el);
    });
    document.documentElement.classList.add("rv-ready");
    if ("IntersectionObserver" in window) {
      var rvIO = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { if (en.isIntersecting) { mark(en.target); rvIO.unobserve(en.target); } });
      }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
      rvEls.forEach(function (el) { if (!el.classList.contains("is-in")) rvIO.observe(el); });
    } else {
      rvEls.forEach(mark);
    }
  } else if (rvEls.length) {
    rvEls.forEach(function (el) { el.classList.add("is-in"); var sc = el.querySelector(".score"); if (sc) sc.classList.add("is-in"); });
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

/* ---------- v1.7: blog ----------
   Copy-link button on posts, "In this post" list follows along as you read, topic filter on /blog/. */
(function () {
  "use strict";
  // Copy link (button stays hidden if the browser can't copy)
  document.querySelectorAll("[data-copy-link]").forEach(function (btn) {
    if (!navigator.clipboard || !window.isSecureContext) return;
    btn.hidden = false;
    btn.addEventListener("click", function () {
      navigator.clipboard.writeText(btn.getAttribute("data-copy-link")).then(function () {
        btn.textContent = "Link copied";
        btn.classList.add("is-done");
        setTimeout(function () { btn.textContent = "Copy link"; btn.classList.remove("is-done"); }, 2200);
      });
    });
  });

  // Highlight the section you're reading in the sidebar list
  var tocLinks = document.querySelectorAll(".toc a[href^='#']");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var heads = Object.keys(map).map(function (id) { return document.getElementById(id); }).filter(Boolean);
    var setActive = function (id) {
      tocLinks.forEach(function (a) { a.classList.remove("is-active"); a.removeAttribute("aria-current"); });
      if (map[id]) { map[id].classList.add("is-active"); map[id].setAttribute("aria-current", "true"); }
    };
    var io = new IntersectionObserver(function () {
      var current = null;
      heads.forEach(function (h) { if (h.getBoundingClientRect().top < window.innerHeight * 0.3) current = h.id; });
      setActive(current);
    }, { rootMargin: "0px 0px -60% 0px", threshold: [0, 1] });
    heads.forEach(function (h) { io.observe(h); });
    window.addEventListener("scroll", function () {
      var current = null;
      heads.forEach(function (h) { if (h.getBoundingClientRect().top < window.innerHeight * 0.3) current = h.id; });
      setActive(current);
    }, { passive: true });
  }

  // Topic filter on the blog page (only rendered once there are enough posts)
  var filters = document.querySelector(".post-filters");
  if (filters) {
    var list = filters.closest(".blog-list");
    var cards = list ? list.querySelectorAll("[data-posts] .post-card") : [];
    filters.hidden = false;
    filters.addEventListener("click", function (e) {
      var b = e.target.closest("[data-filter]");
      if (!b) return;
      var f = b.getAttribute("data-filter");
      filters.querySelectorAll("[data-filter]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      list.classList.toggle("is-filtered", f !== "all");
      cards.forEach(function (c) { c.hidden = f !== "all" && c.getAttribute("data-cat") !== f; });
    });
  }
})();

/* ---------- v1.8 preview: ranking climb (hero) + New Jersey map (home closing) ----------
   Climb: "Your business" starts at #4 and passes the other listings to #1 (the hero code above calls phone.__climb).
   Map: starts zoomed in on one pin, pulls out to the whole state, pins pop up, then real searches appear around NJ.
   Under reduced motion neither runs: the hero shows the finished result and the map shows every pin. */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* 1) Ranking climb */
  var phone = document.querySelector(".phone[data-animate]");
  var list = phone && phone.querySelector(".plist");
  var you = list && list.querySelector(".you");
  if (!reduce && phone && list && you) {
    var others = list.querySelectorAll("li:not(.you)");
    if (others.length) list.appendChild(others[others.length - 1].cloneNode(true));
    list.appendChild(you); // starts last
    phone.classList.add("climb");
    phone.__climb = function (done) {
      var step = function () {
        var prev = you.previousElementSibling;
        if (!prev) {
          setTimeout(function () { you.style.transition = ""; list.querySelectorAll("li").forEach(function (li) { li.style.transition = ""; }); }, 450);
          done(); return;
        }
        var a = you.getBoundingClientRect().top, b = prev.getBoundingClientRect().top;
        list.insertBefore(you, prev);
        var pairs = [[you, a - you.getBoundingClientRect().top], [prev, b - prev.getBoundingClientRect().top]];
        pairs.forEach(function (p) { p[0].style.transition = "none"; p[0].style.transform = "translateY(" + p[1] + "px)"; });
        void list.offsetHeight;
        pairs.forEach(function (p) { p[0].style.transition = "transform .45s cubic-bezier(.2,.8,.2,1)"; p[0].style.transform = ""; });
        setTimeout(step, 650);
      };
      step();
    };
  }

  /* 2) New Jersey map */
  var map = document.querySelector("[data-njmap]");
  if (!map || reduce || !("IntersectionObserver" in window)) return;
  map.classList.add("js-on");
  var pins = [].slice.call(map.querySelectorAll(".nj-pin[data-chip]"));
  var box = map.querySelector(".nj-chips");
  var Q = ["plumber near me", "dentist open now", "divorce lawyer near me", "roof repair", "emergency HVAC repair", "personal injury lawyer", "electrician near me", "family dentist", "water heater repair", "estate planning attorney"];
  var ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>';
  var started = false, visible = false, timer = null, qi = 0, last = -1;
  var chip = function () {
    if (!visible) { timer = null; return; }
    var i; do { i = Math.floor(Math.random() * pins.length); } while (pins.length > 1 && i === last);
    last = i;
    var pin = pins[i], W = map.clientWidth, H = map.clientHeight;
    var px = +pin.getAttribute("data-x") / 300 * W, py = +pin.getAttribute("data-y") / 440 * H;
    var c = document.createElement("span");
    c.className = "nj-chip";
    c.innerHTML = ICON + "<span></span>";
    c.lastChild.textContent = Q[qi++ % Q.length];
    box.appendChild(c);
    var cw = c.offsetWidth;
    c.style.left = Math.max(2, Math.min(W - cw - 2, px - cw / 2)) + "px";
    c.style.top = (py - 9) + "px";
    pin.classList.add("is-hot");
    requestAnimationFrame(function () { requestAnimationFrame(function () { c.classList.add("is-on"); }); });
    setTimeout(function () { c.classList.remove("is-on"); pin.classList.remove("is-hot"); setTimeout(function () { c.remove(); }, 400); }, 1900);
    timer = setTimeout(chip, 2100);
  };
  new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      visible = e.isIntersecting;
      if (!visible) return;
      if (!started) {
        started = true;
        setTimeout(function () { map.classList.add("is-out"); }, 600);
        setTimeout(function () { map.classList.add("is-pins"); }, 1900);
        setTimeout(function () { if (visible && !timer) chip(); }, 3100);
      } else if (!timer && map.classList.contains("is-pins")) chip();
    });
  }, { threshold: 0.6 }).observe(map); // wait until most of the map is on screen (phones)
})();

/* ---------- v1.8.2: always open at the top ----------
   On refresh, phones restored the old scroll spot while the hero was still animating,
   so the page opened mid-way (on the search phone). Start at the top unless the link
   points to a #section, and never move the page once the visitor has touched it. */
(function () {
  "use strict";
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";
  if (location.hash) return;
  var moved = false;
  ["touchstart", "wheel", "keydown", "mousedown"].forEach(function (ev) {
    window.addEventListener(ev, function () { moved = true; }, { once: true, passive: true });
  });
  window.scrollTo(0, 0);
  window.addEventListener("load", function () { if (!moved) window.scrollTo(0, 0); });
})();
