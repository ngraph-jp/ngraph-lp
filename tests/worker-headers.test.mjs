// worker.js の守りの設定・https への転送・security.txt（2026-12-04）
import assert from 'node:assert/strict';
import test from 'node:test';

// Workers にだけある HTMLRewriter の代わり（中身は変えずに返す）
globalThis.HTMLRewriter = class {
  on() { return this; }
  transform(res) { return res; }
};

const { default: worker } = await import('../worker.js');
const { SECURITY_HEADERS, SECURITY_TXT } = await import('../functions/lib/security.js');

test('worker.js は、処理（default）以外を export しない（Workers の入口は、ほかの物を出すと起動しない）', async () => {
  assert.deepEqual(Object.keys(await import('../worker.js')), ['default']);
});

const env = (type = 'text/html; charset=utf-8', status = 200) => ({
  ASSETS: { fetch: async () => new Response(status === 304 ? null : 'x', { status, headers: { 'content-type': type } }) },
});
const get = (url, e = env(), init) => worker.fetch(new Request(url, init), e, {});

const hasAll = (res) => {
  for (const [k, v] of Object.entries(SECURITY_HEADERS)) assert.equal(res.headers.get(k), v, k);
};

test('HTML・画像・404・304 のどの応答にも、守りの設定が付く', async () => {
  hasAll(await get('https://ngraph.jp/'));
  hasAll(await get('https://ngraph.jp/a.png', env('image/png')));
  hasAll(await get('https://ngraph.jp/none', env('text/html', 404)));
  hasAll(await get('https://ngraph.jp/', env('text/html', 304)));
});

test('公開を終えた場所（410）と API の 405 にも付く', async () => {
  const gone = await get('https://ngraph.jp/check');
  assert.equal(gone.status, 410);
  hasAll(gone);
  const m = await get('https://ngraph.jp/api/ask');
  assert.equal(m.status, 405);
  hasAll(m);
});

test('http で来たら、同じ場所の https へ 301 で送る（パスと ? 以降はそのまま）', async () => {
  for (const host of ['ngraph.jp', 'www.ngraph.jp']) {
    const res = await get(`http://${host}/fde/?a=1`);
    assert.equal(res.status, 301);
    assert.equal(res.headers.get('location'), `https://${host}/fde/?a=1`);
    assert.equal(res.headers.get('cache-control'), 'max-age=300');
    hasAll(res);
  }
});

test('手元の localhost は、http のままでも送らない', async () => {
  const res = await get('http://localhost:8787/');
  assert.equal(res.status, 200);
});

test('security.txt：連絡先と期限があり、期限は30日より先・1年以内', async () => {
  const res = await get('https://ngraph.jp/.well-known/security.txt');
  assert.equal(res.status, 200);
  assert.match(res.headers.get('content-type'), /^text\/plain/);
  const body = await res.text();
  assert.equal(body, SECURITY_TXT);
  assert.match(body, /^Contact: mailto:\S+@ngraph\.jp$/m);
  const exp = new Date(body.match(/^Expires: (.+)$/m)[1]);
  const days = (exp - Date.now()) / 86400000;
  assert.ok(days > 30, `security.txt の期限まで ${Math.floor(days)} 日。worker.js の Expires を延ばす`);
  assert.ok(days <= 366, '期限は1年以内に置く（RFC 9116）');
  hasAll(res);
});
