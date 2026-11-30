/* =========================================================
   Circle Claims — script.js
   Menu mobile, evidenziazione voce attiva, reveal on scroll,
   form contatti via mailto (nessun dato inviato a server).
   ========================================================= */
(function () {
  'use strict';

  /* ---------- Menu mobile ---------- */
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.getElementById('menu');
  if (toggle && menu) {
    toggle.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Chiudi il menu' : 'Apri il menu');
    });
    menu.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        menu.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* ---------- Ombra header allo scroll ---------- */
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () {
      header.classList.toggle('scrolled', window.scrollY > 8);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- Voce menu attiva (aria-current) ---------- */
  var path = location.pathname.replace(/\/$/, '');
  var page = path.split('/').pop() || 'index.html';
  document.querySelectorAll('.menu a[href]').forEach(function (a) {
    var href = a.getAttribute('href');
    if (href === page || (page === 'index.html' && href === 'index.html')) {
      a.setAttribute('aria-current', 'page');
    }
  });

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && revealEls.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- Form contatti via mailto ---------- */
  var form = document.getElementById('form-contatti');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var get = function (id) {
        return (document.getElementById(id) || {}).value || '';
      };
      var nome = get('f-nome').trim();
      var ruolo = get('f-ruolo');
      var email = get('f-email').trim();
      var msg = get('f-messaggio').trim();
      if (!nome || !ruolo || !email || !msg) {
        form.classList.add('form-error');
        return;
      }
      form.classList.remove('form-error');
      var subject = 'Circle — contatto da ' + ruolo + ': ' + nome;
      var body =
        'Nome: ' + nome + '\n' +
        'Ruolo: ' + ruolo + '\n' +
        'Email: ' + email + '\n\n' +
        'Messaggio:\n' + msg + '\n';
      var href = 'mailto:it@circleclaims.it'
        + '?subject=' + encodeURIComponent(subject)
        + '&body=' + encodeURIComponent(body);
      window.location.href = href;
    });
  }
})();
