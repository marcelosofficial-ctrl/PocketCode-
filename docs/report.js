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
      for (const [box, code] of Object.entries(r.parts)) if (code) lines.push('', box.toUpperCase() + ' box:', '```', code, '```');
    }
    return lines.join('\n');
  };
})();
