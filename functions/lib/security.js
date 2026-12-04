// ブラウザ向けの守りの設定と security.txt（2026-12-04・自社の Cyber Drill の指摘から）。worker.js が全部の応答に付ける。
// worker.js（Worker の入口）は、処理以外の物を export できないので、ここに置く。

// HSTS は 5分から始める。問題が無ければ 31536000（1年）へ延ばす。includeSubDomains は付けない（下の名前は別の配信）。
// CSP は、枠に入れさせない指定だけ。読み込み元をしぼる指定は、ページの中の script を整理してから足す。
export const SECURITY_HEADERS = {
  'strict-transport-security': 'max-age=300',
  'x-frame-options': 'DENY',
  'content-security-policy': "frame-ancestors 'none'",
  'x-content-type-options': 'nosniff',
  'referrer-policy': 'strict-origin-when-cross-origin',
  'permissions-policy': 'camera=(), microphone=(), geolocation=()',
};

/** @param {Response} res @returns {Response} */
export const secure = (res) => {
  const out = new Response(res.body, res);
  for (const [k, v] of Object.entries(SECURITY_HEADERS)) out.headers.set(k, v);
  return out;
};

// 弱点に気づいた人が知らせる窓口（RFC 9116）。Expires は1年以内に置く決まり。
// 切れる前に延ばす（tests/worker-headers.test.mjs が、期限の30日前から落ちる）。
export const SECURITY_TXT = [
  'Contact: mailto:shingotakahashi@ngraph.jp',
  'Expires: 2027-11-30T00:00:00.000Z',
  'Preferred-Languages: ja, en',
  'Canonical: https://ngraph.jp/.well-known/security.txt',
  '',
].join('\n');

/** @returns {Response} */
export const securityTxt = () => new Response(SECURITY_TXT, {
  headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'public, max-age=86400' },
});
