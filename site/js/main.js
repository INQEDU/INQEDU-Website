// Ink & Quill (INQEDU) — site behaviour

(function () {
  document.documentElement.classList.add("js");

  // Our story: fill in the dot grid when the section scrolls into view
  var story = document.querySelector(".story");
  if (story) {
    if ("IntersectionObserver" in window) {
      var seen = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) { story.classList.add("is-seen"); seen.disconnect(); }
        });
      }, { threshold: 0.25 });
      seen.observe(story.querySelector(".story-path") || story);
    } else {
      story.classList.add("is-seen");
    }
  }

  // Our story carousel: arrows, chained tabs, swipe and arrow keys
  var carousel = document.querySelector(".story-carousel");
  if (carousel) {
    var track = carousel.querySelector(".story-track");
    var slides = carousel.querySelectorAll(".story-slide");
    var tabs = carousel.querySelectorAll(".story-chain button");
    var prev = carousel.querySelector(".story-arrow--prev");
    var next = carousel.querySelector(".story-arrow--next");
    var at = 0;
    var go = function (i) {
      at = Math.max(0, Math.min(slides.length - 1, i));
      slides.forEach(function (s, k) {
        s.setAttribute("data-pos", k - at);
        s.classList.toggle("is-current", k === at);
        if (k === at) s.removeAttribute("aria-hidden"); else s.setAttribute("aria-hidden", "true");
      });
      tabs.forEach(function (t, k) {
        if (k === at) t.setAttribute("aria-current", "step"); else t.removeAttribute("aria-current");
      });
      // first card: only the right button; last card: only the left
      prev.hidden = at === 0;
      next.hidden = at === slides.length - 1;
    };
    prev.addEventListener("click", function () { go(at - 1); if (prev.hidden) next.focus(); });
    next.addEventListener("click", function () { go(at + 1); if (next.hidden) prev.focus(); });
    tabs.forEach(function (t, k) { t.addEventListener("click", function () { go(k); }); });
    slides.forEach(function (s, k) {
      s.addEventListener("click", function () { if (k !== at) go(k); });
    });
    carousel.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { go(at + 1); }
      if (e.key === "ArrowLeft") { go(at - 1); }
    });
    var startX = null;
    var viewport = carousel.querySelector(".story-viewport");
    viewport.addEventListener("pointerdown", function (e) { startX = e.clientX; });
    viewport.addEventListener("pointerup", function (e) {
      if (startX === null) return;
      var dx = e.clientX - startX; startX = null;
      if (Math.abs(dx) > 40) go(at + (dx < 0 ? 1 : -1));
    });
    go(0);
  }

  // Flight-information board on subject pages: live Singapore date and time
  var clocks = document.querySelectorAll("[data-fids-clock]");
  var dates = document.querySelectorAll("[data-fids-date]");
  if (clocks.length || dates.length) {
    var tick = function () {
      var now = new Date();
      var t = now.toLocaleTimeString("en-GB", { timeZone: "Asia/Singapore", hour: "2-digit", minute: "2-digit" });
      var d = now.toLocaleDateString("en-GB", { timeZone: "Asia/Singapore", day: "numeric", month: "short", year: "numeric" });
      clocks.forEach(function (c) { c.textContent = t; });
      dates.forEach(function (c) { c.textContent = d; });
    };
    tick();
    setInterval(tick, 15000);
  }

  // Classes page: every subject box takes the height of the tallest one
  var subjectList = document.querySelector(".subject-groups");
  if (subjectList) {
    var evenUp = function () {
      subjectList.style.removeProperty("--subject-h");
      var tallest = 0;
      subjectList.querySelectorAll(".subject-card").forEach(function (c) {
        tallest = Math.max(tallest, c.getBoundingClientRect().height);
      });
      if (tallest) subjectList.style.setProperty("--subject-h", Math.ceil(tallest) + "px");
    };
    evenUp();
    window.addEventListener("resize", evenUp);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(evenUp);
  }

  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Annotated passages: link each note to the words it explains, and show
  // the next reading every 15 seconds
  var reading = document.querySelector(".reading");
  if (reading) {
    var items = reading.querySelectorAll(".reading-item");
    var clearActive = function () {
      reading.querySelectorAll(".is-active").forEach(function (el) { el.classList.remove("is-active"); });
    };
    items.forEach(function (item) {
      var setActive = function (n, on) {
        item.querySelectorAll('[data-n="' + n + '"]').forEach(function (el) {
          el.classList.toggle("is-active", on);
        });
      };
      item.querySelectorAll("[data-n]").forEach(function (el) {
        var n = el.getAttribute("data-n");
        el.addEventListener("mouseenter", function () { setActive(n, true); });
        el.addEventListener("mouseleave", function () { setActive(n, false); });
        el.addEventListener("focus", function () { setActive(n, true); });
        el.addEventListener("blur", function () { setActive(n, false); });
      });
    });
    if (items.length > 1) {
      var current = 0;
      var show = function (i) {
        clearActive();
        var leaving = items[current];
        leaving.classList.add("is-leaving");
        leaving.classList.remove("is-current");
        leaving.setAttribute("aria-hidden", "true");
        setTimeout(function () { leaving.classList.remove("is-leaving"); }, 500);
        reading.classList.remove("is-turning");
        void reading.offsetWidth; // restart the lift animation
        reading.classList.add("is-turning");
        current = i;
        items[current].classList.add("is-current");
        items[current].removeAttribute("aria-hidden");
        // the sheets behind show the next two readings
        document.querySelectorAll(".sheet-page").forEach(function (page, k) {
          page.innerHTML = items[(current + k + 1) % items.length].innerHTML;
        });
      };
      var timer = null;
      var start = function () {
        timer = setInterval(function () {
          // hold still while someone is reading the notes with the keyboard
          var focused = document.activeElement;
          if (focused && focused.closest && focused.closest(".reading-item")) return;
          show((current + 1) % items.length);
        }, 15000);
      };
      start();
      // pause button: stops the rotation until pressed again
      var pause = reading.querySelector(".reading-pause");
      if (pause) {
        pause.addEventListener("click", function () {
          var paused = pause.getAttribute("aria-pressed") !== "true";
          pause.setAttribute("aria-pressed", paused ? "true" : "false");
          pause.setAttribute("aria-label", paused ? "Play the readings" : "Pause the readings");
          pause.title = paused ? "Play" : "Pause";
          clearInterval(timer);
          if (!paused) start();
        });
        pause.title = "Pause";
      }
      // next button: go on now; the 15 seconds start again unless paused
      var nextReading = reading.querySelector(".reading-next");
      if (nextReading) {
        nextReading.addEventListener("click", function () {
          show((current + 1) % items.length);
          clearInterval(timer);
          if (!pause || pause.getAttribute("aria-pressed") !== "true") start();
        });
      }
    }
  }

})();
