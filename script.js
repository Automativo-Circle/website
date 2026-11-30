/* Circle — script.js */
(function () {
  "use strict";

  // Anno corrente nel footer
  var anno = document.getElementById("anno");
  if (anno) anno.textContent = new Date().getFullYear();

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

  // Contatori delle statistiche
  var contatori = document.querySelectorAll("[data-count]");
  function animaContatore(el) {
    var fine = parseInt(el.getAttribute("data-count"), 10) || 0;
    var durata = 1200;
    var inizio = null;
    function passo(istante) {
      if (!inizio) inizio = istante;
      var prog = Math.min((istante - inizio) / durata, 1);
      el.textContent = Math.round(fine * (1 - Math.pow(1 - prog, 3))) + "+";
      if (prog < 1) requestAnimationFrame(passo);
    }
    requestAnimationFrame(passo);
  }
  if (contatori.length && "IntersectionObserver" in window) {
    var ioContatori = new IntersectionObserver(function (voci) {
      voci.forEach(function (voce) {
        if (voce.isIntersecting) {
          animaContatore(voce.target);
          ioContatori.unobserve(voce.target);
        }
      });
    }, { threshold: 0.6 });
    contatori.forEach(function (el) { ioContatori.observe(el); });
  } else {
    contatori.forEach(function (el) {
      el.textContent = (el.getAttribute("data-count") || "0") + "+";
    });
  }
})();
