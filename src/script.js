// Guarda el idioma que el visitante elige con el selector, para no volver a redirigirle.
document.querySelectorAll('.langs a').forEach(function (a) {
  a.addEventListener('click', function () {
    try { localStorage.setItem('idioma', a.lang); } catch (e) {}
  });
});

// Contador de visitas (GoatCounter). Solo se muestra a partir de MIN_VISITAS; si no responde, no se ve nada.
(function () {
  var MIN_VISITAS = 500;
  var el = document.getElementById('visitas');
  if (!el || !window.fetch || !/luisarevalo\.es$/.test(location.hostname)) return;
  fetch('https://luisarevalo.goatcounter.com/counter/TOTAL.json')
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (d) {
      if (!d || !d.count) return;
      var n = parseInt(String(d.count).replace(/\D/g, ''), 10);
      if (!(n >= MIN_VISITAS)) return;
      el.textContent = n.toLocaleString(document.documentElement.lang || 'es') + ' ' + el.dataset.label;
      el.hidden = false;
    })
    .catch(function () {});
})();

// Filtro de temas del blog. Las ideas sin publicar solo se ven con "Todos".
(function () {
  var bar = document.querySelector('.topic-filter');
  if (!bar) return;
  var items = document.querySelectorAll('.posts > li');
  var empty = document.querySelector('.topic-empty');
  bar.hidden = false;
  bar.addEventListener('click', function (e) {
    var btn = e.target.closest('.topic');
    if (!btn) return;
    var topic = btn.dataset.topic;
    bar.querySelectorAll('.topic').forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
    var shown = 0;
    items.forEach(function (li) {
      var tags = (li.dataset.tags || '').split(' ');
      var show = !topic || tags.indexOf(topic) !== -1;
      li.hidden = !show;
      if (show) shown++;
    });
    if (empty) empty.hidden = shown > 0;
  });
})();

// Interruptor "Humano / Agente": muestra la misma página en Markdown (index.html.md), para leerla o
// copiarla a una IA. La elección se recuerda al cambiar de página.
(function () {
  var sw = document.querySelector('.mode');
  var main = document.querySelector('main');
  if (!sw || !main || !window.fetch) return;
  var root = document.documentElement;
  var agentLink = sw.querySelector('[data-mode="agente"]');
  var view = null;

  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function linkify(s) {
    return esc(s).replace(/https?:\/\/[^\s)<]+/g, function (u) { return '<a href="' + u + '">' + u + '</a>'; });
  }
  function mark(agent) {
    sw.querySelectorAll('a').forEach(function (a) {
      if ((a.dataset.mode === 'agente') === agent) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
    });
  }
  function human() {
    root.classList.remove('agent');
    if (view) view.hidden = true;
    mark(false);
  }
  function agent() {
    root.classList.add('agent');
    mark(true);
    if (view) { view.hidden = false; return; }
    fetch(agentLink.getAttribute('href'))
      .then(function (r) { if (!r.ok) throw r; return r.text(); })
      .then(function (md) {
        view = document.createElement('main');
        view.className = 'agent-view';
        view.innerHTML = '<section><div class="wrap"><div class="agent-bar"><span>' + esc(sw.dataset.note) +
          '</span><button type="button">' + esc(sw.dataset.copy) + '</button></div><pre></pre></div></section>';
        view.querySelector('pre').innerHTML = linkify(md);
        var btn = view.querySelector('button');
        btn.addEventListener('click', function () {
          navigator.clipboard.writeText(md).then(function () {
            btn.textContent = sw.dataset.copied;
            setTimeout(function () { btn.textContent = sw.dataset.copy; }, 1600);
          });
        });
        main.after(view);
      })
      .catch(function () { human(); });
  }
  sw.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-mode]');
    if (!a) return;
    e.preventDefault();
    var isAgent = a.dataset.mode === 'agente';
    try { localStorage.setItem('modo', isAgent ? 'agente' : 'humano'); } catch (err) {}
    if (isAgent) agent(); else human();
  });
  if (root.classList.contains('agent')) agent();
})();
