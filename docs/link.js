'use strict';
// Makes one document out of a project's files, and knows which file each of its lines came from.
globalThis.PC = globalThis.PC || {};
(() => {
  const lineCount = (s) => s.split('\n').length;
  const json = (v) => JSON.stringify(v).replace(/</g, '\\u003c'); // safe inside a script tag

  const attr = (attrs, name) => {
    const m = new RegExp(`(?:^|\\s)${name}(?:\\s*=\\s*(?:"([^"]*)"|'([^']*)'|([^\\s"'>]+))|(?=[\\s/]|$))`, 'i').exec(attrs);
    return m && (m[1] ?? m[2] ?? m[3] ?? '');
  };
  const ATTRS = `((?:"[^"]*"|'[^']*'|[^'">])*)`;
  const TAGS = new RegExp(`<!--[\\s\\S]*?(?:-->|$)|<textarea\\b[\\s\\S]*?(?:</textarea|$)|<iframe\\b(?:"[^"]*"|'[^']*'|[^'">])*>|<script\\b${ATTRS}>[\\s\\S]*?</script\\s*>|<(link|img)\\b${ATTRS}>`, 'gi');

  // One document out of many files. The page goes in as written; linked styles and scripts are written in place of
  // their tags. If it links none of the project's styles (or scripts), all of them are added at the end instead.
  // boot runs before everything else in the document, as text. Without it the document is for use outside PocketCode,
  // so it gets no loop guard. Returns { doc, where, notes, errors, wants }.
  PC.link = (files, page, boot) => {
    const notes = [];
    const segments = []; // which lines of the document came from which file
    const used = new Set();
    const late = [];
    const wants = new Set(); // libraries that are not here yet: see PC.linkAll
    const errors = [];
    files = PC.oldTailwind(files);
    page = page && files.find((f) => f.name === page.name);
    let doc = '';
    let line = 1;
    const emit = (text, name, from = 1) => {
      const count = lineCount(text) - 1;
      if (name) segments.push([line, line + count, name, from]);
      doc += text;
      line += count;
    };

    // Every file starts on a line of its own, so that a line belongs to one file.
    const style = (file, media) => {
      const tailwind = /@(?:tailwind|apply)\b|@import\s+["']tailwindcss["']/.test(file.text);
      if (tailwind) library('tailwind');
      emit(tailwind ? '<style type="text/tailwindcss">\n' : media ? `<style media="${media.replace(/"/g, '&quot;')}">\n` : '<style>\n');
      emit(urls(tailwind ? file.text.replace(/@(?:tailwind|import)\b(?:"[^"]*"|'[^']*'|\([^)]*\)|[^;\n"'(])*;?/g, '') : file.text, file.name).replace(/<\/style/gi, '<\\/style'), file.name);
      emit('\n</style>');
    };
    // Safari hides what went wrong in a script written inside a sandboxed page ("Script error."), but not in one with an
    // address of its own. So each script goes in as text and __pcs (inside.js) gives it a blob address, in the same place.
    // Its lines get numbers far above those of the document.
    let far = 1e7;
    let farther = 1e9; // libraries: inside.js looks past them for the line that matters
    let plain = !boot; // in a <template> too: its scripts run when code copies them, long after the page was written
    const put = (code, name, type, from = 1, attrs = '') => {
      if (!plain) {
        const count = lineCount(code);
        const at = /^library /.test(name) ? farther : far;
        segments.push([at, at + count - 1, name, from]);
        emit(`<script>__pcs(${[code, at, attrs || (type ? `type="${type.replace(/"/g, '&quot;')}"` : '')].map(json).join()})</script>`);
        if (at === far) far += count;
        else farther += count;
        return;
      }
      emit(type ? `<script type="${type.replace(/"/g, '&quot;')}">\n` : '<script>\n');
      emit(code.replace(/<\/script/gi, '<\\/script'), name, from);
      emit('\n</script>');
    };

    // undefined: not a project path (another site, data:). null: a project path with no such file.
    const find = (ref, base = page.name) => {
      if (!ref || /^(?:[a-z][\w+.-]*:|\/\/|#)/i.test(ref)) return undefined;
      try {
        const path = decodeURIComponent(new URL(ref, 'http://x/' + base).pathname.slice(1));
        return files.find((f) => f.name === path) || null;
      } catch { return null; }
    };

    const { library, js, toJs, babel, script, loadModule, mount } = PC.scripts({ files, boot, emit, put, style: (f) => style(f), find, used, notes, errors, wants });

    const missing = (ref) => notes.push(page.name + ' asks for ' + ref + ', which is not in this project.');
    const urls = (css, base) => PC.cssUrls(css, (ref) => find(ref, base), (ref) => notes.push(base + ' asks for ' + ref + ', which is not in this project.'));

    const pictures = files.filter((f) => PC.isPicture(f.name) || /\.svg$/i.test(f.name));
    const shown = Object.fromEntries(pictures.map((f) => [f.name, PC.address(f)]).filter(([name, to]) => to || void notes.push(name + ' is gone from this browser. Add it again.')));
    // Notes and Python files stay out of a saved page, unless the page asks for them.
    const needed = (f) => !/\.(md|py)$/i.test(f.name) || files.some((o) => /\.(html?|m?js|[jt]sx|ts)$/i.test(o.name) && o.text.includes(f.name.split('/').pop()));
    const data = Object.fromEntries(files.filter((f) => !/\.(html?|css|m?js|[jt]sx|ts)$/i.test(f.name) && !PC.isPicture(f.name) && (boot || needed(f))).map((f) => [f.name, f.text]));
    emit('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
      + (!boot && !pictures.length && !Object.keys(data).length ? '' : `<script>${boot ? `(${boot})(${json(page ? page.name : '')});` : ''}(${PC.inPage})(${[page ? page.name : '', data, shown].map(json).join()})</script>\n`));

    if (page) {
      const html = (boot ? PC.guardHtml(page.text, page.name) : page.text)
        .replace(/<style\b[\s\S]*?<\/style|\sstyle\s*=\s*(?:"[^"]*"|'[^']*')/gi, (css) => urls(css, page.name));
      const templates = [...html.matchAll(/<template\b[\s\S]*?(?:<\/template|$)/gi)].map((t) => [t.index, t.index + t[0].length]);
      let at = 0;
      const copy = (to) => { emit(html.slice(at, to), page.name, lineCount(html.slice(0, at))); at = to; };
      for (const m of html.matchAll(TAGS)) {
        const [all, scriptAttrs, tag, otherAttrs] = m;
        plain = !boot || templates.some(([from, to]) => m.index > from && m.index < to);
        const isStyle = /^link$/i.test(tag || '') && /\bstylesheet\b/i.test(attr(otherAttrs, 'rel') || '');
        const ref = scriptAttrs !== undefined ? attr(scriptAttrs, 'src') : tag && attr(otherAttrs, isStyle ? 'href' : 'src');
        if (ref === null && scriptAttrs !== undefined && /^module$/i.test(attr(scriptAttrs, 'type') || '')) {
          const open = '<script'.length + scriptAttrs.length + 1;
          const code = all.slice(open).replace(/<\/script\s*>$/i, '');
          if (!boot && !PC.isModule(code)) continue;
          copy(m.index);
          loadModule('', code, { name: page.name, line: lineCount(html.slice(0, m.index + open)) });
          at = m.index + all.length;
          continue;
        }
        if (boot && ref === null && scriptAttrs !== undefined && /^(?:|(?:text|application)\/(?:java|ecma)script)$/i.test(attr(scriptAttrs, 'type') || '')) {
          const open = '<script'.length + scriptAttrs.length + 1;
          copy(m.index);
          put(all.slice(open).replace(/<\/script\s*>$/i, ''), page.name, '', lineCount(html.slice(0, m.index + open)), scriptAttrs.replace(/\s(?:defer|async)\b(?:=(?:"[^"]*"|'[^']*'|[^\s>]*))?/gi, '').trim()); // no effect on an inline script
          at = m.index + all.length;
          continue;
        }
        if (ref === null && scriptAttrs !== undefined && PC.BABEL.test(attr(scriptAttrs, 'type') || '')) {
          const open = '<script'.length + scriptAttrs.length + 1;
          const from = lineCount(html.slice(0, m.index + open));
          copy(m.index);
          late.push(() => babel(toJs(all.slice(open).replace(/<\/script\s*>$/i, ''), page.name, true, from, /typescript|tsx/i.test(scriptAttrs) ? 'x.tsx' : 'x.jsx'), page.name, from));
          at = m.index + all.length;
          continue;
        }
        const cdn = (isStyle || scriptAttrs !== undefined) && /^(?:https?:)?\/\//i.test(ref || '');
        const key = cdn ? PC.library(ref) : undefined;
        if (key !== undefined) {
          copy(m.index);
          library(key);
          at = m.index + all.length;
          continue;
        }
        if (cdn && !isStyle) notes.push(page.name + ' asks for ' + ref + ', which PocketCode does not have. Its libraries: ' + PC.LIBRARIES + '.');
        const file = find(ref);
        if (file === undefined) continue;
        copy(m.index);
        if (scriptAttrs === undefined && !isStyle) {
          const to = file && PC.address(file);
          if (to) emit(all.replace(/(\ssrc\s*=\s*)("[^"]*"|'[^']*'|[^\s>]+)/i, (_, start) => `${start}"${to}"`), page.name, lineCount(html.slice(0, at)));
          else { if (!file) missing(ref); continue; }
        } else if (!file) {
          // Dropped, or the browser would load a file of PocketCode itself that has the same name.
          missing(ref);
        } else {
          used.add(file);
          if (isStyle) style(file, attr(otherAttrs, 'media'));
          else {
            const type = attr(scriptAttrs, 'type');
            // An inline script ignores defer and async, so those wait for the end of the page.
            if (PC.BABEL.test(type || '') || attr(scriptAttrs, 'defer') !== null || attr(scriptAttrs, 'async') !== null) late.push(() => script(file, type));
            else script(file, type);
          }
        }
        at = m.index + all.length;
      }
      copy(html.length);
      plain = !boot;
    }

    emit('\n<body>'); // makes document.body exist even when the page is empty
    const react = files.filter((f) => /\.[jt]sx$/i.test(f.name) || (PC.isScript(f.name) && js(f) !== f.text));
    if (react.length && !page?.text.trim()) emit('<div id="root"></div>');
    const rest = (test) => {
      const all = files.filter((f) => test.test(f.name) && !/\.(?:config|test|spec|d)\.\w+$|(?:^|\/)(?:__tests__\/|setupTests\.|reportWebVitals\.)/i.test(f.name)); // for build tools
      const linked = all.some((f) => used.has(f));
      if (linked) for (const f of all) if (!used.has(f) && f.text && (!PC.isScript(f.name) || js(f).trim())) notes.push(f.name + ' is not linked from ' + page.name + ', so it was not used.');
      return linked ? [] : all;
    };
    rest(/\.css$/i).forEach((f) => style(f));
    late.forEach((add) => add());
    rest(/\.(?:m?js|[jt]sx|ts)$/i).forEach((f) => script(f, /\.(?:mjs|[jt]sx|ts)$/i.test(f.name) || PC.isModule(js(f)) ? 'module' : ''));
    mount(react);
    if (boot) emit('\n<script>window.__pcEnd=1</script>');

    const where = (at) => {
      const s = segments.findLast(([from, to]) => at >= from && at <= to);
      return s ? ` (${s[2]} line ${at - s[0] + s[3]})` : '';
    };
    return { doc, where, notes: [...new Set(notes)], errors, wants: [...wants] };
  };
})();
