// Contact form: submits to Formspree in the background so the visitor stays
// on the page, matching the original site's inline "Thanks" confirmation.
(function () {
  var form = document.getElementById('contact-form');
  var status = document.getElementById('form-status');
  if (!form || !status) return;

  var PLACEHOLDER = 'YOUR_FORM_ID';

  function show(message, isError) {
    status.textContent = message;
    status.classList.toggle('form-status--error', Boolean(isError));
    status.hidden = false;
  }

  // Not configured yet — disable rather than silently swallow messages.
  if (form.action.indexOf(PLACEHOLDER) !== -1) {
    Array.prototype.forEach.call(
      form.querySelectorAll('input, textarea, button'),
      function (el) { el.disabled = true; }
    );
    show('The message form isn’t connected yet — please email aliss@adventuresincolour.co.uk in the meantime.', true);
    return;
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();

    var button = form.querySelector('button[type="submit"]');
    var original = button ? button.textContent : '';
    if (button) { button.disabled = true; button.textContent = 'Sending…'; }
    status.hidden = true;

    fetch(form.action, {
      method: 'POST',
      body: new FormData(form),
      headers: { Accept: 'application/json' }
    })
      .then(function (response) {
        if (!response.ok) throw new Error('Bad response');
        form.reset();
        show('Thanks, I’ll be in touch soon!', false);
      })
      .catch(function () {
        show(
          'Sorry, something went wrong sending that. Please email aliss@adventuresincolour.co.uk instead.',
          true
        );
      })
      .then(function () {
        if (button) { button.disabled = false; button.textContent = original; }
      });
  });
})();
