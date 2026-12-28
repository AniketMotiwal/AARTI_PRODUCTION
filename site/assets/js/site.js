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

  /* smooth scrolling with momentum, for mouse wheels only; touchpads and touch screens keep the browser's own scrolling.
     Each step must use behavior 'instant': the stylesheet has scroll-behavior:smooth, and a plain scrollTo on every frame
     would restart the browser's own animation each time, so the page would stick and then jump. */
  var target = 0, cur = 0, running = false, lastT = 0, lastWheel = -1e9, glide = false;
  function maxY() { return root.scrollHeight - innerHeight; }
  function scrollable(el) {
    for (; el && el !== document.body && el !== root; el = el.parentElement) {
      if (el.scrollHeight > el.clientHeight && /(auto|scroll)/.test(getComputedStyle(el).overflowY)) { return true; }
    }
    return false;
  }
  function step(ts) {
    if (!running) { return; }
    var dt = lastT ? Math.min(50, ts - lastT) : 16; lastT = ts;
    cur += (target - cur) * (1 - Math.exp(-dt / 130));   /* same speed on 60 Hz and 144 Hz screens */
    if (Math.abs(target - cur) < 0.5) { cur = target; running = false; }
    window.scrollTo({ top: cur, behavior: 'instant' });
    if (running) { requestAnimationFrame(step); }
  }
  if (matchMedia('(pointer: fine)').matches) {
    window.addEventListener('wheel', function (e) {
      if (e.ctrlKey || e.shiftKey || !e.cancelable || e.defaultPrevented || Math.abs(e.deltaX) > Math.abs(e.deltaY)) { return; }
      /* decided once at the start of each gesture: a wheel notch is a big step, a touchpad starts with small ones */
      if (e.timeStamp - lastWheel > 200) { glide = (e.deltaMode !== 0 || Math.abs(e.deltaY) >= 50) && !scrollable(e.target); }
      lastWheel = e.timeStamp;
      if (!glide) { running = false; return; }
      e.preventDefault();
      if (!running) { target = cur = scrollY; }
      var d = e.deltaMode === 1 ? e.deltaY * 36 : e.deltaMode === 2 ? e.deltaY * innerHeight : e.deltaY;
      target = Math.max(0, Math.min(maxY(), target + d));
      if (!running) { running = true; lastT = 0; requestAnimationFrame(step); }
    }, { passive: false });
    /* keys, scrollbar dragging and links use the browser's own scrolling, so stop the glide */
    ['keydown', 'mousedown', 'touchstart'].forEach(function (t) { window.addEventListener(t, function () { running = false; }, { passive: true }); });
  }
  var queued = false;
  function progress() {
    queued = false;
    var m = root.scrollHeight - innerHeight; bar.style.transform = 'scaleX(' + (m > 0 ? scrollY / m : 0) + ')';
  }
  window.addEventListener('scroll', function () {
    if (!queued) { queued = true; requestAnimationFrame(progress); }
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

/* Numbers count up when they come into view; spotlight on cards; headline words rise in; buttons lean towards the pointer. */
(function () {
  if (!window.matchMedia || matchMedia('(prefers-reduced-motion: reduce)').matches) { return; }

  /* count-up: the first number inside the element animates from 0 to its value, the rest of the text stays */
  var nums = document.querySelectorAll('.stats b,.mstats dd,.badge10 b,[data-count]');
  function run(el) {
    var tpl = el.getAttribute('data-final') || el.textContent;
    el.setAttribute('data-final', tpl);
    var parts = tpl.split(/(\d[\d,]*(?:\.\d+)?)/), t0 = null, D = 1800;
    function fmt(v, s) {
      var dec = (s.split('.')[1] || '').length, n = v.toFixed(dec);
      return s.indexOf(',') > -1 ? Number(n).toLocaleString('en-IN', { minimumFractionDigits: dec }) : n;
    }
    function tick(ts) {
      if (t0 === null) { t0 = ts; }
      var k = Math.min(1, (ts - t0) / D), e = 1 - Math.pow(1 - k, 4);
      el.textContent = parts.map(function (p, i) { return i === 1 ? fmt(parseFloat(p.replace(/,/g, '')) * e, p) : p; }).join('');
      if (k < 1) { requestAnimationFrame(tick); } else { el.textContent = tpl; }
    }
    requestAnimationFrame(tick);
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } });
    }, { threshold: 0.6 });
    Array.prototype.forEach.call(nums, function (el) { el.classList.add('count'); io.observe(el); });
    /* month tabs on the iFactory page: count again when a month is opened */
    document.addEventListener('click', function (ev) {
      var t = ev.target.closest && ev.target.closest('[role="tab"]');
      if (!t) { return; }
      setTimeout(function () {
        var p = document.getElementById(t.getAttribute('aria-controls'));
        if (p) { Array.prototype.forEach.call(p.querySelectorAll('.mstats dd'), run); }
      }, 20);
    });
  }

  /* spotlight follows the pointer */
  document.addEventListener('pointermove', function (e) {
    var c = e.target.closest && e.target.closest('.card,.door');
    if (!c) { return; }
    var r = c.getBoundingClientRect();
    c.style.setProperty('--mx', (e.clientX - r.left) + 'px');
    c.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }, { passive: true });

  /* page headline: words rise in one after another */
  var h = document.querySelector('.hero h1,.phero h1');
  if (h && !h.querySelector('*')) {
    var w = h.textContent.trim().split(/\s+/);
    h.setAttribute('aria-label', h.textContent.trim());
    h.innerHTML = w.map(function (x, i) { return '<span class="fxw" aria-hidden="true" style="--wd:' + (0.15 + i * 0.08) + 's">' + x.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span>'; }).join(' ');
    h.getBoundingClientRect();
    requestAnimationFrame(function () { requestAnimationFrame(function () { h.classList.add('fxgo'); }); });
    setTimeout(function () { h.classList.add('fxgo'); }, 400);
  }

  /* buttons lean a little towards the pointer */
  if (matchMedia('(pointer: fine)').matches) {
    Array.prototype.forEach.call(document.querySelectorAll('.btn,.nav .cta'), function (b) {
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        b.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * 0.18) + 'px,' + ((e.clientY - r.top - r.height / 2) * 0.3 - 2) + 'px)';
      });
      b.addEventListener('pointerleave', function () { b.style.transform = ''; });
    });
  }
})();

/* iFactory slideshow: moves to the next photograph every 4.5 seconds, pauses while the pointer is on it, and thumbnails pick a photograph */
(function () {
  var box = document.querySelector('.ifs');
  if (!box) { return; }
  var slides = box.querySelectorAll('.ifs-slide'), th = box.querySelectorAll('.ifs-thumbs button'), bar = box.querySelector('.ifs-bar i');
  var n = slides.length, cur = 0, DUR = 4500, t0 = null, paused = false, still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var controls = box.parentElement.querySelector('.home-controls'), stopped = false;
  if (controls) {
    var toggle = controls.querySelector('button'), startX, startY;
    toggle.hidden = !!still;
    toggle.addEventListener('click', function () {
      stopped = !stopped;
      toggle.textContent = stopped ? '▶' : 'Ⅱ';
      toggle.setAttribute('aria-label', stopped ? 'Play slideshow' : 'Pause slideshow');
    });
    box.addEventListener('touchstart', function (e) {
      startX = e.touches[0].clientX; startY = e.touches[0].clientY;
    }, {passive:true});
    box.addEventListener('touchend', function (e) {
      var dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(e.changedTouches[0].clientY - startY)) show(cur + (dx < 0 ? 1 : -1));
      paused = false;
    }, {passive:true});
  }
  function show(i) {
    cur = (i + n) % n;
    for (var k = 0; k < n; k++) { slides[k].classList.toggle('on', k === cur); th[k].classList.toggle('on', k === cur); }
    if (controls) controls.querySelector('.cap').textContent = slides[cur].querySelector('img').alt;
    for (var j = 0; j < n; j++) {
      slides[j].setAttribute('aria-hidden', j !== cur);
      th[j].setAttribute('aria-pressed', j === cur);
    }
    t0 = null;
  }
  show(0);
  Array.prototype.forEach.call(th, function (b, i) { b.addEventListener('click', function () { show(i); }); });
  box.addEventListener('pointerenter', function () { paused = true; });
  box.addEventListener('pointerleave', function () { paused = false; });
  if (still) { if (bar) { bar.parentNode.style.display = 'none'; } return; }
  var last = 0;
  function tick(ts) {
    var dt = last ? ts - last : 0; last = ts;
    if (t0 === null) { t0 = 0; }
    if (!paused && !stopped && !document.hidden) { t0 += dt; }
    if (bar) { bar.style.transform = 'scaleX(' + Math.min(1, t0 / DUR) + ')'; }
    if (t0 >= DUR) { show(cur + 1); }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
})();

/* Up and down buttons: the up button appears once the page has been scrolled, the down button moves one screen down until the end. */
(function () {
  var box = document.createElement('div'); box.className = 'fx-nav';
  var arrow = function (d) { return '<svg class="arw" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + d + '"/></svg>'; };
  box.innerHTML = '<button type="button" class="up hide" aria-label="Scroll to the top">' +
    '<svg class="ring" viewBox="0 0 58 58" aria-hidden="true"><circle cx="29" cy="29" r="27"/></svg>' + arrow('M12 19V5M5 12l7-7 7 7') + '</button>' +
    '<button type="button" class="down" aria-label="Scroll down">' + arrow('M12 5v14M5 12l7 7 7-7') + '</button>';
  document.body.appendChild(box);
  var up = box.querySelector('.up'), down = box.querySelector('.down'), ring = box.querySelector('circle');
  var smooth = !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) ? 'smooth' : 'auto';
  up.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: smooth }); });
  down.addEventListener('click', function () { window.scrollBy({ top: Math.round(innerHeight * 0.8), behavior: smooth }); });
  function update() {
    var m = document.documentElement.scrollHeight - innerHeight, p = m > 0 ? scrollY / m : 0;
    up.classList.toggle('hide', scrollY < 300);
    down.classList.toggle('hide', scrollY >= m - 40);
    ring.style.strokeDashoffset = 170 * (1 - p);
  }
  var queued = false;
  window.addEventListener('scroll', function () {
    if (!queued) { queued = true; requestAnimationFrame(function () { queued = false; update(); }); }
  }, { passive: true });
  window.addEventListener('resize', update);
  update();
})();

const bookingFacility = document.querySelector('#book select[name="facility"]');
if (bookingFacility && new URLSearchParams(location.search).get('facility') === 'CPM') {
  bookingFacility.value = 'Centre for Precision Manufacturing';
}

// Conference highlights on the home page.
(() => {
  const root = document.querySelector('.vision');
  if (!root) return;
  const slides = [...root.querySelectorAll('.vision-slide')];
  const nav = root.querySelector('.vision-nav');
  const [prev, next, pause] = nav.querySelectorAll('button');
  const frames = root.querySelector('.vision-frames');
  let index = 0, timer, start;
  let paused = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let visible = false;
  function schedule() {
    clearTimeout(timer);
    if (!paused && visible && !document.hidden) timer = setTimeout(() => show(1), 7000);
  }
  function show(step) {
    slides[index].hidden = true;
    index = (index + step + slides.length) % slides.length;
    slides[index].hidden = false;
    nav.querySelector('span').textContent = String(index + 1).padStart(2, '0');
    nav.querySelector('progress').value = index + 1;
    slides[(index + 1) % slides.length].querySelector('img').loading = 'eager';
    schedule();
  }
  function playback(stop) {
    paused = stop;
    pause.textContent = stop ? '▶' : 'Ⅱ';
    pause.setAttribute('aria-label', stop ? 'Play slideshow' : 'Pause slideshow');
    frames.setAttribute('aria-live', stop ? 'polite' : 'off');
    schedule();
  }
  function manual(step) { playback(true); show(step); }
  prev.onclick = () => manual(-1);
  next.onclick = () => manual(1);
  pause.onclick = () => playback(!paused);
  root.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') manual(1);
    if (e.key === 'ArrowLeft') manual(-1);
  });
  root.addEventListener('touchstart', e => { start = e.touches[0]; }, {passive:true});
  root.addEventListener('touchend', e => {
    if (!start) return;
    const dx = e.changedTouches[0].clientX - start.clientX;
    const dy = e.changedTouches[0].clientY - start.clientY;
    if (Math.abs(dx) > Math.max(45, Math.abs(dy))) manual(dx < 0 ? 1 : -1);
  });
  nav.hidden = false;
  playback(paused);
  slides[1].querySelector('img').loading = 'eager';
  document.addEventListener('visibilitychange', schedule);
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; schedule(); }).observe(root);
})();
