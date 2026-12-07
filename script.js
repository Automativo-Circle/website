/* =========================================================
   Circle Claims — script.js
   Menu mobile, evidenziazione voce attiva, reveal on scroll,
   form contatti via mailto (nessun dato inviato a server).
   ========================================================= */
(function () {
  'use strict';

  /* JavaScript attivo: aggiunge la classe "js" a <html>, che attiva le
     animazioni d'ingresso (html.js .reveal in styles.css). Senza JavaScript
     tutti i contenuti restano visibili. */
  document.documentElement.classList.add('js');

  /* ---------- Menu mobile ---------- */
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.getElementById('menu');
  if (toggle && menu) {
    var apriMenu = function (aperto) {
      menu.classList.toggle('aperto', aperto);
      toggle.setAttribute('aria-expanded', aperto ? 'true' : 'false');
      toggle.setAttribute('aria-label', aperto ? 'Chiudi il menu' : 'Apri il menu');
    };
    toggle.addEventListener('click', function () {
      apriMenu(!menu.classList.contains('aperto'));
    });
    menu.addEventListener('click', function (e) {
      if (e.target.closest('a')) { apriMenu(false); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.classList.contains('aperto')) {
        apriMenu(false);
        toggle.focus();
      }
    });
  }

  /* ---------- Ombra header allo scroll ---------- */
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () {
      header.classList.toggle('evidenziato', window.scrollY > 8);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- Voce menu attiva (aria-current) ---------- */
  var path = location.pathname;
  var page = /\/$/.test(path) || path === '' ? 'index.html' : (path.split('/').pop() || 'index.html');
  document.querySelectorAll('.menu a[href]').forEach(function (a) {
    var href = a.getAttribute('href');
    if (href === page || href === location.pathname) {
      a.setAttribute('aria-current', 'page');
    }
  });

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && revealEls.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visibile');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('visibile'); });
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
      /* Segna i campi obbligatori non validi (mancanti o email malformata)
         e porta il focus sul primo: la finestra di messaggio role="alert"
         spiega cosa correggere. */
      var invalidi = [];
      form.querySelectorAll('input, select, textarea').forEach(function (campo) {
        if (campo.required && !campo.validity.valid) {
          campo.setAttribute('aria-invalid', 'true');
          invalidi.push(campo);
        } else {
          campo.removeAttribute('aria-invalid');
        }
      });
      if (!nome || !ruolo || !email || !msg || invalidi.length) {
        form.classList.add('form-error');
        if (invalidi.length) { invalidi[0].focus(); }
        return;
      }
      form.classList.remove('form-error');
      var subject = 'Circle — contatto da ' + ruolo + ': ' + nome;
      var body =
        'Nome: ' + nome + '\n' +
        'Ruolo: ' + ruolo + '\n' +
        'Email: ' + email + '\n\n' +
        'Messaggio:\n' + msg + '\n';
      var href = 'mailto:info@circleclaims.it'
        + '?subject=' + encodeURIComponent(subject)
        + '&body=' + encodeURIComponent(body);
      window.location.href = href;
    });
  }
})();

// Pulsante «Stampa» delle risorse
document.querySelectorAll('.js-stampa').forEach(function (b) { b.addEventListener('click', function () { window.print(); }); });
