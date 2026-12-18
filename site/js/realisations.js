/* Visionneuse de la page Réalisations : clic sur une photo pour l'agrandir, flèches (ou balayage au doigt)
   pour parcourir les photos du même chantier, y compris celles qui ne sont pas affichées en vignette,
   sans boucler : les flèches s'arrêtent à la première et à la dernière photo du chantier.
   Sans JavaScript, chaque vignette reste un lien vers la grande photo. */
(function () {
  'use strict';
  var v = document.querySelector('.visionneuse');
  if (!v) return;
  var img = v.querySelector('img'), legende = v.querySelector('figcaption');
  var serie = [], titre = '', index = 0, retour = null, departX = null;

  function afficher() {
    img.src = serie[index].getAttribute('href');
    img.alt = titre + ', photo ' + (index + 1) + ' sur ' + serie.length;
    legende.textContent = titre + (serie.length > 1 ? '  ·  ' + (index + 1) + ' / ' + serie.length : '');
    var prec = v.querySelector('.v-prec'), suiv = v.querySelector('.v-suiv');
    prec.hidden = suiv.hidden = serie.length < 2;
    prec.disabled = index === 0;
    suiv.disabled = index === serie.length - 1;
    if (index + 1 < serie.length) new Image().src = serie[index + 1].getAttribute('href');
  }
  function ouvrir(lien) {
    var groupe = lien.closest('.chantier-photos');
    serie = Array.prototype.slice.call(groupe.querySelectorAll('.agrandir'));
    titre = groupe.getAttribute('data-titre') || '';
    index = serie.indexOf(lien);
    retour = lien;
    afficher();
    v.hidden = false;
    document.documentElement.style.overflow = 'hidden';
    v.querySelector('.v-fermer').focus();
  }
  function fermer() {
    v.hidden = true;
    img.removeAttribute('src');
    document.documentElement.style.overflow = '';
    if (retour) retour.focus();
  }
  /* Pas de boucle : on s'arrête à la première et à la dernière photo du chantier. */
  function aller(pas) {
    var cible = index + pas;
    if (cible < 0 || cible >= serie.length) return;
    index = cible;
    afficher();
  }

  document.querySelectorAll('.chantier-photos .agrandir').forEach(function (lien) {
    lien.addEventListener('click', function (ev) {
      if (ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
      ev.preventDefault();
      ouvrir(lien);
    });
  });
  v.querySelector('.v-fermer').addEventListener('click', fermer);
  v.querySelector('.v-prec').addEventListener('click', function () { aller(-1); });
  v.querySelector('.v-suiv').addEventListener('click', function () { aller(1); });
  v.addEventListener('click', function (ev) { if (ev.target === v) fermer(); });
  v.addEventListener('touchstart', function (ev) { departX = ev.touches.length === 1 ? ev.touches[0].clientX : null; }, { passive: true });
  v.addEventListener('touchend', function (ev) {
    if (departX === null || serie.length < 2) return;
    var ecart = ev.changedTouches[0].clientX - departX;
    departX = null;
    if (Math.abs(ecart) > 50) aller(ecart < 0 ? 1 : -1);
  }, { passive: true });
  document.addEventListener('keydown', function (ev) {
    if (v.hidden) return;
    if (ev.key === 'Escape') fermer();
    else if (ev.key === 'ArrowLeft') aller(-1);
    else if (ev.key === 'ArrowRight') aller(1);
  });
})();
