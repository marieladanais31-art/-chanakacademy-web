/* Formularios nuevos (kit del fundador, 7 errores, embajadores, mentores): envío JSON a /enviar-formulario.php.
   No guarda nada en el navegador. Honeypot `website`; sin datos bancarios ni documentos de identidad. */
(function () {
  'use strict';
  try {
    var q = new URLSearchParams(location.search);
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'].forEach(function (k) {
      if (q.get(k)) sessionStorage.setItem('chanak_' + k, q.get(k));
    });
    if (!sessionStorage.getItem('chanak_utm_landing')) {
      sessionStorage.setItem('chanak_utm_landing', location.pathname);
    }
  } catch (e) {}
  function utm() {
    var u = {};
    try {
      ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'].forEach(function (k) { u[k] = sessionStorage.getItem('chanak_' + k) || ''; });
      u.utm_landing = sessionStorage.getItem('chanak_utm_landing') || '';
    } catch (e) {}
    return u;
  }
  document.querySelectorAll('form[data-cx-form]').forEach(function (f) {
    f.addEventListener('submit', async function (ev) {
      ev.preventDefault();
      if (!f.checkValidity()) { f.reportValidity(); return; }
      var priv = f.querySelector('input[name="privacidad"]');
      if (priv && !priv.checked) { priv.reportValidity(); return; }
      var b = f.querySelector('button[type=submit]'), o = b.textContent, er = f.querySelector('.cx-err');
      var data = {};
      new FormData(f).forEach(function (v, k) { data[k] = (k in data) ? data[k] + ', ' + v : v; });
      f.querySelectorAll('input[type=checkbox]').forEach(function (c) { if (c.name) data[c.name] = c.checked ? 'si' : 'no'; });
      data.privacidad = priv ? priv.checked : true;
      data.language = f.dataset.lang || document.documentElement.lang || 'es';
      b.disabled = true; b.textContent = f.dataset.sending || '…'; if (er) er.hidden = true;
      try {
        var r = await fetch(f.getAttribute('action') || '/enviar-formulario.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(Object.assign(data, utm())) });
        var j = await r.json().catch(function () { return {}; });
        if (!r.ok || j.success !== true) {
          var agreementErrors = {
            agreement_name: f.dataset.agreementName,
            agreement_fields: f.dataset.agreementFields,
            agreement_consent: f.dataset.agreementConsent,
            agreement_version: f.dataset.agreementVersion
          };
          throw new Error(agreementErrors[j.error_code] || (j.error_code === 'project_details' && j.message) || f.dataset.err || 'Error');
        }
        if (window.ChanakTracking) window.ChanakTracking.lead(data.necesidad || data.producto || 'general');
        var ok = f.parentNode.querySelector('template.cx-ok-t');
        var box = document.createElement('div'); box.className = 'cx-ok';
        if (ok) box.appendChild(ok.content.cloneNode(true)); else box.textContent = 'OK';
        var dossier = box.querySelector('[data-cx-project-dossier]');
        if (dossier && /^https:\/\/www\.chanakacademy\.org\/assets\/dossiers\/chanak-(?:microschools-(?:united-states(?:-es)?|es|en)|alianzas-panama|dual-diploma-colegios-(?:es|en))\.pdf$/.test(j.dossier || '')) {
          dossier.href = j.dossier;
          dossier.hidden = false;
        }
        var booking = box.querySelector('[data-cx-project-booking]');
        if (booking && /^https:\/\/(?:calendar\.app\.google\/[a-zA-Z0-9_-]+|calendar\.google\.com\/calendar\/(?:u\/[0-9]+\/)?appointments\/(?:schedules\/)?[a-zA-Z0-9_-]+)$/.test(j.booking_url || '')) {
          booking.href = j.booking_url;
          booking.hidden = false;
        }
        var mailed = box.querySelector('[data-cx-dossier-emailed]');
        if (mailed) mailed.hidden = j.dossier_delivery !== 'emailed';
        var reference = box.querySelector('[data-cx-folio]');
        if (reference) reference.textContent = j.folio || '';
        var emailHelp = box.querySelector('[data-cx-email-help]');
        if (emailHelp && j.email_status) emailHelp.hidden = j.email_status.family_accepted === true;
        f.replaceWith(box); box.setAttribute('tabindex', '-1'); box.focus();
      } catch (e) {
        b.disabled = false; b.textContent = o;
        if (er) { er.textContent = e instanceof Error && e.message && e.name !== 'TypeError' ? e.message : (f.dataset.err || 'Error'); er.hidden = false; }
      }
    });
  });
})();
