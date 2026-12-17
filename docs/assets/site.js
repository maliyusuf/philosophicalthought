// Philosophical Thought — menu, infographic viewer, filters and search.
// Videos are plain links to YouTube (so views count on the channel); nothing is embedded.
(function () {
  // Mobile menu
  var toggle = document.querySelector('.nav-toggle'), nav = document.getElementById('nav');
  if (toggle) toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
  });

  // Image viewer (infographics, poster previews)
  var modal = document.getElementById('modal'), mbody = modal.querySelector('.modal-body'), lastFocus;
  function openModal(html) {
    lastFocus = document.activeElement;
    mbody.innerHTML = html;
    modal.hidden = false;
    document.body.style.overflow = 'hidden';
    modal.querySelector('.modal-close').focus();
  }
  function closeModal() {
    modal.hidden = true; mbody.innerHTML = '';
    document.body.style.overflow = '';
    if (lastFocus) lastFocus.focus();
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-img],[data-close]');
    if (!t) return;
    if (t.hasAttribute('data-close')) return closeModal();
    if (t.dataset.img) {
      var cap = t.dataset.cap || '';
      openModal('<figure style="margin:0"><img src="' + t.dataset.img + '" alt="' + cap + '"><figcaption>' + cap + '</figcaption></figure>');
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !modal.hidden) closeModal(); });

  // Filters + search
  var grid = document.querySelector('.toolbar') && document.querySelector('.vlist');
  if (!grid) return;
  var cards = [].slice.call(grid.children), active = 'all', q = '';
  var input = document.querySelector('[data-search-input]'), empty = document.querySelector('.empty');
  function apply() {
    var shown = 0;
    cards.forEach(function (c) {
      var ok = (active === 'all' || c.dataset.trad === active) && (!q || c.dataset.search.indexOf(q) > -1);
      c.hidden = !ok; if (ok) shown++;
    });
    if (empty) empty.hidden = shown > 0;
  }
  document.querySelectorAll('.filter').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.filter').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on'); active = b.dataset.f; apply();
    });
  });
  if (input) input.addEventListener('input', function () { q = input.value.trim().toLowerCase(); apply(); });
})();
