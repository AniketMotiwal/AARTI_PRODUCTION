/* AARTI Foundation website - small script: menu, year, enquiry and booking forms. No cookies, no tracking, no external libraries. */
(function () {
  var b = document.querySelector('.burger'), n = document.querySelector('.nav');
  if (b && n) {
    b.addEventListener('click', function () {
      var open = n.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  var y = document.getElementById('yr');
  if (y) { y.textContent = new Date().getFullYear(); }

  /* Forms (enquiry, CSR proposal, booking): each opens the visitor's own e-mail program with the
     details filled in. Nothing is stored on the website. To collect entries on the server instead,
     replace this block with a POST to your own form handler.
     Each field is written as "Label: value"; the label comes from data-l on the field. */
  var LABELS = { name: 'Name', org: 'Organisation', iam: 'I am', topic: 'Interested in', msg: 'Message' };
  Array.prototype.forEach.call(document.querySelectorAll('form.enq'), function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var lines = [], org = '', nm = '';
      Array.prototype.forEach.call(f.elements, function (el) {
        if (!el.name || el.type === 'submit') { return; }
        var val = (el.value || '').trim();
        if (el.name === 'org') { org = val; }
        if (el.name === 'name') { nm = val; }
        if (val) { lines.push((el.getAttribute('data-l') || LABELS[el.name] || el.name) + ': ' + val); }
      });
      var subject = (f.getAttribute('data-subject') || 'Website enquiry') + ': ' + (org || nm);
      var a = document.createElement('a');
      a.href = 'mailto:' + f.getAttribute('data-to') + '?subject=' + encodeURIComponent(subject) +
               '&body=' + encodeURIComponent(lines.join('\n') + '\n');
      a.click();
    });
  });
})();

/* iFactory monthly reports: month tabs and photograph thumbnails. Without this script every month is shown, one below the other. */
(function () {
  var box = document.querySelector('.months');
  if (!box) { return; }
  var tabs = Array.prototype.slice.call(box.querySelectorAll('[role="tab"]'));
  function show(tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab, p = document.getElementById(t.getAttribute('aria-controls'));
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      if (p) { p.hidden = !on; }
    });
    if (focus) { tab.focus(); }
  }
  box.classList.add('js');
  var start = tabs.filter(function (t) { return t.getAttribute('href') === location.hash; })[0] || tabs[0];
  show(start, false);
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function (e) { e.preventDefault(); show(t, false); });
    t.addEventListener('keydown', function (e) {
      var k = e.key, n = -1;
      if (k === 'ArrowRight') { n = (i + 1) % tabs.length; }
      else if (k === 'ArrowLeft') { n = (i - 1 + tabs.length) % tabs.length; }
      else if (k === 'Home') { n = 0; }
      else if (k === 'End') { n = tabs.length - 1; }
      else if (k === ' ') { e.preventDefault(); show(t, false); return; }
      if (n >= 0) { e.preventDefault(); show(tabs[n], true); }
    });
  });
  box.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('.athumbs button') : null;
    if (!b) { return; }
    var wrap = b.parentNode.parentNode, main = wrap.querySelector('img'), small = b.querySelector('img');
    main.src = small.getAttribute('src');
    Array.prototype.forEach.call(b.parentNode.children, function (x) { x.classList.toggle('on', x === b); });
  });
})();
