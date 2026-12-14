  /* ---- quote forms: name + phone required, +353 fixed in front of the phone box ---- */
  function valid(f) {
    var err = $('.err', f), nEl = f.elements.name, pEl = f.elements.phone, eEl = f.elements.email;
    [nEl, pEl, eEl].forEach(function (x) { if (x) x.classList.remove('bad'); });
    var n = nEl.value.trim().replace(/\s+/g, ' '), em = eEl ? eEl.value.trim() : '', dg = pEl.value.replace(/\D/g, '');
    if (dg.indexOf('00353') === 0) dg = dg.slice(5); else if (dg.indexOf('353') === 0 && dg.length > 10) dg = dg.slice(3);
    if (dg.charAt(0) === '0') dg = dg.slice(1);
    var okP = (dg.length === 9 || (dg.length === 8 && dg.charAt(0) === '1')) && !/^(\d)\1+$/.test(dg);
    var bad = !/[A-Za-zÀ-ɏ]{2,}/.test(n) ? [nEl, 'Please enter your name.'] :
      !okP ? [pEl, 'Please enter your number after +353, e.g. 85 123 4567.'] :
      em && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em) ? [eEl, 'Please check your email address, or leave it blank.'] : null;
    if (bad) { bad[0].classList.add('bad'); err.textContent = bad[1]; err.classList.add('on'); bad[0].focus(); return null; }
    err.classList.remove('on');
    nEl.value = n; if (eEl) eEl.value = em;
    pEl.value = dg.length === 9 ? dg.replace(/^(\d{2})(\d{3})(\d{4})$/, '$1 $2 $3') : dg.replace(/^(\d)(\d{3})(\d{4})$/, '$1 $2 $3');
    var g = function (k) { return f.elements[k] && f.elements[k].value ? f.elements[k].value.trim() : ''; };
    return { name: n, phone: '+353 ' + pEl.value, email: em, area: g('area'), service: g('service'), message: g('message'), page: g('page') };
  }
  $$('form[data-quote]').forEach(function (f) {
    var btn = $('button[type=submit]', f), label = $('span', btn), err = $('.err', f);
    $$('input,select', f).forEach(function (x) { x.addEventListener('input', function () { x.classList.remove('bad'); }); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (f.botcheck.value) return;
      var v = valid(f); if (!v) return;
      var old = label.textContent; btn.disabled = true; label.textContent = 'Sending…';
      fetch('https://api.web3forms.com/submit', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ access_key: FORM_KEY, subject: 'New quote request from ' + v.name + (v.area ? ' in ' + v.area : '') + (v.service ? ' (' + v.service + ')' : ''), from_name: 'Reputable Roofing website',
          name: v.name, phone: v.phone, email: v.email || undefined, area: v.area, service: v.service, details: v.message, page: v.page + ' – ' + location.href })
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (!j.success) throw 0;
        label.textContent = 'Sent ✓';
        try { sessionStorage.setItem('rr-lead', JSON.stringify({ name: v.name.split(' ')[0], service: v.service, area: v.area })); } catch (x) {}
        location.href = '/thank-you/';
      }).catch(function () {
        err.innerHTML = 'Sorry, that didn’t send. Please call <a href="tel:+35314847825">01 484 7825</a> or use WhatsApp.'; err.classList.add('on');
        btn.disabled = false; label.textContent = old;
      });
    });
    var wa = $('[data-wa]', f);
    if (wa) wa.addEventListener('click', function () {
      var v = valid(f); if (!v) return;
      var t = ['Hi Reputable Roofing, I’d like a free quote.', 'Name: ' + v.name, 'Phone: ' + v.phone];
      if (v.email) t.push('Email: ' + v.email); if (v.area) t.push('Area: ' + v.area); if (v.service) t.push('Job: ' + v.service); if (v.message) t.push('Details: ' + v.message);
      window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(t.join('\n')), '_blank', 'noopener');
    });
  });
  var ty = $('#ty-name');
  if (ty) { try { var L = JSON.parse(sessionStorage.getItem('rr-lead') || '{}'); if (L.name) ty.textContent = ', ' + L.name; } catch (x) {} }
