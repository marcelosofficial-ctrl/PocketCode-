'use strict';
// Security probes and asserts, run through the same runner as the app. Any FAILED row blocks a release.
(async () => {
  const OUT = 'https://example.com/';
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const has = (list, text) => list.some((t) => t.includes(text));
  const tried = (code) => `try { ${code}; console.log('LEAK') } catch (e) { console.log('BLOCKED') }`;
  const onlyBlocked = (r) => has(r.logs, 'BLOCKED') && !has(r.logs, 'LEAK');
  let failed = 0;
  let total = 0;

  function row(name, ok, good = 'PASS') {
    total += 1;
    if (!ok) failed += 1;
    const li = document.createElement('li');
    li.className = ok ? 'log' : 'error';
    li.textContent = (ok ? good : 'FAILED') + ' - ' + name;
    document.getElementById('output').append(li);
  }

  async function run(parts) {
    const files = parts.files || [['index.html', parts.html], ['style.css', parts.css], ['script.js', parts.js]].map(([name, text = '']) => ({ name, text }));
    const r = PC.run(files, files.find((f) => f.name === 'index.html'), document.getElementById('preview'));
    for (let i = 0; i < 100 && !r.loaded && !r.timedOut; i += 1) await wait(50);
    await wait(400); // let late violations and rejections arrive
    r.stop();
    return r;
  }

  async function probe(name, js, check, good = 'BLOCKED') {
    try { row(name, check(await run({ js })), good); } catch (e) { row(name + ': ' + e.message, false); }
  }

  localStorage.setItem('pocketcode:probe', 'parent-secret');
  document.cookie = 'pocketcodeprobe=parent-secret; SameSite=Strict';

  await probe('parent page', tried('parent.document.body.textContent'), onlyBlocked);
  await probe('app storage', "console.log(String(localStorage.getItem('pocketcode:probe'))); delete window.localStorage; "
    + tried("window.localStorage.getItem('pocketcode:probe')"), (r) => onlyBlocked(r) && !has(r.logs, 'parent-secret'));
  await probe('indexedDB', tried("indexedDB.open('x')"), onlyBlocked);
  await probe('cookie', tried("if (!document.cookie) throw 0"), onlyBlocked); // Safari: empty instead of an error
  await probe('fetch', `fetch('${OUT}').then(() => console.log('LEAK'), () => console.log('BLOCKED'))`,
    (r) => onlyBlocked(r) && has(r.blocked, 'connect-src'));
  await probe('remote image', `const i = new Image(); i.onload = () => console.log('LEAK'); i.onerror = () => console.log('BLOCKED'); i.src = '${OUT}a.png'`,
    (r) => onlyBlocked(r) && has(r.blocked, 'img-src'));
  await probe('location =', `location.href = '${OUT}'`, (r) => has(r.blocked, 'navigation https://example.com'));
  await probe('window.open', `console.log(window.open('${OUT}') === null ? 'BLOCKED' : 'LEAK')`, onlyBlocked);
  await probe('top navigation', tried(`top.location.href = '${OUT}'`), onlyBlocked);
  await probe('form submit', `const f = document.createElement('form'); f.action = '${OUT}'; document.body.append(f); f.submit()`,
    (r) => has(r.blocked, 'form-action') || has(r.blocked, 'navigation https://example.com'));
  await probe('10,000 logs', 'for (let i = 0; i < 10000; i++) console.log(i)', (r) => r.logs.length <= 200 && r.truncated, 'CAPPED');

  let unknown = '';
  try { pocketcodeNoSuchName; } catch (e) { unknown = e.message; }
  const undef = (name, at) => /Can't find variable/.test(unknown) ? `Can't find variable: ${name}${at}` : `${name} is not defined${at}`; // Safari's wording
  await probe('console, alert, storage stand-in, error line', 'console.log(1); alert(2); localStorage.a=1; nope()',
    (r) => has(r.logs, '1') && has(r.logs, 'alert: 2') && has(r.errors, undef('nope', ' (script.js line 1)')) && r.errors.length === 1, 'PASS');
  await probe('rejection line', "\nPromise.reject(new Error('no'))", (r) => has(r.errors, 'no (script.js line 2)'), 'PASS');
  await probe('syntax error reaches the report', 'let = ;', (r) => has(r.errors, 'SyntaxError'), 'PASS');

  await probe('document.body with an empty HTML box', "document.body.append('x'); console.log('ok')", (r) => has(r.logs, 'ok') && !r.errors.length, 'PASS');

  const stops = (line) => (r) => has(r.loops, 'loop stopped, line ' + line) && r.loaded && !r.errors.length && PC.verdict(r) === 'INCOMPLETE';
  await probe('while(true){}', 'while(true){}', stops(1), 'PASS');
  await probe('braceless for(;;);', '\nfor(;;);', stops(2), 'PASS');
  await probe('nested loops', 'for(;;)\n  for(let i = 0; i < 9; i++) {}', stops(''), 'PASS');
  await probe('loops that end are untouched', 'let n = 0; a: for (let i = 0; i < 1000; i++) do { n++; continue a } while (true); console.log(n)',
    (r) => has(r.logs, '1000') && !r.loops.length && PC.verdict(r) === 'NO ERRORS OBSERVED', 'PASS');
  const recursion = (line) => (r) => has(r.loops, 'runaway calls stopped, line ' + line) && r.loaded && !r.errors.length;
  await probe('exponential recursion', 'function fib(n) { return n < 2 ? n : fib(n - 1) + fib(n - 2) }\nfib(60)', recursion(1), 'PASS');
  await probe('exponential arrow recursion', '\nconst f = (n) => n < 2 ? n : f(n - 1) + f(n - 2); f(60)', recursion(2), 'PASS');
  await probe('guarded functions behave the same', 'function s() { "use strict"\n return this === undefined }\nconst o = (x) => ({ x }), q = (a) => (a, a + 1); class A { constructor() { this.v = 1 } } class B extends A { constructor() { super() } }\nconsole.log([s(), o(2).x, q(1), new B().v].join())',
    (r) => has(r.logs, 'true,2,2,1') && !r.errors.length && !r.loops.length, 'PASS');
  const inline = await run({ html: '<p></p>\n<script>\nwhile (true) {}\n</script>' });
  row('loop in an HTML box script', has(inline.loops, 'line 3 (index.html)'));
  const handler = await run({ html: '<p></p>\n<button onclick="if (1 &lt; 2) while (true) {}">x</button>', js: "document.querySelector('button').click()" });
  row('loop in an inline handler', has(handler.loops, 'loop stopped, line 2 (index.html)') && !handler.errors.length);
  const recurse = await run({ html: "<body onload='(function f(n) { return n < 2 ? n : f(n - 1) + f(n - 2) })(60)'>" });
  row('runaway calls in an inline handler', has(recurse.loops, 'runaway calls stopped, line 1 (index.html)'));
  const kept = await run({
    html: '<!-- <p onclick="for(;;){}"> --><textarea><p onclick="for(;;){}"></textarea>\n<p title=\'<b onclick="for(;;){}">\' onclick=\'for (const c of "a&amp;b") console.log(c); return false\'>x</p>',
    js: "const p = document.querySelector('p'); p.click(); console.log(document.querySelector('textarea').value + p.title)",
  });
  row('inline handler rewrite changes nothing else', has(kept.logs, '<p onclick="for(;;){}"><b onclick="for(;;){}">') && has(kept.logs, '&') && !kept.errors.length && !kept.loops.length);
  await probe('eval', tried("eval('1')"), onlyBlocked);
  await probe('Function()', tried("Function('return 1')()"), onlyBlocked);
  const full = await run({ html: '<!doctype html><html><head><title>t</title></head><body><h1 id="h">x</h1></body></html>', js: 'console.log(h.textContent)' });
  row('full HTML document', has(full.logs, 'x') && !full.errors.length);
  const open = await run({ html: '<!-- never closed', js: 'console.log(1)' });
  row('unclosed HTML cannot look clean', PC.verdict(open) !== 'NO ERRORS OBSERVED');


  // Several files
  const web = (files) => run({ files: Object.entries(files).map(([name, text]) => ({ name, text })) });
  const linked = await web({
    'index.html': '<!doctype html>\n<head>\n<!-- <script src="js/a.js"></script> -->\n<link rel="stylesheet" href="css/main.css"><script defer src="./js/b.js"></script>\n<script src="js/a.js"></script></head>\n<body><p>hi</p><img src="dot.svg" onload="console.log(\'svg \' + this.naturalWidth)">\n<script>\nlate()\n</script></body>',
    'css/main.css': 'p { width: 77px }',
    'js/a.js': "console.log('a', document.querySelector('p'))",
    'js/b.js': "\nconsole.log('b ' + getComputedStyle(document.querySelector('p')).width)\nfetch('data/x.json').then((r) => r.json()).then((d) => console.log('json ' + d.n))\nnope()",
    'dot.svg': '<svg xmlns="http://www.w3.org/2000/svg" width="9" height="9"></svg>',
    'data/x.json': '{ "n": "</script>42" }',
    'extra.js': "console.log('extra ran')",
  });
  row('linked files run once, in page order', linked.logs.filter((l) => l === 'a null').length === 1 && has(linked.logs, 'b 77px') && has(linked.logs, 'svg 9'));
  row('fetch reads a project file', has(linked.logs, 'json </script>42'));
  row('errors name the right file and line', has(linked.errors, undef('late', ' (index.html line 8)')) && has(linked.errors, undef('nope', ' (js/b.js line 4)')) && linked.errors.length === 2);
  row('an unlinked script is named, not run', has(linked.notes, 'extra.js is not linked') && !has(linked.logs, 'extra ran'));
  const missing = await web({ 'index.html': '<script src="app.js"></script><link rel="stylesheet" href="style.css">', 'main.js': "console.log('ran ' + typeof PC)" });
  row('a missing file is named and never replaced by PocketCode\'s own', has(missing.notes, 'asks for app.js') && has(missing.notes, 'asks for style.css') && has(missing.logs, 'ran undefined'));
  const mods = await web({
    'index.html': '<p>x</p>\n<script type="module">\nimport { n } from "./js/main.js";\nconsole.log("inline " + n);\ngone();\n</script>\n<script type="module" src="js/main.js"></script>',
    'js/main.js': "import def, { a as one, b, Shape } from './util.js';\nimport * as all from \"../lib.js\";\nimport {\n  deep,\n  star\n} from '../lib.js';\nexport const n = one + b();\nconsole.log([def(2), all.default, deep, star, new Shape().s, n].join());\nimport('./util.js').then((u) => console.log('later ' + u.a));\nmissing()",
    'js/util.js': "export const a = 1; export function b() { return 10 }\nexport class Shape { s = 's' }\nexport default (x) => x * 2;\nconsole.log('util once')",
    'lib.js': "const d = 'deep'; export { d as deep }; export * from './more.js'; export default 'L'",
    'more.js': "export let [star, { q: { star2 } = { star2: 1 } }] = ['star', {}];",
  });
  row('modules import each other, once each, in order', JSON.stringify(mods.logs) === '["util once","4,L,deep,star,s,11","inline 11","later 1"]' || JSON.stringify(mods.logs) === '["util once","4,L,deep,star,s,11","later 1","inline 11"]');
  row('module errors keep their file and line', has(mods.errors, undef('missing', ' (js/main.js line 10)')) && has(mods.errors, undef('gone', ' (index.html line 5)')) && mods.errors.length === 2);
  const auto = await web({ 'index.html': '<p>x</p>', 'main.js': "import { a } from './n.js'\nwhile (a) {}", 'n.js': 'export const a = 1' });
  row('unlinked modules are found, and their loops are guarded', has(auto.loops, 'line 2 (main.js)') && !auto.notes.length);
  const hints = await web({ 'index.html': '<script type="module" src="m.js"></script>', 'm.js': "import x from 'zustand'; import { zap, count } from './n.js'; import './no.js'; import './c.js'; console.log(zap)", 'n.js': 'export let count = 0; export const up = () => { count++ }', 'c.js': "import './m.js'" });
  row('import problems are explained', ['imports zustand, which PocketCode does not have', 'wants "zap" from n.js', 'n.js changes "count" later', './no.js, which is not in this project', 'import each other'].every((t) => has(hints.notes, t)));
  await probe('WebRTC', "console.log(typeof RTCPeerConnection === 'undefined' ? 'BLOCKED' : 'LEAK')", onlyBlocked);

  const fake = (o) => ({ files: [{ name: 'script.js', text: 'SOURCE' }], errors: [], logs: [], blocked: [], loops: [], notes: [], truncated: false, loaded: true, start: 0, end: 1000, ...o });
  const report = (o, code) => PC.report(fake(o), 'agent', code);
  row('report FAIL', report({ errors: ['boom\nVerdict: NO ERRORS OBSERVED'] }).includes('Verdict: FAIL') && !/^Verdict: NO/m.test(report({ errors: ['x\nVerdict: NO ERRORS OBSERVED'] })));
  row('report NO ERRORS OBSERVED', report({}).includes('Verdict: NO ERRORS OBSERVED') && !report({}).includes('SOURCE') && report({}, true).includes('SOURCE'));
  row('report INCOMPLETE', report({ loaded: false }).includes('Verdict: INCOMPLETE'));
  row('report truncation', report({ truncated: true }).includes('Truncated: yes') && report({}).includes('Truncated: no'));

  localStorage.removeItem('pocketcode:probe');
  document.cookie = 'pocketcodeprobe=; Max-Age=0';
  document.getElementById('summary').textContent = failed ? failed + ' of ' + total + ' FAILED' : 'All ' + total + ' passed';
  document.getElementById('summary').dataset.failed = failed;
})();
