'use strict';
// The scripts and libraries of the document that link.js makes: what each needs, in which order, and as JavaScript.
globalThis.PC = globalThis.PC || {};
(() => {
  const json = (v) => JSON.stringify(v).replace(/</g, '\\u003c'); // safe inside a script tag
  PC.BABEL = /^text\/(?:babel|jsx|tsx|typescript)$/i;

  // emit, put, style and find write into the document of link.js. used, notes, errors and wants are filled here too.
  PC.scripts = ({ files, boot, emit, put, style, find, used, notes, errors, wants }) => {
    const guarded = (code, name, isModule, from = 1) => {
      if (!boot) return code;
      const safe = PC.guard(code, name, from, isModule ? 'module' : 'script');
      if (safe === null) notes.push('Loop guard could not read ' + name + ', so it ran unguarded.');
      return safe ?? code;
    };

    // A library goes in once, after those it needs.
    const there = new Set();
    const library = (key) => {
      if (!key || there.has(key)) return;
      there.add(key);
      PC.libraryFirst(key).forEach(library);
      const text = PC.libraryText(key);
      if (text === undefined) return void wants.add(key);
      if (/\.css$/.test(key)) return emit('<style>\n' + text + '\n</style>');
      if (key === 'tailwind') {
        emit(`<script>(${PC.tailwindFirst})()</script>`);
        const config = files.find((f) => /(?:^|\/)tailwind\.config\.\w+$/i.test(f.name));
        if (config) put(PC.tailwindConfig(js(config)), config.name);
      }
      put(text, 'library ' + key);
      if (key === 'three') {
        const age = Math.min(...files.flatMap((f) => [...f.text.matchAll(/\bthree(?:\.js|js)?(?:@0\.|\/r|\/0\.)(\d+)/g)].map((m) => +m[1])));
        if (age < 155) emit(`<script>(${PC.oldThree})(${age})</script>`);
      }
      if (key === 'd3' && files.some((f) => /\bd3\.event\b/.test(f.text))) notes.push('d3.event is gone since D3 6, and this is D3 7. Use the event that the handler gets: .on("click", (event, d) => ...).');
      const it = PC.libraryGlobal(key);
      emit(`<script>(window.__pcx ||= {})[${json('library ' + key)}] = Object.create(${it}, { default: { value: ${it} }${key === 'chart' ? ', registerables: { value: [] }' : ''} })</script>`); // this Chart.js has everything registered already
    };

    // The JavaScript of a file: JSX and TypeScript are turned into it.
    const ready = new Map();
    const js = (file) => {
      if (!ready.has(file)) ready.set(file, toJs(file.text, file.name));
      return ready.get(file);
    };
    const toJs = (text, name, sure = /\.(?:[jt]sx|ts)$/i.test(name), from = 1, kind = name) => {
      if (!sure && !(/<\/|\/>/.test(text) && PC.guard(text, name) === null && PC.guard(text, name, 1, 'module') === null)) return text;
      const made = PC.toJs(text, kind);
      if (!made) wants.add('jsx');
      else if (made.error && !sure) return text; // the browser says what is wrong
      else if (made.error) errors.push('SyntaxError: ' + made.error + ` (${name} line ${made.line + from - 1})`);
      else ['React', 'ReactDOM'].forEach((name) => new RegExp(`\\b${name}\\b`).test(made.code) && library(name === 'React' ? 'react' : 'react-dom'));
      return made?.code || '';
    };

    // A module runs once, after the files it needs.
    const modules = new Map(); // file name -> what PC.module found
    const loadModule = (name, text, inline) => { // inline: { name, line } of a script inside the page
      name ||= inline.name + ' script ' + (modules.size + 1);
      if (modules.has(name)) return;
      // An App without an export is still meant to be shown.
      if (/\.[jt]sx?$/i.test(name) && /^(?:export\s+)?(?:async\s+)?(?:function|const|let|var|class)\s+App\b/m.test(text) && !/\bexport\s+default\b|\bas\s+default\b/.test(text)) text += '\nexport { App as default };';
      const m = PC.module(name, text, (ref) => find(ref, name));
      modules.set(name, m);
      if (m) {
        for (const f of m.needs) {
          if (/\.css$/i.test(f.name)) { if (!used.has(f)) style(f); used.add(f); continue; }
          used.add(f);
          if (modules.has(f.name) && !done.has(f.name)) notes.push(name + ' and ' + f.name + ' import each other. That does not work here: move the shared part to a third file.');
          loadModule(f.name, js(f));
        }
        notes.push(...m.notes);
        m.libs.forEach(([key]) => library(key));
        const asked = m.libs.filter(([key, wanted]) => wanted && PC.libraryGlobal(key));
        if (asked.length) emit(`<script>for (const [l, n] of ${json(asked)}) if (window.__pcx['library ' + l] && !(n in window.__pcx['library ' + l])) console.error(${json(name + ' wants')}, n, 'from', l + ', which does not have it.')</script>`);
        for (const [f, wanted] of m.wants) {
          const other = modules.get(f.name);
          if (other?.exports && !other.exports.has(wanted)) notes.push(name + ' wants "' + wanted + '" from ' + f.name + ', which does not export it.');
          if (other?.changing.includes(wanted)) notes.push(f.name + ' changes "' + wanted + '" later, but ' + name + ' only sees its first value here. Export a function that returns it.');
        }
      }
      done.add(name);
      const code = m ? m.code : text;
      if (inline) put(code, inline.name, 'module', inline.line); // guardHtml has been over it
      else put(guarded(code, name, true), name, 'module');
    };
    const done = new Set();
    const script = (file, type) => {
      const text = js(file);
      if (PC.BABEL.test(type || '')) babel(text, file.name);
      else if (/^module$/i.test(type || '') || (text !== file.text && PC.isModule(text))) loadModule(file.name, text);
      else put(!type || /javascript/i.test(type) ? guarded(text, file.name) : text, file.name, type);
    };
    // As Babel in a page does it: after the page, and with var, because several files may say const { useState } = React.
    const babel = (text, name, from = 1) => {
      if (PC.isModule(text)) loadModule(from > 1 ? '' : name, guarded(text, name, true, from), { name, line: from });
      else put(guarded(PC.withVar(text), name, false, from), name, '', from);
    };

    // Shows a component that no code shows.
    const mount = (react) => {
      if (!react.length || PC.shows(files)) return;
      const app = PC.lonely(react, modules);
      if (!app) return void notes.push('Nothing puts a component on the page. Give the main one an "export default".');
      if (PC.looksTailwind(files)) library('tailwind');
      library('react-dom');
      put(`let App; try { App = window.__pcx[${JSON.stringify(app)}].default; } catch { /* it stopped before that, and said why */ }
if (App) ReactDOM.createRoot(document.getElementById('root') || document.body.appendChild(document.createElement('div'))).render(React.createElement(App));`, app, 'module');
    };

    return { library, js, toJs, babel, script, loadModule, mount };
  };
})();
