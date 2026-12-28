'use strict';
// Code view: highlighting and line numbers behind a transparent textarea, plus the symbol keys
// and keyboard-aware height. Text only ever goes in through textContent.
globalThis.PC = globalThis.PC || {};
(() => {
  // shortcut: whole file is re-coloured on each keystroke; past this size show it plain.
  const MAX_PAINT = 30000;

  // Each language returns [start, end, class] ranges in order.
  const byRegex = (re, names) => (code) => [...code.matchAll(re)]
    .map((m) => [m.index, m.index + m[0].length, names[m.slice(1).findIndex((g) => g !== undefined)]]);

  const css = byRegex(/(\/\*[\s\S]*?(?:\*\/|$))|("[^"\n]*"|'[^'\n]*')|(@[\w-]+)|([\w-]+(?=\s*:[^{};]*(?:;|\}|$)))|(#[\da-fA-F]{3,8}\b|-?(?<![\w-])\d*\.?\d+(?:%|[a-z]+)?)|([^{}\s;/][^{};/]*(?=\{))/g,
    ['com', 'str', 'key', 'prop', 'num', 'tag']);

  const attrs = byRegex(/("[^"]*"?|'[^']*'?)|(^<[/!]?[\w-]*|\/?>$)|([\w:-]+)/g, ['str', 'tag', 'prop']);
  const html = (code) => [...code.matchAll(/<!--[\s\S]*?(?:-->|$)|<[/!]?[A-Za-z](?:"[^"]*"|'[^']*'|[^'">])*>?/g)]
    .flatMap((m) => (m[0].startsWith('<!--') ? [[m.index, m.index + m[0].length, 'com']]
      : attrs(m[0]).map(([a, b, c]) => [a + m.index, b + m.index, c])));

  const WORDS = new Set(['let', 'async', 'await', 'of', 'static', 'yield', 'get', 'set']);
  function js(code) {
    const out = [];
    const onComment = (block, text, start, end) => out.push([start, end, 'com']);
    try {
      const tokens = acorn.tokenizer(code, { ecmaVersion: 'latest', allowHashBang: true, onComment });
      for (const t of tokens) {
        const label = t.type.label;
        let kind = '';
        if (t.type.keyword || (label === 'name' && WORDS.has(t.value))) kind = 'key';
        else if (label === 'string' || label === 'template' || label === '`' || label === 'regexp') kind = 'str';
        else if (label === 'num') kind = 'num';
        else if (label === 'name' && /^\s*\(/.test(code.slice(t.end, t.end + 8))) kind = 'fn';
        if (kind) out.push([t.start, t.end, kind]);
      }
    } catch { /* half-typed code: the rest stays plain */ }
    return out.sort((a, b) => a[0] - b[0]);
  }

  const LANGS = { html, css, js };

  PC.paint = (area) => {
    const code = area.value;
    const pane = area.closest('.code');
    const nodes = [];
    let at = 0;
    for (const [start, end, kind] of code.length > MAX_PAINT ? [] : LANGS[area.id](code)) {
      if (start < at) continue;
      const span = document.createElement('span');
      span.className = kind;
      span.textContent = code.slice(start, end);
      nodes.push(code.slice(at, start), span);
      at = end;
    }
    nodes.push(code.slice(at) + '\n ');
    pane.querySelector('.hl').replaceChildren(...nodes);
    pane.querySelector('.gutter').textContent = Array.from({ length: code.split('\n').length }, (_, i) => i + 1).join('\n');
  };

  // insertText keeps the browser's undo history.
  function insert(area, text) {
    area.focus();
    if (!document.execCommand('insertText', false, text)) {
      area.setRangeText(text, area.selectionStart, area.selectionEnd, 'end');
      area.dispatchEvent(new Event('input'));
    }
  }

  const ARROWS = [['Tab', '  ', 'i-tab'], ['Move left', -1, 'i-left'], ['Move right', 1, 'i-right']];
  const SYMBOLS = [...'(){}[]<>/="\';:.,!+-*&|`$#'];
  const FIRST = { html: '<>/="', css: '{}:;-#.', js: '(){}=;\'.' }; // what each file needs most

  PC.keys = (bar, box, target) => {
    const order = [...new Set([...FIRST[box], ...SYMBOLS])];
    bar.scrollLeft = 0;
    bar.replaceChildren(...[...ARROWS, ...order.map((c) => [c, c])].map(([name, action, icon]) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', name);
      if (icon) {
        const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
        const use = document.createElementNS('http://www.w3.org/2000/svg', 'use');
        use.setAttribute('href', '#' + icon);
        svg.append(use);
        b.append(svg);
      } else b.textContent = name;
      b.addEventListener('pointerdown', (e) => e.preventDefault()); // keep the phone keyboard open
      b.addEventListener('mousedown', (e) => e.preventDefault());
      b.addEventListener('click', () => {
        const area = target();
        if (typeof action === 'string') return insert(area, action);
        area.focus();
        const at = Math.max(0, (action < 0 ? area.selectionStart : area.selectionEnd) + action);
        area.setSelectionRange(at, at);
      });
      return b;
    }));
  };

  // Keep the app exactly as tall as the area above the phone keyboard.
  const view = window.visualViewport;
  if (view) {
    const fit = () => {
      if (view.scale > 1.01) return; // pinch zoom: leave the layout alone
      const root = document.documentElement;
      root.style.setProperty('--height', view.height + 'px');
      root.style.setProperty('--top', view.offsetTop + 'px');
      root.classList.toggle('keyboard', window.innerHeight - view.height > 150);
    };
    view.addEventListener('resize', fit);
    view.addEventListener('scroll', fit);
    fit();
  }
})();
