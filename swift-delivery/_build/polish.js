(function () {
  'use strict';
  var root = document.documentElement;
  var MOTION = root.classList.contains('js-motion');
  var FINE = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* hero headline: wrap each word so it can flip up; the orange chip lands as a stamp */
  var title = document.querySelector('.hero-title');
  if (title) {
    var i = 0, kids = Array.prototype.slice.call(title.children);
    kids.forEach(function (el) {
      if (el.classList.contains('bg-primary')) {
        var w = document.createElement('span'); w.className = 'w stamp'; w.style.setProperty('--i', i++);
        title.insertBefore(w, el); w.appendChild(el); return;
      }
      var words = el.textContent.trim().split(/\s+/); el.textContent = '';
      words.forEach(function (word, k) {
        var w = document.createElement('span'); w.className = 'w'; w.style.setProperty('--i', i++);
        w.textContent = word; el.appendChild(w);
        if (k < words.length - 1) el.appendChild(document.createTextNode(' '));
      });
    });
  }

  /* route progress inside the sticky nav */
  var bar = document.querySelector('[data-nav] .bg-ink.rounded-lg');
  var prog = null;
  if (bar) {
    bar.classList.add('nav-bar');
    prog = document.createElement('div'); prog.className = 'route-progress'; prog.setAttribute('aria-hidden', 'true');
    prog.innerHTML = '<i></i><b></b>'; bar.appendChild(prog);
  }

  /* hero world: wrap so scroll can tilt it without fighting the pointer parallax */
  var scene = document.querySelector('[data-scene3d]');
  var tiltInner = null;
  if (scene && MOTION) {
    var outer = document.createElement('div'); outer.className = 'scene-tilt';
    tiltInner = document.createElement('div'); tiltInner.className = 'scene-tilt-inner';
    scene.parentNode.insertBefore(outer, scene); outer.appendChild(tiltInner); tiltInner.appendChild(scene);
  }

  /* signature move: a courier drives the dashed route from the hub to the door */
  var route = document.getElementById('hero-route');
  if (route && MOTION) {
    var NS = 'http://www.w3.org/2000/svg';
    var g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'courier-dot');
    g.innerHTML = '<circle r="10" fill="#ff4d00" stroke="#1a120b" stroke-width="3"></circle><circle r="3.5" fill="#d8f34e"></circle>' +
      '<animateMotion dur="5.5s" repeatCount="indefinite" calcMode="spline" keyPoints="0;1" keyTimes="0;1" keySplines="0.45 0 0.25 1"><mpath href="#hero-route"></mpath></animateMotion>';
    route.parentNode.appendChild(g);
  }

  /* magnetic primary buttons */
  if (MOTION && FINE) {
    var mags = document.querySelectorAll('.hero-cta button, .cta button');
    Array.prototype.forEach.call(mags, function (b) {
      b.setAttribute('data-magnetic', '');
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        var x = (e.clientX - r.left - r.width / 2) * 0.18, y = (e.clientY - r.top - r.height / 2) * 0.28;
        b.style.transform = 'translate3d(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px,0)';
      });
      b.addEventListener('pointerleave', function () { b.style.transform = ''; });
    });
  }

  /* one rAF loop for every scroll-linked effect */
  var ticking = false;
  function onScroll() {
    ticking = false;
    var vh = window.innerHeight, sy = window.scrollY || window.pageYOffset;
    var max = Math.max(1, document.documentElement.scrollHeight - vh);
    if (prog) {
      var p = Math.min(1, Math.max(0, sy / max));
      prog.style.setProperty('--p', p.toFixed(4));
      prog.style.setProperty('--w', prog.clientWidth + 'px');
    }
    if (!MOTION) return;
    if (tiltInner) {
      var r = tiltInner.getBoundingClientRect();
      var t = Math.min(1, Math.max(-1, (r.top + r.height / 2 - vh / 2) / vh)); // 1 below, 0 centred, -1 above
      tiltInner.style.transform = 'rotateX(' + (t * 10).toFixed(2) + 'deg) translate3d(0,' + (t * 24).toFixed(1) + 'px,0) scale(' + (1 - Math.abs(t) * 0.04).toFixed(3) + ')';
    }
  }
  function req() { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }
  window.addEventListener('scroll', req, { passive: true });
  window.addEventListener('resize', req);
  onScroll();

  /* printing or saving as PDF: show everything */
  window.addEventListener('beforeprint', function () {
    Array.prototype.forEach.call(document.querySelectorAll('[data-reveal],[data-reveal-group],[data-reveal-group] > *'), function (el) { el.classList.add('is-in'); });
  });
})();
