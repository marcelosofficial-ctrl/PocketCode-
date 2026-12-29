'use strict';
// Makes one document out of a project's files, and knows which file each of its lines came from.
globalThis.PC = globalThis.PC || {};
(() => {
  const lineCount = (s) => s.split('\n').length;

  const attr = (attrs, name) => {
    const m = new RegExp(`(?:^|\\s)${name}(?:\\s*=\\s*(?:"([^"]*)"|'([^']*)'|([^\\s"'>]+))|(?=[\\s/]|$))`, 'i').exec(attrs);
    return m && (m[1] ?? m[2] ?? m[3] ?? '');
  };
  const ATTRS = `((?:"[^"]*"|'[^']*'|[^'">])*)`;
  const TAGS = new RegExp(`<!--[\\s\\S]*?(?:-->|$)|<script\\b${ATTRS}>[\\s\\S]*?</script\\s*>|<(link|img)\\b${ATTRS}>`, 'gi');

  // One document out of many files. The page goes in as written; linked styles and scripts are written in place of
  // their tags. If it links none of the project's styles (or scripts), all of them are added at the end instead.
  // boot runs before everything else in the document, as text. Returns { doc, where, notes }.
  PC.link = (files, page, boot) => {
    const notes = [];
    const segments = []; // which lines of the document came from which file
    const used = new Set();
    const late = [];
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
      emit(media ? `<style media="${media.replace(/"/g, '&quot;')}">\n` : '<style>\n');
      emit(file.text.replace(/<\/style/gi, '<\\/style'), file.name);
      emit('\n</style>');
    };
    const script = (file, type) => {
      const isModule = /^module$/i.test(type || '');
      let code = file.text;
      if (!type || isModule || /javascript/i.test(type)) {
        const safe = PC.guard(code, file.name, 1, isModule ? 'module' : 'script');
        if (safe === null) notes.push('Loop guard could not read ' + file.name + ', so it ran unguarded.');
        else code = safe;
        const from = isModule && /^\s*(?:import|export)\b[^;'"]*["'](\.[^"']+)/m.exec(file.text);
        if (from) notes.push(file.name + ' imports ' + from[1] + '. Imports between files do not work here yet: use one <script src> per file.');
      }
      emit(type ? `<script type="${type.replace(/"/g, '&quot;')}">\n` : '<script>\n');
      emit(code.replace(/<\/script/gi, '<\\/script'), file.name);
      emit('\n</script>');
    };

    // undefined: not a project path (another site, data:). null: a project path with no such file.
    const find = (ref) => {
      if (!ref || /^(?:[a-z][\w+.-]*:|\/\/|#)/i.test(ref)) return undefined;
      try {
        const path = decodeURIComponent(new URL(ref, 'http://x/' + page.name).pathname.slice(1));
        return files.find((f) => f.name === path) || null;
      } catch { return null; }
    };

    const data = Object.fromEntries(files.filter((f) => !/\.(html?|css|m?js)$/i.test(f.name)).map((f) => [f.name, f.text]));
    emit('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
      + `<script>(${boot})(${[page ? page.name : '', data].map((v) => JSON.stringify(v).replace(/</g, '\\u003c')).join()})</script>\n`);

    if (page) {
      const html = PC.guardHtml(page.text, page.name);
      let at = 0;
      const copy = (to) => { emit(html.slice(at, to), page.name, lineCount(html.slice(0, at))); at = to; };
      for (const m of html.matchAll(TAGS)) {
        const [all, scriptAttrs, tag, otherAttrs] = m;
        const isStyle = /^link$/i.test(tag || '') && /\bstylesheet\b/i.test(attr(otherAttrs, 'rel') || '');
        const ref = scriptAttrs !== undefined ? attr(scriptAttrs, 'src') : tag && attr(otherAttrs, isStyle ? 'href' : 'src');
        const file = find(ref);
        if (file === undefined) continue;
        copy(m.index);
        if (scriptAttrs === undefined && !isStyle) {
          // <img>: only svg files can be in a project
          if (file && /\.svg$/i.test(file.name)) emit(all.replace(ref, () => 'data:image/svg+xml,' + encodeURIComponent(file.text).replace(/'/g, '%27')), page.name, lineCount(html.slice(0, at)));
          else continue;
        } else if (!file) {
          // Dropped, or the browser would load a file of PocketCode itself that has the same name.
          notes.push(page.name + ' asks for ' + ref + ', which is not in this project.');
        } else {
          used.add(file);
          if (isStyle) style(file, attr(otherAttrs, 'media'));
          else {
            const type = attr(scriptAttrs, 'type');
            // An inline script ignores defer and async, so those wait for the end of the page.
            if (attr(scriptAttrs, 'defer') !== null || attr(scriptAttrs, 'async') !== null) late.push(() => script(file, type));
            else script(file, type);
          }
        }
        at = m.index + all.length;
      }
      copy(html.length);
    }

    emit('\n<body>'); // makes document.body exist even when the page is empty
    const rest = (test) => {
      const all = files.filter((f) => test.test(f.name));
      const linked = all.some((f) => used.has(f));
      if (linked) for (const f of all) if (!used.has(f) && f.text) notes.push(f.name + ' is not linked from ' + page.name + ', so it was not used.');
      return linked ? [] : all;
    };
    rest(/\.css$/i).forEach((f) => style(f));
    late.forEach((add) => add());
    rest(/\.m?js$/i).forEach((f) => script(f, /\.mjs$/i.test(f.name) ? 'module' : ''));
    emit('\n<script>window.__pcEnd=1</script>');

    const where = (at) => {
      const s = segments.findLast(([from, to]) => at >= from && at <= to);
      return s ? ` (${s[2]} line ${at - s[0] + s[3]})` : '';
    };
    return { doc, where, notes };
  };
})();
