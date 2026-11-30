/* Circle Claims — script.js */
(function () {
  "use strict";

  // Menu mobile
  var toggle = document.querySelector(".nav-toggle");
  var menu = document.getElementById("menu");
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      var aperto = menu.classList.toggle("aperto");
      toggle.setAttribute("aria-expanded", aperto ? "true" : "false");
      toggle.setAttribute("aria-label", aperto ? "Chiudi il menu" : "Apri il menu");
    });
    // Chiude il menu dopo la scelta di una voce
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        menu.classList.remove("aperto");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  // Ombra sull'header durante lo scorrimento
  var header = document.querySelector(".site-header");
  if (header) {
    window.addEventListener("scroll", function () {
      header.classList.toggle("evidenziato", window.scrollY > 8);
    }, { passive: true });
  }

  // Animazioni di ingresso
  var daRivelare = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (voci) {
      voci.forEach(function (voce) {
        if (voce.isIntersecting) {
          voce.target.classList.add("visibile");
          io.unobserve(voce.target);
        }
      });
    }, { threshold: 0.15 });
    daRivelare.forEach(function (el) { io.observe(el); });
  } else {
    daRivelare.forEach(function (el) { el.classList.add("visibile"); });
  }
})();
