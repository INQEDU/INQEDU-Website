// Ink & Quill (INQEDU) — site behaviour

(function () {
  // Mobile menu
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
    }
  }

})();
