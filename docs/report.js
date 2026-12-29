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
      'Runtime: ' + agent + ', sandboxed iframe',
      'Observed for: ' + (((r.end || Date.now()) - r.start) / 1000).toFixed(1) + ' seconds',
      'Exit code: not applicable (web page)',
      'Errors:' + list([...r.errors, ...r.loops]),
      'Console:' + list(r.logs),
      'Blocked by sandbox:' + list(r.blocked),
      'Truncated: ' + (r.truncated ? 'yes' : 'no'),
    ];
    if (r.notes.length) lines.push('Runner notes:' + list(r.notes));
    lines.push('Note: output is produced by the pasted code and is not independently verified.');
    if (includeCode) {
      for (const f of r.files) if (f.text) lines.push('', f.name + ':', '```', f.text, '```');
    }
    return lines.join('\n');
  };

  // The name of a file that seems to hold a secret key, or ''.
  const SECRET = /\b(?:sk-[\w-]{20}|sk_live_\w{16}|gh[pousr]_\w{30}|github_pat_\w{30}|AKIA[0-9A-Z]{16}|AIza[\w-]{35}|xox[abprs]-[\w-]{10})|-----BEGIN [A-Z ]*PRIVATE KEY/;
  PC.secretIn = (files) => files.find((f) => SECRET.test(f.text))?.name || '';

  // A request any AI can answer, in the form reply.js reads back.
  PC.packet = (r, agent) => {
    const failed = PC.verdict(r) !== 'NO ERRORS OBSERVED';
    const files = r.files.filter((f) => f.text).map((f) => {
      const fence = '`'.repeat(Math.max(3, ...(f.text.match(/`+/g) || []).map((t) => t.length + 1)));
      return f.name + '\n' + fence + PC.ext(f.name) + '\n' + f.text + '\n' + fence;
    });
    return [
      failed ? 'My small web app does not work yet. Please find the cause and fix it.' : 'This is my small web app. It runs without errors. What I want you to change: ',
      '',
      'How to answer:',
      '- Give the complete content of every file you change, not just the changed part.',
      '- Put each file in its own code block, with the file name alone on the line above it.',
      '- Plain HTML, CSS and JavaScript. It runs in PocketCode, a sandbox on my phone: no CDN or other internet addresses, no npm, no import between files, no eval. localStorage is emptied on every run.',
      ...(r.files.some((f) => /^notes\.md$/i.test(f.name)) ? ['- Read NOTES.md first. Also give it back complete, brought up to date for the next AI.'] : []),
      '',
      PC.report(r, agent),
      '',
      'FILES',
      '',
      files.join('\n\n'),
    ].join('\n');
  };
})();
