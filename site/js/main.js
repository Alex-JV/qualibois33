// Qualibois 33 — maquette v1 : menu mobile, ombre d'en-tête, formulaire de devis.
(function () {
  // Arrivée par un lien : toujours démarrer en haut de la page (certains navigateurs, surtout en fichier local,
  // restaurent l'ancienne position de défilement). Le retour arrière du navigateur garde son comportement normal.
  try {
    var navType = performance.getEntriesByType('navigation')[0];
    if (navType && navType.type === 'navigate' && !location.hash) {
      if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
      var html = document.documentElement, ancien = html.style.scrollBehavior;
      html.style.scrollBehavior = 'auto';
      window.scrollTo(0, 0);
      window.addEventListener('load', function () { window.scrollTo(0, 0); html.style.scrollBehavior = ancien; });
    }
    // Arrivée sur une ancre d'une autre page (ex. realisations.html#pool-house-terrasse) : le défilement doux
    // annule parfois le saut au chargement, on le refait sans animation une fois la page chargée.
    if (navType && navType.type === 'navigate' && location.hash.length > 1) {
      var cible = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (cible) {
        var h = document.documentElement, avant = h.style.scrollBehavior;
        var sauter = function () { h.style.scrollBehavior = 'auto'; cible.scrollIntoView(); h.style.scrollBehavior = avant; };
        sauter();
        window.addEventListener('load', sauter);
      }
    }
  } catch (e) {}
  var burger = document.querySelector('.burger');
  var nav = document.querySelector('.nav');
  var fermer = document.querySelector('.nav .fermer');
  function fermerMenu() {
    nav.classList.remove('ouvert');
    document.body.classList.remove('menu-ouvert');
    if (burger) burger.setAttribute('aria-expanded', 'false');
  }
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var ouvert = nav.classList.toggle('ouvert');
      document.body.classList.toggle('menu-ouvert', ouvert);
      burger.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
    });
    nav.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', fermerMenu); });
    if (fermer) fermer.addEventListener('click', fermerMenu);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') fermerMenu(); });
  }
  /* Formulaire de devis : envoi par email à Qualibois 33 via le service FormSubmit (pas de serveur à nous).
     En cas d'échec, on affiche le téléphone et l'email plutôt que de laisser croire que la demande est partie. */
  var form = document.getElementById('form-devis');
  if (form) {
    var ENVOI = 'https://formsubmit.co/ajax/qualibois33@gmail.com';
    var message = document.getElementById('form-message');
    var bouton = form.querySelector('button[type="submit"]');
    var libelle = bouton ? bouton.textContent : '';
    var dire = function (texte, erreur) {
      if (!message) return;
      message.hidden = false;
      message.classList.toggle('erreur', !!erreur);
      message.textContent = texte;
      message.focus();
    };
    var valeur = function (nom) { return (form.elements[nom].value || '').trim(); };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!valeur('nom') || !valeur('telephone')) { dire('Indiquez au moins votre nom et votre téléphone pour que nous puissions vous rappeler.', true); return; }
      if (valeur('email') && !form.elements.email.validity.valid) { dire("L'adresse email ne semble pas correcte.", true); return; }
      if (!form.elements.consentement.checked) { dire('Cochez la case d\'accord pour que nous puissions traiter votre demande.', true); return; }
      var merci = 'Merci, votre demande est bien partie. Nous vous rappelons rapidement pour convenir d\'une visite.';
      if (valeur('site_web')) { form.reset(); dire(merci); return; } // champ piège rempli : robot, on n'envoie rien
      var donnees = {
        'Nom': valeur('nom'),
        'Téléphone': valeur('telephone'),
        'Commune du chantier': valeur('commune') || 'non précisée',
        'Type de projet': valeur('projet'),
        'Message': valeur('message') || '(pas de message)',
        '_subject': 'Demande de devis · ' + valeur('projet') + ' · ' + valeur('nom'),
        '_template': 'table',
        '_captcha': 'false'
      };
      if (valeur('email')) donnees.email = valeur('email');
      if (bouton) { bouton.disabled = true; bouton.textContent = 'Envoi en cours…'; }
      if (message) { message.classList.remove('erreur'); message.hidden = false; message.textContent = 'Envoi de votre demande, cela peut prendre quelques secondes…'; }
      /* Corps « formulaire classique » plutôt que JSON : le navigateur n'a pas à faire de requête
         préalable, ce qui divise l'attente par deux quand le service est lent. Abandon au bout de 45 s. */
      var corps = new URLSearchParams();
      Object.keys(donnees).forEach(function (cle) { corps.append(cle, donnees[cle]); });
      var arret = window.AbortController ? new AbortController() : null;
      var minuterie = setTimeout(function () { if (arret) arret.abort(); }, 45000);
      fetch(ENVOI, {
        method: 'POST',
        headers: { 'Accept': 'application/json' },
        body: corps,
        signal: arret ? arret.signal : undefined
      }).then(function (r) {
        return r.json().then(function (j) { return r.ok && String(j.success) === 'true'; });
      }).catch(function () { return false; }).then(function (envoye) {
        clearTimeout(minuterie);
        if (bouton) { bouton.disabled = false; bouton.textContent = libelle; }
        if (envoye) { form.reset(); dire(merci); }
        else dire('Votre demande n\'a pas pu être envoyée. Appelez-nous au 06 66 71 36 07 ou écrivez à qualibois33@gmail.com.', true);
      });
    });
  }
  document.querySelectorAll('[data-annee]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
