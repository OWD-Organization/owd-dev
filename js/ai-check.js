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

  var trade = $('acTrade'), other = $('acOther');
  function syncOther() {
    var isOther = trade.value === 'other';
    $('acOtherWrap').hidden = !isOther;
    other.required = isOther;
  }
  trade.addEventListener('change', syncOther);

  function fail(message) {
    show('start');
    $('acError').textContent = message;
    $('acError').hidden = false;
  }

  start.addEventListener('submit', function (e) {
    e.preventDefault();
    $('acError').hidden = true;
    var data = new FormData(start);
    if (data.get('trade') === 'other') data.set('trade', data.get('tradeOther'));
    data.delete('tradeOther');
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
    var ready = result.score >= 80;
    var searches = result.asked.slice(0, 2).filter(function (a) { return a.result; });
    var named = searches.filter(function (a) { return a.result === 'Named you'; }).length;
    var summary = ready ? 'Your website is ready' : 'Your website needs work';
    if (searches.length) {
      summary += named ? (ready ? ', and' : ', but') + ' AI named you in ' + named + ' of ' + searches.length + ' searches.'
        : (ready ? ', but' : ', and') + ' AI did not name you in ' + searches.length + ' of ' + searches.length + ' searches.';
    } else summary += '.';
    $('acSummary').textContent = summary;
    $('acSite').textContent = result.domain;
    $('acScore').textContent = result.score;
    $('acVerdict').textContent = ready ? 'Well prepared' : result.score >= 55 ? 'Needs work' : 'Hard for AI to read';
    ['acChecks', 'acAsked', 'acIssues'].forEach(function (id) { $(id).textContent = ''; });
    result.checks.forEach(function (c) {
      var li = el('li', '', $('acChecks'));
      el('strong', c[0], li);
      el('span', c[1], li);
      el('small', 'Checked: ' + c[2], li);
    });
    result.asked.forEach(function (a) {
      var li = el('li', '', $('acAsked'));
      el('span', a.question, li);
      el('span', a.result || 'No answer', li);
    });
    var answered = result.asked.some(function (a) { return a.result; });
    $('acAskedNote').textContent = answered
      ? 'Asked on ' + new Date().toLocaleDateString('en-US') + ' using a test AI with web search. Results in ChatGPT may differ. Not part of the score.'
      : 'We could not get AI answers this time. Not part of the score.';
    $('acIssuesTitle').textContent = result.issues.length ? 'What is holding you back' : 'No major problems found on your home page';
    result.issues.forEach(function (i) {
      var li = el('li', '', $('acIssues'));
      el('strong', i.title, li);
      el('p', i.why, li);
    });
    show('result');
  });

  $('acAgain').addEventListener('click', function () { start.reset(); gate.reset(); syncOther(); show('start'); });
})();
