'use strict';
// Finds the files in an AI's reply and compares them with the project. Decides nothing: the user picks what goes in.
globalThis.PC = globalThis.PC || {};
(() => {
  const PATH = /[\p{L}\p{N}_@+./-]+\.(?:html?|css|m?js|[jt]sx|ts|py|json|svg|txt|md|csv)(?![\p{L}\p{N}_-]|\.\w)/giu;
  const KIND = { html: 'html', htm: 'html', xhtml: 'html', css: 'css', js: 'js', javascript: 'js', mjs: 'js', jsx: 'jsx', javascriptreact: 'jsx', tsx: 'tsx', typescriptreact: 'tsx', ts: 'ts', typescript: 'ts', py: 'py', python: 'py', python3: 'py', json: '', svg: '', xml: '', txt: '', text: '', plaintext: '', md: '', markdown: '', csv: '', '': '' };
  // "// ... rest of the code": the AI left something out.
  const GAP = /(?:(?<!:)\/\/|\/\*|<!--|#(?=\s))\s*(?:\.\.\.|…|[^\n]{0,30}(?:rest of (?:the|your)|(?:existing|previous|other) (?:code|styles?|functions?|content|imports?|html|css|logic)\b[^\n]{0,12}(?:here|\.\.\.|…|stays?|remains?)|unchanged|same as before|remains? the same))/i;

  // The one file name in a line, or ''. Two names say nothing about which is meant.
  const nameIn = (line) => {
    if (line.length > 300) return ''; // not a caption, and slow to search
    const names = [...new Set((line.match(PATH) || []).map((n) => n.replace(/^[./]+/, '')))].filter((n) => !PC.badName(n));
    return names.length === 1 ? names[0] : '';
  };

  // Code blocks as { info, above, text, open }. A block that never closes was probably cut off.
  function blocks(reply) {
    const out = [];
    let block = null;
    let above = '';
    for (const line of PC.clean(reply).split('\n')) {
      if (block) {
        const end = /^\s*(`{3,}|~{3,})\s*$/.exec(line);
        if (end && end[1][0] === block.fence[0] && end[1].length >= block.fence.length) {
          block.open = false;
          block = null;
          above = '';
        } else block.lines.push(line.startsWith(block.indent) ? line.slice(block.indent.length) : line);
        continue;
      }
      const start = /^(\s*)(`{3,}|~{3,})\s*([^`]*)$/.exec(line);
      if (start) out.push(block = { indent: start[1], fence: start[2], info: start[3].trim(), above, lines: [], open: true });
      else if (line.trim()) above = line;
    }
    return out.map((b) => ({ info: b.info, above: b.above, open: b.open, text: b.lines.join('\n') }));
  }

  // An AI may write main.css for css/main.css: use the file that is there when only one can be meant.
  function known(name, files) {
    const low = name.toLowerCase();
    const same = files.find((f) => f.name.toLowerCase() === low);
    if (same) return same.name;
    const near = files.filter((f) => ('/' + f.name.toLowerCase()).endsWith('/' + low));
    return near.length === 1 ? near[0].name : name;
  }

  function guess(kind, files, open) {
    if (!kind) return '';
    const all = files.filter((f) => (/^(?:[jt]sx|ts)$/.test(kind) ? PC.ext(f.name) : PC.lang(f.name)) === kind && !/\.(json|svg)$/i.test(f.name));
    const usual = { html: 'index.html', css: 'style.css', js: 'script.js', jsx: 'App.jsx', tsx: 'App.tsx', ts: 'script.ts', py: 'main.py' }[kind];
    return (all.length === 1 ? all[0] : all.find((f) => f.name === open) || all.find((f) => f.name === usual))?.name || usual || '';
  }

  const CUT = 'The reply ends in the middle of this file.';
  const LEFT = 'The AI left parts out here. Ask it for the complete file.';
  const PART = 'This looks like only a part of your file. Ask the AI for the complete file, or it replaces everything.';
  // Why the text should not simply replace the file, or ''.
  PC.doubt = (name, text, files, open) => {
    if (open === 'words') return 'Some words of the AI may be in here. Look before you use it.';
    if (open) return CUT;
    if (GAP.test(text)) return LEFT;
    if (/\.m?js$/i.test(name) && PC.guard(text, name) === null && PC.guard(text, name, 1, 'module') === null && !(/<\/|\/>/.test(text) && !PC.toJs(text, name)?.error)) return 'This does not read as JavaScript. It may be cut off.';
    if (/\.(?:[jt]sx|ts)$/i.test(name) && PC.toJs(text, name)?.error) return 'This does not read as ' + PC.ext(name).toUpperCase() + '. It may be cut off.';
    const now = files.find((f) => f.name === name)?.text || '';
    if (PC.isPage(name) && /<(?:html|body)\b/i.test(now) && !/<(?:html|body|!doctype)\b/i.test(text)) return PART;
    const old = now.trim().split('\n').length;
    return old > 3 && text.trim().split('\n').length < old / 2 ? PART : '';
  };

  // Only a part: the whole file would help, unlike with words in it or code that does not read.
  PC.isPart = (name, text, files, open) => open !== 'words' && [PART, LEFT, CUT].includes(PC.doubt(name, text, files, open));

  // "Just add this CSS": the text to use instead, with the old rules still there, or ''. Later rules win, so adding is safe.
  PC.addCss = (name, text, files, open) => {
    const now = files.find((f) => f.name === name)?.text.trimEnd();
    if (!now || open || PC.lang(name) !== 'css' || GAP.test(text) || now.includes(text.trim())) return '';
    const rules = (css) => new Set((css.replace(/\/\*[^]*?\*\//g, '').match(/[^{};]+(?=\{)/g) || []).map((r) => r.trim()));
    const [had, has] = [rules(now), rules(text)];
    return has.size && [...had].filter((r) => has.has(r)).length < had.size / 2 ? now + '\n\n' + text.trim() + '\n' : '';
  };

  const firstName = (text) => {
    const first = /^\s*(?:\/\/|\/\*|<!--|#)\s*(?:file(?:name)?\s*:\s*)?(\S+)\s*(?:\*\/|-->)?\s*$/i.exec(text.split('\n', 1)[0]);
    return first ? nameIn(first[1]) : '';
  };

  // Returns { items: [{ name, text, open }], other }: other counts blocks that are not files (commands, Python).
  PC.readReply = (reply, files, open) => {
    const found = blocks(reply);
    if (!found.length) return { items: reply.trim() ? PC.bare(PC.clean(reply), files, open, { nameIn, firstName, known, guess }) : [], other: 0 };
    const items = [];
    for (const b of found) {
      if (!b.text.trim()) continue;
      const lang = /^[\w+#-]*/.exec(b.info)[0].toLowerCase();
      const named = nameIn(b.info.replace(/[:="'{}]/g, ' ')) || firstName(b.text) || (Object.hasOwn(KIND, lang) ? nameIn(b.above) : '');
      const kind = Object.hasOwn(KIND, lang) ? KIND[lang] || (/^\s*<(?:!doctype|html)\b/i.test(b.text) ? 'html' : '') : null;
      if (!named && (kind === null || (kind === 'py' && !files.some((f) => PC.isPython(f.name)) && files.some((f) => f.text)))) continue; // Python for a web page is no file
      items.push({ name: named ? known(named, files) : guess(kind, files, open), text: b.text, open: b.open });
    }
    if (!items.some((i) => i.name) && found.at(-1).open) { // the closing ``` came along without the opening one
      const loose = PC.bare(PC.clean(reply).replace(/^\s*(?:```|~~~).*$/gm, ''), files, open, { nameIn, firstName, known, guess });
      if (loose.length) return { items: loose, other: 0 };
    }
    if (!items.length) { // rather ask than leave the user with nothing
      const b = found.filter((x) => x.text.trim() && !/^(?:bash|sh|shell|zsh|console|terminal|powershell|cmd|bat|diff)\b/i.test(x.info)).sort((x, y) => y.text.length - x.text.length)[0];
      if (b) items.push({ name: '', text: b.text, open: b.open });
    }
    return { items, other: found.length - items.length };
  };

  // Line diff as [op, line] with op ' ', '-' or '+'.
  PC.diff = (before, after) => {
    const a = before ? before.split('\n') : [];
    const b = after ? after.split('\n') : [];
    let top = 0;
    while (top < a.length && top < b.length && a[top] === b[top]) top += 1;
    let end = 0;
    while (end < a.length - top && end < b.length - top && a[a.length - 1 - end] === b[b.length - 1 - end]) end += 1;
    const x = a.slice(top, a.length - end);
    const y = b.slice(top, b.length - end);
    const out = a.slice(0, top).map((l) => [' ', l]);
    if (x.length * y.length > 4e6) out.push(...x.map((l) => ['-', l]), ...y.map((l) => ['+', l])); // shortcut: too big to line up on a phone
    else {
      const w = y.length + 1;
      const len = new Uint32Array((x.length + 1) * w); // longest common run of lines from i, j on
      for (let i = x.length - 1; i >= 0; i -= 1) {
        for (let j = y.length - 1; j >= 0; j -= 1) len[i * w + j] = x[i] === y[j] ? len[(i + 1) * w + j + 1] + 1 : Math.max(len[(i + 1) * w + j], len[i * w + j + 1]);
      }
      let i = 0;
      let j = 0;
      while (i < x.length || j < y.length) {
        if (i < x.length && j < y.length && x[i] === y[j]) { out.push([' ', x[i]]); i += 1; j += 1; }
        else if (i < x.length && (j === y.length || len[(i + 1) * w + j] >= len[i * w + j + 1])) out.push(['-', x[i++]]);
        else out.push(['+', y[j++]]);
      }
    }
    return out.concat(a.slice(a.length - end).map((l) => [' ', l]));
  };
})();
