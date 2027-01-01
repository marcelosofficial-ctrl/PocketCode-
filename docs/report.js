'use strict';
// Plain-text run report. Never says PASS: a quiet console does not show the page is correct.
globalThis.PC = globalThis.PC || {};
(() => {
  PC.verdict = (r) => (r.errors.length ? 'FAIL' : !r.loaded || r.loops.length ? 'INCOMPLETE' : 'NO ERRORS OBSERVED');

  // Entries are indented so pasted code cannot forge report fields on a new line.
  const list = (items) => (items.length ? items.map((t) => '\n- ' + t.split(/\r\n|[\r\n\u2028\u2029]/).join('\n  ')).join('') : ' none');

  PC.report = (r, agent, includeCode) => {
    const lines = [
      'POCKETCODE RUN REPORT',
      'Report format: 1',
      'Verdict: ' + PC.verdict(r),
      'Runtime: ' + agent + (r.python ? ', Python 3.14 (Pyodide) in a sandboxed worker' : ', sandboxed iframe'),
      'Observed for: ' + (((r.end || Date.now()) - r.start) / 1000).toFixed(1) + ' seconds',
      ...(r.python ? [] : ['Exit code: not applicable (web page)']),
      'Errors:' + list([...r.errors, ...r.loops]),
      'Console:' + list(r.logs),
      'Blocked by sandbox:' + list(r.blocked),
      'Truncated: ' + (r.truncated ? 'yes' : 'no'),
    ];
    if (r.notes.length) lines.push('Runner notes:' + list(r.notes));
    lines.push('Note: output is produced by the pasted code and is not independently verified.');
    if (includeCode) {
      for (const f of r.files) if (f.text && !PC.isPicture(f.name)) lines.push('', f.name + ':', '```', f.text, '```');
    }
    return lines.join('\n');
  };

  // The name of a file that seems to hold a secret key, or ''.
  const SECRET = /\b(?:sk-[\w-]{20}|sk_live_\w{16}|gh[pousr]_\w{30}|github_pat_\w{30}|AKIA[0-9A-Z]{16}|AIza[\w-]{35}|xox[abprs]-[\w-]{10})|-----BEGIN [A-Z ]*PRIVATE KEY/;
  PC.secretIn = (files) => files.find((f) => SECRET.test(f.text))?.name || '';

  PC.END = '(End of the request)'; // someone may copy it together with the answer
  const block = (f) => {
    const fence = '`'.repeat(Math.max(3, ...(f.text.match(/`+/g) || []).map((t) => t.length + 1)));
    return f.name + '\n' + fence + PC.ext(f.name) + '\n' + f.text + '\n' + fence;
  };
  // The AI gave only the changed part. For the same chat, so it knows the change.
  PC.askWhole = (files) => ['Your last answer had only a part of ' + files.map((f) => f.name).join(' and ') + '. Please put your change in and give me the whole file.', '',
    'How to answer:', '- Give the complete content, not just the changed part.', '- Put each file in its own code block, with the file name alone on the line above it.', '', 'FILES AS THEY ARE NOW', '', files.map(block).join('\n\n'), '', PC.END].join('\n');
  // A request any AI can answer, in the form reply.js reads back. run: the last run, if these files have run. goal: the user's words.
  PC.packet = (files, run, agent, goal = '') => {
    const python = files.some((f) => PC.isPython(f.name));
    const web = files.some((f) => PC.isPage(f.name) && f.text);
    const code = files.filter((f) => f.text && !PC.isPicture(f.name));
    const pictures = files.filter((f) => PC.isPicture(f.name)).map((f) => f.name + ' (' + PC.pictures.about(f.text) + ')');
    const app = python && !web ? 'my small Python program' : 'my small web app';
    const failed = run && PC.verdict(run) !== 'NO ERRORS OBSERVED';
    const blocks = code.map(block);
    return [
      !code.length ? 'Please build this for me as ' + app.replace('my', 'a') + ': ' + goal
        : goal ? 'This is ' + app + '. What I want: ' + goal
          : failed ? app[0].toUpperCase() + app.slice(1) + ' does not work yet. Please find the cause and fix it.' : 'This is ' + app + '. It runs without errors. What I want you to change: ',
      '',
      'How to answer:',
      '- Give the complete content of every file you change or add, not just the changed part.',
      '- Put each file in its own code block, with the file name alone on the line above it' + (code.length ? '.' : python && !web ? ': main.py.' : ': index.html, style.css, script.js.'),
      ...(web || !python ? ['- Web pages: HTML, CSS and JavaScript. They run in PocketCode, a sandbox on my phone: no internet, no npm, no eval. Script files can import each other by path. If a library helps, only these work, by their usual CDN tag or import: ' + PC.LIBRARIES + '. A React app can be just App.jsx with a default export: no build step, no index.html. localStorage is kept between runs. Do not use alert, confirm or prompt: ask in the page itself. Make it work on a small touch screen.'] : []),
      ...(python ? ['- Python: 3.14 with the standard library only. It runs in PocketCode, a sandbox on my phone: no pip, no internet, no windows (tkinter, turtle, pygame), no threads or subprocess. print() and input() work, and it can open() the files of the project. main.py is the file that starts.'] : []),
      ...(pictures.length ? ['- Pictures in the project, use them by name: ' + pictures.join(', ') + '.'] : []),
      ...(files.some((f) => /^notes\.md$/i.test(f.name)) ? ['- Read NOTES.md first. Also give it back complete, brought up to date for the next AI.'] : []),
      ...(run ? ['', PC.report(run, agent)] : []),
      ...(blocks.length ? ['', 'FILES', '', blocks.join('\n\n')] : []),
      '', PC.END,
    ].join('\n');
  };
})();
