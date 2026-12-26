// Copy buttons
document.querySelectorAll('.copy').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var text = document.getElementById(btn.dataset.copy).textContent;
    var done = function () {
      btn.textContent = 'Copied';
      setTimeout(function () { btn.textContent = 'Copy'; }, 1600);
    };
    try {
      navigator.clipboard.writeText(text).then(done, function () { btn.textContent = 'Select and copy'; });
    } catch (e) { btn.textContent = 'Select and copy'; }
  });
});

// Pick up new releases from GitHub so the pages don't go stale.
// The links written into the HTML are the fallback if this fails.
var APPS = {
  'cold-open':     { repo: 'MIM18-code/cold-open', prefix: /^Cold Open\s+/i, dmg: /^ColdOpen-.*\.dmg$/, source: /-source\.tar\.gz$/, sums: /^SHA256SUMS$/ },
  'backlot':       { repo: 'MIM18-code/homebrew-backlot', prefix: /^Backlot\s+/i, dmg: /^Backlot-.*\.dmg$/, source: /-source\.tar\.gz$/, sums: /^SHA256SUMS$/ },
  'dumptruck':     { repo: 'MIM18-code/dumptruck', prefix: /^Dumptruck\s+/i, dmg: /\.dmg$/ },
  'lacquer':       { repo: 'MIM18-code/lacquer', prefix: /^Lacquer\s+/i, dmg: /^Lacquer-.*\.dmg$/, source: /-source\.tar\.gz$/, sums: /^SHA256SUMS$/ },
  'writers-block': { repo: 'MIM18-code/writers-block-releases', prefix: /^Writers Block\s+/i, dmg: /^WritersBlock-.*\.dmg$/, sums: /^SHA256SUMS$/ }
};
// The release feed can lag behind the published page. A final version follows all its betas.
function macVersion(tag) {
  var m = /^v(\d+)\.(\d+)\.(\d+)(?:-beta\.(\d+))?$/.exec(tag);
  return m && [Number(m[1]), Number(m[2]), Number(m[3]), m[4] ? Number(m[4]) : Infinity];
}
function matchesMacRelease(app, tag, dmg, source) {
  var next = macVersion(tag);
  if (!next) return false;
  var stem = (app === 'backlot' ? 'Backlot-' : 'ColdOpen-') + tag.slice(1);
  if (dmg.name !== stem + '.dmg' || source.name !== stem + '-source.tar.gz') return false;
  var link = document.querySelector('[data-app="' + app + '"][data-href="dmg"]');
  var pin = link && /\/download\/([^/]+)\//.exec(link.href);
  var current = pin && macVersion(pin[1]);
  if (!current) return false;
  for (var i = 0; i < next.length; i++) {
    if (next[i] !== current[i]) return next[i] > current[i];
  }
  return true;
}
function setAll(app, attr, key, fn) {
  document.querySelectorAll('[data-app="' + app + '"][' + attr + '="' + key + '"]').forEach(fn);
}
Object.keys(APPS).forEach(function (app) {
  // Only ask GitHub about the apps this page shows.
  if (!document.querySelector('[data-app="' + app + '"]')) return;
  var cfg = APPS[app];
  fetch('https://api.github.com/repos/' + cfg.repo + '/releases?per_page=10')
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (list) {
      var rel = list.find(function (r) { return !r.draft; });
      if (!rel) return;
      var find = function (re) {
        return re && rel.assets.find(function (a) {
          return a.browser_download_url && (!a.state || a.state === 'uploaded') && re.test(a.name);
        });
      };
      var dmg = find(cfg.dmg), source = find(cfg.source), sums = find(cfg.sums);
      // Keep the previous download set until this release has all its files.
      if (!dmg || (cfg.source && !source) || (cfg.sums && !sums)) return;
      if ((app === 'cold-open' || app === 'backlot') && !matchesMacRelease(app, rel.tag_name, dmg, source)) return;
      var version = (rel.name || rel.tag_name).replace(cfg.prefix, '').replace(/^v/, '');
      var mb = Math.round(dmg.size / 1e6) + ' MB';
      setAll(app, 'data-field', 'version', function (el) { el.textContent = version; });
      setAll(app, 'data-field', 'size', function (el) { el.textContent = mb; });
      setAll(app, 'data-href', 'dmg', function (el) { el.href = dmg.browser_download_url; });
      setAll(app, 'data-href', 'release', function (el) { el.href = rel.html_url; });
      if (source) setAll(app, 'data-href', 'source', function (el) {
        el.href = source.browser_download_url;
        var note = el.nextElementSibling;
        if (note && source.size) {
          var size = Math.round(source.size / 1e5) / 10;
          note.textContent = note.textContent.replace(/[0-9.]+ MB$/, size + ' MB');
        }
      });
      if (sums) setAll(app, 'data-href', 'sums', function (el) { el.href = sums.browser_download_url; });
      // Prefer the digest of the actual installer. Older releases only give it in the notes.
      var sha = /^sha256:([0-9a-f]{64})$/i.exec(dmg.digest) || /SHA-256:\s*`?([0-9a-f]{64})/i.exec(rel.body);
      setAll(app, 'data-field', 'sha', function (el) {
        if (sha) el.textContent = 'DMG SHA-256: ' + sha[1];
        else if (el.dataset.file !== dmg.name) el.hidden = true;
      });
    })
    .catch(function () { /* keep the built-in links */ });
});
