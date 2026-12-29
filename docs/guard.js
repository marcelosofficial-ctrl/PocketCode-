'use strict';
// Adds a time check at the top of every loop and function body without adding lines, so error line
// numbers stay right. The check itself (__pcg) is defined in runner.js.
// Idea from jsbin/loop-protect (MIT); parser is vendor/acorn.js (MIT).
globalThis.PC = globalThis.PC || {};
(() => {
  const LOOPS = new Set(['ForStatement', 'ForInStatement', 'ForOfStatement', 'WhileStatement', 'DoWhileStatement']);
  const FUNCTIONS = new Set(['FunctionDeclaration', 'FunctionExpression', 'ArrowFunctionExpression']);

  // box: the file name to report. Returns the guarded code, or null if it cannot be parsed.
  function guard(code, box, firstLine = 1, sourceType = 'script', handler = false) {
    const inserts = [];
    const walk = (node) => {
      if (Array.isArray(node)) return node.forEach(walk);
      if (!node || typeof node.type !== 'string') return;
      if (LOOPS.has(node.type)) {
        const { start, end, type } = node.body;
        const check = `__pcg(${firstLine + node.loc.start.line - 1},${JSON.stringify(box)});`;
        if (type === 'BlockStatement') inserts.push([start + 1, check]);
        else inserts.push([start, '{' + check], [end, '}']);
      }
      if (FUNCTIONS.has(node.type)) { // recursion has no loop, so check on every call too
        const { start, end, type, body } = node.body;
        const check = `__pcg(${firstLine + node.loc.start.line - 1},${JSON.stringify(box)},1)`;
        if (type !== 'BlockStatement') inserts.push([start, `(${check},`], [end, ')']);
        else { // stay behind "use strict"; the leading ; covers a directive without one
          const directive = body.filter((s) => s.directive).pop();
          inserts.push([directive ? directive.end : start + 1, `;${check};`]);
        }
      }
      Object.values(node).forEach(walk);
    };
    try { walk(acorn.parse(code, { ecmaVersion: 'latest', sourceType, locations: true, allowReturnOutsideFunction: handler })); } catch { return null; }
    return inserts.sort((a, b) => b[0] - a[0]).reduce((out, [at, text]) => out.slice(0, at) + text + out.slice(at), code);
  }

  const lines = (s) => s.split('\n').length;

  // on*="..." attributes written in an HTML file. A scanner, not one regex, so that text in
  // comments, raw-text elements and other attribute values is never rewritten.
  function guardHandlers(html, page) {
    const skip = /<!--[\s\S]*?(?:-->|$)|<([a-z][^\s/>]*)/gi;
    const attr = /([\s/]*)(?:([^\s/>][^\s/>=]*)(\s*=\s*)?("[^"]*"|'[^']*'|(?!["'])[^\s>]*)?)?/y;
    const edits = [];
    for (let tag; (tag = skip.exec(html));) {
      if (!tag[1]) continue; // comment
      let at = skip.lastIndex;
      for (let m; (attr.lastIndex = at, m = attr.exec(html))[0]; at = attr.lastIndex) {
        const [all, , name, equals, raw] = m;
        if (!equals || !raw || !/^on[a-z]+$/i.test(name)) continue;
        const value = /^["']/.test(raw) ? raw.slice(1, -1) : raw;
        // The browser's own entity decoding, in an inert document.
        const code = new DOMParser().parseFromString(`<p title="${value.replace(/"/g, '&quot;')}">`, 'text/html').querySelector('p').title;
        const start = at + all.length - raw.length;
        const line = lines(html.slice(0, start));
        const safe = guard(code, page, line, 'script', true);
        if (safe !== null) edits.push([start, raw.length, `"${`try{${safe}\n}catch(e){__pce(e,${JSON.stringify(` (${page} line ${line})`)})}`.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/\n}catch/, '&#10;}catch')}"`]); // no new line: the lines after it keep their numbers
      }
      skip.lastIndex = at;
      if (/^(script|style|textarea|title|xmp|iframe|noembed|noframes|noscript)$/i.test(tag[1])) {
        const end = new RegExp(`</${tag[1]}[\\s/>]`, 'gi');
        end.lastIndex = at;
        skip.lastIndex = end.exec(html) ? end.lastIndex : html.length;
      }
    }
    return edits.reverse().reduce((out, [at, size, text]) => out.slice(0, at) + text + out.slice(at + size), html);
  }

  // Inline <script> blocks and handlers in an HTML file. Unparseable ones are left for the browser to report.
  PC.guardHtml = (html, page) => guardHandlers(html.replace(/(<script\b[^>]*>)([\s\S]*?)(<\/script\s*>)/gi, (all, open, code, close, offset) => {
    if (/\ssrc\s*=/i.test(open)) return all;
    const type = (/\stype\s*=\s*["']?([^"'\s>]+)/i.exec(open) || [])[1] || '';
    const isModule = type.toLowerCase() === 'module';
    if (type && !isModule && !/javascript/i.test(type)) return all;
    const line = lines(html.slice(0, offset + open.length));
    const safe = guard(code, page, line, isModule ? 'module' : 'script');
    return safe === null ? all : open + safe + close;
  }), page);
  PC.guard = guard;
})();
