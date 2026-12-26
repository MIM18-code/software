// node --test scripts/check-releases.mjs
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { runInNewContext } from 'node:vm';

const client = readFileSync(new URL('../assets/site.js', import.meta.url), 'utf8');
const releases = JSON.parse(readFileSync(new URL('../releases.json', import.meta.url), 'utf8'));

async function refresh(app, latest, pinned = releases[app].dmg) {
  const fields = {};
  const document = {
    querySelector(selector) {
      if (selector === '[data-app="' + app + '"][data-href="dmg"]') return { href: pinned };
      return selector === '[data-app="' + app + '"]';
    },
    querySelectorAll(selector) {
      if (selector === '.copy') return [];
      const field = selector.match(/data-(?:href|field)="(\w+)"/)[1];
      fields[field] = { dataset: {}, nextElementSibling: { textContent: 'GPL-3.0, 1 MB' } };
      return [fields[field]];
    },
  };
  const fetch = async () => ({ ok: true, json: async () => [{ draft: true }, latest] });
  runInNewContext(client, { document, fetch });
  await new Promise(resolve => setImmediate(resolve));
  return fields;
}

for (const [app, release] of Object.entries(releases)) {
  if (!release.dmg) continue;
  test(app + ' changes the download links together', async () => {
    const assets = ['dmg', 'source', 'sums'].filter(key => release[key]).map(key => ({
      name: release[key].split('/').pop(), browser_download_url: release[key], state: 'uploaded', size: 2300000,
    }));
    const checksum = 'a'.repeat(64);
    assets[0].digest = 'sha256:' + checksum;
    const latest = { tag_name: release.release.split('/').pop(), name: 'New version', html_url: release.release, assets, body: 'SHA-256: ' + 'b'.repeat(64) };
    const fields = await refresh(app, latest);
    assert.equal(fields.version.textContent, latest.name);
    assert.equal(fields.sha.textContent, 'DMG SHA-256: ' + checksum);
    for (const key of ['dmg', 'source', 'sums']) {
      if (release[key]) assert.equal(fields[key].href, release[key]);
    }
    if (release.source) assert.equal(fields.source.nextElementSibling.textContent, 'GPL-3.0, 2.3 MB');
    for (const asset of assets) {
      const partial = assets.filter(item => item !== asset);
      assert.deepEqual(await refresh(app, { ...latest, assets: partial }), {});
      partial.push({ ...asset, state: 'starter' });
      assert.deepEqual(await refresh(app, { ...latest, assets: partial }), {});
    }
  });
}

for (const app of ['backlot', 'cold-open']) {
  test(app + ' keeps its published Mac download when GitHub has older or mixed files', async () => {
    const product = app === 'backlot' ? 'Backlot' : 'ColdOpen';
    const release = (v, sourceVersion = v) => {
      const base = 'https://github.com/MIM18-code/' + app + '/releases/';
      const files = [product + '-' + v + '.dmg', product + '-' + sourceVersion + '-source.tar.gz', 'SHA256SUMS'];
      return {
        draft: false, tag_name: 'v' + v, html_url: base + 'tag/v' + v,
        assets: files.map(name => ({ name, browser_download_url: base + 'download/v' + v + '/' + name, size: 3500000 })),
      };
    };
    const check = (current, next, source) => refresh(app, release(next, source), release(current).assets[0].browser_download_url);
    assert.deepEqual(await check('0.8.0-beta.10', '0.8.0-beta.9'), {});
    assert.deepEqual(await check('0.8.0', '0.8.0-beta.10'), {});
    assert.deepEqual(await check('0.8.0-beta.9', '0.8.0-beta.10', '0.8.0-beta.9'), {});
    for (const [current, next] of [['0.8.0-beta.9', '0.8.0-beta.10'], ['0.8.0-beta.10', '0.8.0'], ['0.8.0', '0.8.1-beta.1']]) {
      const fields = await check(current, next);
      assert.equal(fields.dmg.href, release(next).assets[0].browser_download_url);
      assert.equal(fields.source.href, release(next).assets[1].browser_download_url);
    }
  });
}
