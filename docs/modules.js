'use strict';
// Lets script files import each other. The sandbox can load no files, so each module becomes an inline
// <script type="module"> in the right order, and its exports go through window.__pcx[name]. Lines stay in place.
globalThis.PC = globalThis.PC || {};
(() => {
  const parse = (code) => acorn.parse(code, { ecmaVersion: 'latest', sourceType: 'module', allowHashBang: true });

  // true for code that only makes sense as a module.
  PC.isModule = (code) => {
    if (!/\b(?:import|export)\b/.test(code)) return false;
    try { return parse(code).body.some((n) => /^(?:Import|Export)/.test(n.type)); } catch { return false; }
  };

  function each(node, visit) {
    if (Array.isArray(node)) return node.forEach((n) => each(n, visit));
    if (!node || typeof node.type !== 'string') return;
    visit(node);
    Object.values(node).forEach((n) => each(n, visit));
  }

  const names = (pattern) => { // the names a declaration makes: let { a, b: [c] } = ... declares a and c
    if (!pattern) return [];
    if (pattern.type === 'Identifier') return [pattern.name];
    return [pattern.left, pattern.argument, pattern.value, ...(pattern.properties || pattern.elements || [])].flatMap(names);
  };
  const text = (n) => (n.type === 'Literal' ? n.value : n.name); // export { a as 'b' }

  // find(ref) returns the project file for a path written in this module, or undefined / null (see link.js).
  // Returns { code, needs: [files], libs, exports: Set or null, changing: [names], notes }, or null if it cannot be read.
  PC.module = (name, code, find) => {
    let tree;
    try { tree = parse(code); } catch { return null; }
    const notes = [];
    const needs = [];
    const edits = [];
    const head = [];
    const getters = []; // [exported name, expression]
    const locals = new Map(); // local name -> exported name
    const wants = []; // [file, imported name]
    const libs = []; // [library, imported name or '']
    let open = false; // has "export *", so its list of names is not complete
    const cut = (from, to, by = '') => edits.push([from, to, by + '\n'.repeat(code.slice(from, to).split('\n').length - 1)]);
    // Build tools let you leave out the ending (or write .js for .ts) and use @/ for src/. So does this.
    const locate = (ref) => {
      if (!/^(?:[./]|@\/)/.test(ref)) return undefined; // a bare 'three' is a library
      const bases = ref.startsWith('@/') ? ['/src/' + ref.slice(2), ref.slice(1)] : [ref];
      const ends = ['.jsx', '.tsx', '.js', '.ts', '/index.jsx', '/index.tsx', '/index.js', '/index.ts'];
      for (const path of [...bases, ...bases.flatMap((b) => [b, b.replace(/\.jsx?$/, '')].flatMap((x) => ends.map((e) => x + e)))]) {
        const hit = find(path);
        if (hit) return hit;
      }
      return null;
    };
    const from = (source) => {
      const file = locate(source.value);
      const library = file === undefined && PC.library(source.value);
      if (library) {
        libs.push([library, '']);
        const one = library === 'lodash' && /^lodash(?:-es)?\/(\w+)/.exec(source.value)?.[1]; // import debounce from 'lodash/debounce'
        if (one) return [null, `{ default: window.__pcx["library lodash"].${one} }`];
        return [null, PC.libraryGlobal(library) ? `window.__pcx[${JSON.stringify('library ' + library)}]` : '{}', library];
      }
      if (file && (PC.isScript(file.name) || /\.css$/i.test(file.name))) {
        if (!needs.includes(file)) needs.push(file);
        return /\.css$/i.test(file.name) ? [null, '{ default: new Proxy({}, { get: (_, k) => k }) }'] : [file, `window.__pcx[${JSON.stringify(file.name)}]`];
      }
      if (file && PC.address(file)) return [null, `{ default: ${JSON.stringify(PC.address(file))} }`];
      if (file && /\.json$/i.test(file.name)) return [null, `{ default: JSON.parse(${JSON.stringify(file.text).replace(/[\u2028\u2029]/g, ' ')}) }`];
      if (library !== '') notes.push(name + ' imports ' + source.value + (file ? ', which is not a script. Read it with fetch() instead.'
        : file === null ? ', which is not in this project.' : find('./' + source.value) ? ', which is not a file path. Write ' + './' + source.value + '.' : ', which PocketCode does not have. Its libraries: ' + PC.LIBRARIES + '.'));
      return [null, '{}'];
    };

    for (const n of tree.body) {
      if (n.type === 'ImportDeclaration') {
        const [file, space, library] = from(n.source);
        for (const s of n.specifiers) {
          if (s.type === 'ImportNamespaceSpecifier') { head.push(`const ${s.local.name} = ${space};`); continue; }
          const wanted = s.type === 'ImportDefaultSpecifier' ? 'default' : text(s.imported);
          head.push(`const { ${JSON.stringify(wanted)}: ${s.local.name} } = ${space};`);
          if (file) wants.push([file, wanted]);
          if (library) libs.push([library, wanted]);
        }
        cut(n.start, n.end);
      } else if (n.type === 'ExportNamedDeclaration') {
        if (n.declaration) {
          const d = n.declaration;
          for (const local of d.declarations ? d.declarations.flatMap((x) => names(x.id)) : [d.id.name]) locals.set(local, local);
          cut(n.start, d.start);
        } else {
          const [file, space] = n.source ? from(n.source) : [null, ''];
          for (const s of n.specifiers) {
            if (n.source) {
              getters.push([text(s.exported), `${space}[${JSON.stringify(text(s.local))}]`]);
              if (file) wants.push([file, text(s.local)]);
            } else {
              locals.set(s.local.name, text(s.exported));
              getters.push([text(s.exported), s.local.name]);
            }
          }
          cut(n.start, n.end, ';');
        }
      } else if (n.type === 'ExportDefaultDeclaration') {
        const d = n.declaration;
        if (d.id) { cut(n.start, d.start); getters.push(['default', d.id.name]); }
        else { cut(n.start, d.start, 'const __pcDefault = '); getters.push(['default', '__pcDefault']); if (/Declaration$/.test(d.type)) edits.push([d.end, d.end, ';']); }
      } else if (n.type === 'ExportAllDeclaration') {
        const [, space] = from(n.source);
        if (n.exported) getters.push([text(n.exported), space]);
        else {
          open = true;
          head.push(`for (const k in ${space}) if (k !== 'default') Object.defineProperty(__pcm, k, { enumerable: true, configurable: true, get: () => ${space}[k] });`);
        }
        cut(n.start, n.end);
      }
    }
    for (const [local, as] of locals) if (!getters.some(([out]) => out === as)) getters.push([as, local]);

    const changing = new Set(); // exported and set again later: importers here keep the first value
    const made = new Set(); // Color || (Color = {}), as an enum of TypeScript is written
    each(tree, (n) => {
      if (n.type === 'LogicalExpression' && n.operator === '||' && n.left.type === 'Identifier' && n.right.left?.name === n.left.name) made.add(n.right);
      // Settings that a build tool would fill in.
      if (n.type === 'MemberExpression' && n.property.name === 'env' && (n.object.type === 'MetaProperty' || n.object.name === 'process')) cut(n.start, n.end, '({ NODE_ENV: "development", MODE: "development", DEV: true })');
      if (n.type === 'ImportExpression' && n.source.type === 'Literal' && (locate(n.source.value) || PC.library(n.source.value))) cut(n.start, n.end, `Promise.resolve(${from(n.source)[1]})`);
      const target = made.has(n) ? null : n.type === 'AssignmentExpression' ? n.left : n.type === 'UpdateExpression' ? n.argument : null;
      if (target?.type === 'Identifier' && locals.has(target.name)) changing.add(locals.get(target.name));
    });

    const key = JSON.stringify(name);
    const own = getters.map(([as, value]) => `${JSON.stringify(as)}: { enumerable: true, configurable: true, get: () => ${value} }`).join(', ');
    const start = `const __pcm = ((window.__pcx ||= {})[${key}] ||= {}); ${head.join(' ')} Object.defineProperties(__pcm, { ${own} }); `;
    const body = edits.sort((a, b) => b[0] - a[0] || b[1] - a[1]).reduce((out, [a, b, by]) => out.slice(0, a) + by + out.slice(b), code).replace(/^#!.*/, '');
    return { code: start + body, needs, wants, libs, exports: open ? null : new Set(getters.map(([as]) => as)), changing: [...changing], notes };
  };
})();
