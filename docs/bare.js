'use strict';
// Code that comes without ``` fences: only the code was copied, or the whole answer was picked up from the screen.
// Rule: words are cut off only at the edges and only when they are surely words. What is unclear stays, and gets a doubt.
globalThis.PC = globalThis.PC || {};
(() => {
  const LABEL = /^(?:html5?|css3?|javascript|js|typescript|tsx?|jsx|react|python3?|py|json|svg)$/i; // the small word above a code box
  const BUTTON = /^(?:copy(?: code)?|edit|run|preview)$/i;
  const CODE = /^(?:const|let|var|function|return|import|export|if|else|elif|for|while|do|switch|case|default|break|continue|class|def|from|print|async|await|new|throw|try|catch|except|finally|with|raise|del|global|nonlocal|lambda|type|interface|enum|public|private|static|pass|yield|assert|debugger|delete|typeof|void)\b/;

  // Is this line surely words and not code?
  function words(line) {
    const t = line.trim();
    if (!t || BUTTON.test(t) || /^#{2,6} /.test(t) || /^[-•*] \S/.test(line)) return true;
    if (CODE.test(t) || /^[[\](){}<>.;,$+=&|?:%~^\\/#@"'`_-]*(?:[[\](){}<>.;,$+=&|?:%~^\\/#@"'`_]|--)/.test(t.replace(/^(?:- |\*\*)/, '')) || /[;{}[,(\\]$|=>|[=!<>]=| = |^[a-z-]+: |^\*\/|\*\/$/.test(t)) return false;
    if (/^[^\w\s]*[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Thai}]/u.test(t)) return true;
    const s = t.replace(/^(?:\d+[.)]\s*|[^\p{L}\p{N}]+)/u, '');
    return /^[\p{L}\p{N}'’_*`"”-]+[,.:;!?…]?\)?\s+[^\s=+*/%&|<>?-]/u.test(s) || /^\p{L}+[.!?:…]$/u.test(s) || /^\p{Lu}\p{L}+$/u.test(s) || /^[\p{L}\p{N}'’_*`"”-]+\s+[–—-]\s+\p{L}/u.test(s);
  }
  function trim(lines) {
    let [a, b] = [0, lines.length];
    while (a < b && (words(lines[a]) || LABEL.test(lines[a].trim()))) a += 1;
    while (b > a && words(lines[b - 1])) b -= 1;
    return lines.slice(a, b);
  }

  // Can it be read as this kind? Without Sucrase (still loading) nobody knows: yes.
  const reads = (text, kind) => {
    const js = kind === 'js' ? { code: text } : PC.toJs(text, 'x.' + kind);
    return !js || (!js.error && (PC.guard(js.code, '') !== null || PC.guard(js.code, '', 1, 'module') !== null));
  };
  function kindOf(text) {
    if (/^\s*<(?:!doctype|html)\b/i.test(text)) return 'html';
    if (/^\s*[[{]/.test(text)) try { JSON.parse(text); return 'json'; } catch { /* not JSON */ }
    if (/\bclassName=|\bfrom\s+["']react["']|\buse(?:State|Effect|Ref)\(/.test(text)) return /^[ \t]*(?:interface|type)\s+\w+|:[ \t]*(?:string|number|boolean|React\.\w+)\b|\buse\w+<\w/m.test(text) ? 'tsx' : 'jsx';
    if (/^(?:(?:async )?def \w+\(|class \w+[^{\n]*:$|from [\w.]+ import |import [\w., ]+$|print\(|if __name__|(?:for|while|if) [^{;\n]+:$)/m.test(text) && !/^(?:const|let|var|function)\b|;$/m.test(text)) return 'py';
    if (/^\s*<[a-z!][^>]*>/i.test(text)) return 'html';
    if (/^(?:export )?(?:interface|type|enum) \w+/m.test(text) && !/<\/|\/>/.test(text) && reads(text, 'ts')) return 'ts';
    if (/[;{}=(]/.test(text) && reads(text, 'js')) return 'js';
    if (/<\/|\/>/.test(text)) for (const k of ['jsx', 'tsx']) if (reads(text, k)) return k;
    if (/^(?:const|let|var|function|import|export) /m.test(text)) return 'js'; // broken or cut off: PC.doubt says so
    return /^[ \t]*(?:[.#@:*]?[\w-][^{};\n]*|\*)\{(?:[^{}:]*:[^{}]*\}|\s*[.#@:*]?[\w-][^{};\n]*\{)/m.test(text) ? 'css' : '';
  }

  // The name in a heading such as "2. style.css (the look)", or ''.
  function heading(line, nameIn) {
    if (line.length > 200 || /^(?:\s{2,}|\t|# )/.test(line) || /[;{}=<>"']/.test(line)) return '';
    const m = /^[\s*#`•-]*(?:\d+[.)]\s*)?[*`]*(?:file(?:name)?\s*:\s*)?[*`]*([^\s*`:()]+)[*`]*(?:$|\s*:?[*`]*\s*$|\s*(?:\(|–|—|- |: ))/i.exec(line);
    return m && nameIn(m[1]) === m[1].replace(/^[./]+/, '') ? nameIn(m[1]) : '';
  }

  // Returns the files as { name, text, open }. open 'words': words of the AI may still be in it.
  PC.bare = (text, files, open, { nameIn, firstName, known, guess }) => {
    if (/^@@ .*@@/m.test(text)) return []; // a patch, not a file
    const parts = [{ name: '', lines: [] }];
    let before = ''; // the line above
    for (const line of text.split('\n')) {
      const name = heading(line, nameIn);
      const last = parts.at(-1);
      if (name) {
        const list = !!(last.name || last.list) && !last.lines.some((l) => l.trim()); // names under each other are a list of files, no headings
        if (list) last.name = '';
        parts.push({ name: list ? '' : name, list, lines: [] });
      } else if (LABEL.test(line.trimEnd()) && (!before.trim() || words(before) || heading(before, nameIn)) && trim(last.lines).length) parts.push({ name: '', lines: [line] });
      else last.lines.push(line);
      before = line;
    }
    const out = [];
    for (const part of parts) {
      let lines = /\.(?:md|txt|csv)$/i.test(part.name) ? part.lines : trim(part.lines);
      let { name } = part;
      while (lines.length) {
        const end = /^\s*<(?:!doctype|html)\b/i.test(lines[0]) || /^\s*<!--/.test(lines[0]) ? lines.findIndex((l) => /^\s*<\/html\s*>/i.test(l)) + 1 : 0;
        const own = (end ? lines.slice(0, end) : lines).join('\n').trim();
        const kind = kindOf(own);
        name ||= firstName(own);
        const mixed = /^(?:py|css|html)$/.test(kind) && own.split(/\n[ \t]*\n/).some((p) => p.split('\n').every((l) => /^\S/.test(l) && words(l) && /\s\S+\s\S+\s/.test(l)));
        if (own && (/\.(?:md|txt|csv|json|svg)$/i.test(name) || kind || /[{};]\s*\n[\s\S]*[{};]\s*(?:\n|$)/.test(own))) out.push({ name: name ? known(name, files) : guess(kind, files, open), text: own, open: mixed && 'words' });
        name = '';
        lines = end ? trim(lines.slice(end)) : [];
      }
    }
    return out;
  };
})();
