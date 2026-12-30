(function () {
  var $ = function (id) { return document.getElementById(id); };
  var start = $('acStart'), gate = $('acGate'), result = null;

  function show(step) {
    document.querySelectorAll('[data-step]').forEach(function (el) { el.hidden = el.dataset.step !== step; });
    var heading = document.querySelector('[data-step="' + step + '"] h2');
    if (heading) heading.focus();
    scrollTo(0, 0);
  }

  function el(tag, text, parent) {
    var node = document.createElement(tag);
    node.textContent = text;
    parent.appendChild(node);
    return node;
  }

  function fail(message) {
    show('start');
    $('acError').textContent = message;
    $('acError').hidden = false;
  }

  start.addEventListener('submit', function (e) {
    e.preventDefault();
    $('acError').hidden = true;
    var data = new FormData(start);
    show('running');
    fetch('/api/ai-check/?' + new URLSearchParams(data))
      .then(function (r) { return r.json().then(function (body) { if (!r.ok) throw body; return body; }); })
      .then(function (body) { result = body; show('gate'); })
      .catch(function (err) {
        fail(err && err.error === 'unreadable_site'
          ? 'We could not read that website. Check the address and try again.'
          : 'The check is not available right now. Please try again.');
      });
  });

  gate.addEventListener('submit', function (e) {
    e.preventDefault(); // Prototype: the details are not sent anywhere.
    $('acScore').textContent = result.score;
    $('acVerdict').textContent = result.score >= 80 ? 'Well prepared' : result.score >= 55 ? 'Needs work' : 'Hard for AI to read';
    $('acSite').textContent = result.domain + ' · website readiness';
    ['acChecks', 'acAsked', 'acIssues'].forEach(function (id) { $(id).textContent = ''; });
    result.checks.forEach(function (c) {
      var li = el('li', '', $('acChecks'));
      el('strong', c[0], li);
      el('span', c[1], li);
    });
    result.asked.forEach(function (a) {
      var li = el('li', '', $('acAsked'));
      el('span', a.question, li);
      el('span', a.result || 'Pending', li);
    });
    var answered = result.asked.filter(function (a) { return a.result; }).length;
    $('acAskedNote').textContent = answered
      ? 'A snapshot from ' + new Date().toLocaleDateString('en-US') + '. AI answers change. Not included in the score.'
      : 'Not asked yet. This part is not included in the score.';
    $('acIssuesTitle').textContent = result.issues.length ? 'What is holding you back' : 'No major problems found on your home page';
    result.issues.forEach(function (i) {
      var li = el('li', '', $('acIssues'));
      el('strong', i.title, li);
      el('p', i.why, li);
    });
    show('result');
  });

  $('acAgain').addEventListener('click', function () { start.reset(); gate.reset(); show('start'); });
})();
