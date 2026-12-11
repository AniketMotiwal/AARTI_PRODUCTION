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

/* Motion: smooth scrolling with gentle momentum, reveal on scroll, floating particles in page heads that drift away from the pointer, reading bar.
   No libraries. Everything is skipped when the visitor has asked for reduced motion. */
(function () {
  if (!window.matchMedia || matchMedia('(prefers-reduced-motion: reduce)').matches) { return; }
  var root = document.documentElement;
  root.classList.add('fx');

  /* reading progress bar */
  var bar = document.createElement('div'); bar.className = 'fx-bar'; document.body.appendChild(bar);

  /* reveal on scroll, staggered within a group */
  var SEL = '.head,.card,.door,.award,.split>div,.stats>div,.person,.member,.acard,.mstats>div,.mach,ul.tick li,.chips li,.tl li,blockquote,form.enq,.profile,.credit,table,.hero .wrap>div,.hero figure,.phero .wrap>*,.cta-band .wrap>*,.ftg>div';
  var els = Array.prototype.slice.call(document.querySelectorAll(SEL));
  var seen = new Map();
  els.forEach(function (el) {
    var p = el.parentNode, i = seen.get(p) || 0; seen.set(p, i + 1);
    el.style.setProperty('--d', Math.min(i * 0.07, 0.42) + 's');
    el.classList.add('rv');
  });
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add('on'); }); }
  /* panels that become visible later (iFactory month tabs) */
  document.addEventListener('click', function () { setTimeout(function () {
    els.forEach(function (el) { var r = el.getBoundingClientRect(); if (r.top < innerHeight && r.bottom > 0) { el.classList.add('on'); } });
  }, 30); });

  /* smooth scrolling with momentum, for mouse wheels on computers only */
  var fine = matchMedia('(pointer: fine)').matches, target = scrollY, cur = scrollY, running = false;
  function maxY() { return document.documentElement.scrollHeight - innerHeight; }
  function scrollable(el) {
    for (; el && el !== document.body && el !== root; el = el.parentElement) {
      var s = getComputedStyle(el);
      if (/(auto|scroll)/.test(s.overflowY) && el.scrollHeight > el.clientHeight) { return true; }
    }
    return false;
  }
  function step() {
    cur += (target - cur) * 0.085;
    if (Math.abs(target - cur) < 0.5) { cur = target; running = false; }
    window.scrollTo(0, cur);
    if (running) { requestAnimationFrame(step); }
  }
  if (fine) {
    window.addEventListener('wheel', function (e) {
      if (e.ctrlKey || e.defaultPrevented || Math.abs(e.deltaX) > Math.abs(e.deltaY) || scrollable(e.target)) { return; }
      e.preventDefault();
      if (!running) { target = cur = scrollY; }
      var d = e.deltaMode === 1 ? e.deltaY * 36 : e.deltaMode === 2 ? e.deltaY * innerHeight : e.deltaY;
      target = Math.max(0, Math.min(maxY(), target + d));
      if (!running) { running = true; requestAnimationFrame(step); }
    }, { passive: false });
    /* keys, scrollbar dragging and anchor links use the browser's own scrolling; keep in step with it */
    ['keydown', 'mousedown', 'touchstart'].forEach(function (t) { window.addEventListener(t, function () { running = false; target = cur = scrollY; }, { passive: true }); });
  }
  window.addEventListener('scroll', function () {
    if (!running) { target = cur = scrollY; }
    var m = maxY(); bar.style.transform = 'scaleX(' + (m > 0 ? scrollY / m : 0) + ')';
  }, { passive: true });

  /* floating particles in the page head: short dashes in the logo colours that drift upwards and move away from the pointer */
  Array.prototype.forEach.call(document.querySelectorAll('.hero,.phero'), function (box) {
    var cv = document.createElement('canvas'); cv.className = 'fx-canvas'; cv.setAttribute('aria-hidden', 'true');
    box.insertBefore(cv, box.firstChild);
    var ctx = cv.getContext('2d'), dark = box.classList.contains('phero');
    var cols = dark ? ['#f2a900', '#18b4e6', '#ffffff', '#7fa2ff'] : ['#1546b0', '#18b4e6', '#f2a900', '#0a1f5c'];
    var W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2), P = [], mx = -9999, my = -9999, vis = true, t = 0;
    function size() {
      var r = box.getBoundingClientRect(); W = r.width; H = r.height;
      cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.round(Math.min(140, W * H / 9000)); P = [];
      for (var i = 0; i < n; i++) {
        var x = Math.random() * W, y = Math.random() * H;
        P.push({ x: x, y: y, hx: x, hy: y, vx: 0, vy: 0, a: Math.random() * 6.28, s: 0.6 + Math.random() * 1.6, c: cols[i % cols.length], f: 0.15 + Math.random() * 0.35, o: 0.25 + Math.random() * 0.5 });
      }
    }
    function frame() {
      if (!vis) { return; }
      t += 0.004; ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < P.length; i++) {
        var p = P[i];
        p.hy -= p.f; if (p.hy < -10) { p.hy = H + 10; p.y = p.hy; }
        var hx = p.hx + Math.sin(t * 2 + p.a) * 14, hy = p.hy + Math.cos(t * 1.6 + p.a) * 10;
        var dx = p.x - mx, dy = p.y - my, d2 = dx * dx + dy * dy, R = 150;
        if (d2 < R * R) { var d = Math.sqrt(d2) || 1, k = (1 - d / R) * 2.4; p.vx += dx / d * k; p.vy += dy / d * k; }
        p.vx += (hx - p.x) * 0.012; p.vy += (hy - p.y) * 0.012; p.vx *= 0.9; p.vy *= 0.9;
        p.x += p.vx; p.y += p.vy;
        var ang = Math.atan2(p.vy - p.f, p.vx) || p.a, L = 3 + p.s * 2.2 + Math.min(10, Math.hypot(p.vx, p.vy) * 2);
        ctx.globalAlpha = p.o; ctx.strokeStyle = p.c; ctx.lineWidth = p.s; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(p.x - Math.cos(ang) * L / 2, p.y - Math.sin(ang) * L / 2); ctx.lineTo(p.x + Math.cos(ang) * L / 2, p.y + Math.sin(ang) * L / 2); ctx.stroke();
      }
      ctx.globalAlpha = 1;
      requestAnimationFrame(frame);
    }
    box.addEventListener('pointermove', function (e) { var r = box.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; });
    box.addEventListener('pointerleave', function () { mx = my = -9999; });
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(size, 150); });
    size();
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { var was = vis; vis = es[0].isIntersecting; if (vis && !was) { requestAnimationFrame(frame); } }).observe(box);
    }
    requestAnimationFrame(frame);
  });
})();
