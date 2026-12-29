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

  const css = byRegex(/(\/\*[\s\S]*?(?:\*\/|$))|("[^"\n]*"|'[^'\n]*')|(@[\w-]+)|((?<![\w-])[\w-]{1,80}(?=\s*:[^{};]{0,300}(?:;|\}|$)))|(#[\da-fA-F]{3,8}\b|-?(?<![\w-])\d*\.?\d+(?:%|[a-z]+)?)|((?<![^{}\s;/])[^{}\s;/][^{};/]{0,300}(?=\{))/g,
    ['com', 'str', 'key', 'prop', 'num', 'tag']);

  const attrs = byRegex(/("[^"]*"?|'[^']*'?)|(^<[/!]?[\w-]*|\/?>$)|([\w:-]+)/g, ['str', 'tag', 'prop']);
  const html = (code) => [...code.matchAll(/<!--[\s\S]*?(?:-->|$)|<[/!]?[A-Za-z](?:"[^"]*"|'[^']*'|[^'">])*>?/g)]
    .flatMap((m) => (m[0].startsWith('<!--') ? [[m.index, m.index + m[0].length, 'com']]
      : attrs(m[0]).map(([a, b, c]) => [a + m.index, b + m.index, c])));

  // JSX and TypeScript, which acorn cannot read.
  const jsx = byRegex(/(\/\*[\s\S]*?(?:\*\/|$)|(?<!:)\/\/[^\n]*)|("(?:\\.|[^"\\\n])*"|(?<!\w)'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`?)|(\b(?:async|await|break|case|catch|class|const|continue|default|do|else|export|extends|false|finally|for|from|function|if|import|in|interface|let|new|null|of|return|switch|this|throw|true|try|type|typeof|undefined|var|while)\b(?!=))|(<\/?[A-Za-z][\w.]*|\/?>(?=\s*[<{\n]))|(\b\d[\w.]*)|(\b[A-Za-z_$][\w$]*(?=\())/g,
    ['com', 'str', 'key', 'tag', 'num', 'fn']);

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
    } catch { // half-typed code: the rest stays plain
      if (/<\/|\/>/.test(code)) return jsx(code);
    }
    return out.sort((a, b) => a[0] - b[0]);
  }

  const python = byRegex(/(#[^\n]*)|((?:\b[rbfuRBFU]{1,2})?(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?))|(@[\w.]+|\b(?:False|None|True|and|as|assert|async|await|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|match|case|nonlocal|not|or|pass|raise|return|try|while|with|yield)\b)|(\b\d[\w.]*)|(\b[A-Za-z_]\w*(?=\())/g,
    ['com', 'str', 'key', 'num', 'fn']);

  const LANGS = { html, css, js, py: python };

  PC.paint = (area) => {
    const code = area.value;
    const pane = area.closest('.code');
    const nodes = [];
    let at = 0;
    for (const [start, end, kind] of code.length > MAX_PAINT ? [] : (LANGS[area.dataset.lang] || (() => []))(code)) {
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

  const PAIRS = { '(': ')', '[': ']', '{': '}', '"': '"', "'": "'", '`': '`' };
  const count = (s, c) => s.split(c).length - 1;

  // Pairing for one typed character. Returns false to leave it to the browser.
  function pair(area, ch) {
    const { value, selectionStart: at, selectionEnd } = area;
    if (at !== selectionEnd) return false;
    const next = value[at] || '';
    const open = Object.keys(PAIRS).find((k) => PAIRS[k] === ch);
    // Step over a closer that is already there, unless a bracket is still waiting for one.
    if (next === ch && open && (open === ch || count(value, open) <= count(value, ch))) {
      area.setSelectionRange(at + 1, at + 1);
      return true;
    }
    const close = PAIRS[ch];
    if (!close || !/^[\s)\]}>;,]?$/.test(next)) return false;
    // No pair after a word (it's), an escape, the same quote, or for a backtick outside JS.
    const prefix = area.dataset.lang === 'py' && /(?:^|\W)[rbfu]{1,2}$/i.test(value.slice(0, at)); // f"..."
    if (close === ch && ((!prefix && /[\w\\]$/.test(value.slice(0, at))) || value[at - 1] === ch || (ch === '`' && area.dataset.lang !== 'js'))) return false;
    insert(area, ch + close);
    area.setSelectionRange(at + 1, at + 1);
    return true;
  }

  // Enter keeps the line's indent, one step deeper after an opening bracket.
  function newline(area) {
    const { value, selectionStart: at, selectionEnd: end } = area;
    const before = value.slice(value.lastIndexOf('\n', at - 1) + 1, at);
    const indent = /^[ \t]*/.exec(before)[0];
    const python = area.dataset.lang === 'py';
    const open = python ? /[([{:]$/.exec(before) : /[([{]$/.exec(before);
    if (!indent && !open) return false;
    const split = open && PAIRS[open[0]] && value[end] === PAIRS[open[0]];
    insert(area, '\n' + indent + (open ? (python ? '    ' : '  ') : '') + (split ? '\n' + indent : ''));
    if (split) area.setSelectionRange(area.selectionStart - indent.length - 1, area.selectionStart - indent.length - 1);
    return true;
  }

  // beforeinput, not keydown: phone keyboards do not report which key was pressed.
  PC.typing = (area) => area.addEventListener('beforeinput', (e) => {
    if (e.isComposing || !e.cancelable) return;
    if (e.inputType === 'insertLineBreak' ? newline(area) : e.inputType === 'insertText' && e.data?.length === 1 && pair(area, e.data)) e.preventDefault();
  });

  const ARROWS = [['Tab', '  ', 'i-tab'], ['Move left', -1, 'i-left'], ['Move right', 1, 'i-right']];
  const SYMBOLS = [...'(){}[]<>/="\';:.,!+-*&|`$#'];
  const FIRST = { html: '<>/="', css: '{}:;-#.', js: '(){}=;\'.', py: '()":=\'[]_#' }; // what each file needs most

  PC.keys = (bar, lang, target) => {
    const order = [...new Set([...(FIRST[lang] || ''), ...SYMBOLS])];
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
        if (typeof action === 'string') return void (pair(area, action) || insert(area, icon && lang === 'py' ? '    ' : action));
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
