// Mobile navigation toggle.
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (!toggle || !nav) return;

  toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent = open ? 'Close' : 'Menu';
  });
})();

// Keep the footer copyright year current; the HTML carries a fallback.
(function () {
  var year = String(new Date().getFullYear());
  var slots = document.querySelectorAll('.copyright-year');
  for (var i = 0; i < slots.length; i++) {
    slots[i].textContent = year;
  }
})();
