'use strict';
// Adds a time check at the top of every loop and function body without adding lines, so error line
// numbers stay right. The check itself (__pcg) is defined in runner.js.
// Idea from jsbin/loop-protect (MIT); parser is vendor/acorn.js (MIT).
globalThis.PC = globalThis.PC || {};
(() => {
  const LOOPS = new Set(['ForStatement', 'ForInStatement', 'ForOfStatement', 'WhileStatement', 'DoWhileStatement']);
  const FUNCTIONS = new Set(['FunctionDeclaration', 'FunctionExpression', 'ArrowFunctionExpression']);

  // Returns the guarded code, or null if it cannot be parsed.
  function guard(code, box, firstLine = 1, sourceType = 'script') {
    const inserts = [];
    const walk = (node) => {
      if (Array.isArray(node)) return node.forEach(walk);
      if (!node || typeof node.type !== 'string') return;
      if (LOOPS.has(node.type)) {
        const { start, end, type } = node.body;
        const check = `__pcg(${firstLine + node.loc.start.line - 1},'${box}');`;
        if (type === 'BlockStatement') inserts.push([start + 1, check]);
        else inserts.push([start, '{' + check], [end, '}']);
      }
      if (FUNCTIONS.has(node.type)) { // recursion has no loop, so check on every call too
        const { start, end, type, body } = node.body;
        const check = `__pcg(${firstLine + node.loc.start.line - 1},'${box}',1)`;
        if (type !== 'BlockStatement') inserts.push([start, `(${check},`], [end, ')']);
        else { // stay behind "use strict"; the leading ; covers a directive without one
          const directive = body.filter((s) => s.directive).pop();
          inserts.push([directive ? directive.end : start + 1, `;${check};`]);
        }
      }
      Object.values(node).forEach(walk);
    };
    try { walk(acorn.parse(code, { ecmaVersion: 'latest', sourceType, locations: true })); } catch { return null; }
    return inserts.sort((a, b) => b[0] - a[0]).reduce((out, [at, text]) => out.slice(0, at) + text + out.slice(at), code);
  }

  // Inline <script> blocks in the HTML box. Unparseable ones are left for the browser to report.
  PC.guardHtml = (html) => html.replace(/(<script\b[^>]*>)([\s\S]*?)(<\/script\s*>)/gi, (all, open, code, close, offset) => {
    if (/\ssrc\s*=/i.test(open)) return all;
    const type = (/\stype\s*=\s*["']?([^"'\s>]+)/i.exec(open) || [])[1] || '';
    const isModule = type.toLowerCase() === 'module';
    if (type && !isModule && !/javascript/i.test(type)) return all;
    const line = html.slice(0, offset + open.length).split('\n').length;
    const safe = guard(code, 'HTML', line, isModule ? 'module' : 'script');
    return safe === null ? all : open + safe + close;
  });
  PC.guard = guard;
})();
