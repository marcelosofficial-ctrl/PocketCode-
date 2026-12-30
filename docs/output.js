'use strict';
// The output list: rows, the line a row points to, the result. app.js calls render().
// Error and loop rows end with a line number added by runner.js; pasted text can fake one, which only moves the cursor.
function place(text) {
  const m = / line (\d+)\)$/.exec(text);
  const loop = /, line (\d+) \(.+\)$/.exec(text);
  const f = project.files.find(({ name }) => (m ? text.slice(0, m.index).endsWith(' (' + name) : loop && text.endsWith(' (' + name + ')')));
  return f && [f, +(m || loop)[1]];
}

function jump(f, line) {
  select(f);
  const { area, pane } = views.get(f);
  const above = area.value.split('\n').slice(0, line - 1);
  const at = Math.min(area.value.length, above.join('\n').length + (above.length ? 1 : 0));
  const start = at + /^[ \t]*/.exec(area.value.slice(at))[0].length;
  area.focus({ preventScroll: true });
  area.setSelectionRange(start, start);
  pane.scrollLeft = 0;
  pane.scrollTop = (above.length - 2) * 25; // 25 = line height; near the top stays clear of the keyboard
}

const still = matchMedia('(prefers-reduced-motion: reduce)');
// Only rows that are new slide in, never while typing. Unchanged rows are reused so a re-render does not cut them off.
function enter(li, order) {
  if (still.matches || order > 7 || document.activeElement?.tagName === 'TEXTAREA') return;
  li.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }],
    { duration: 180, delay: order * 30, easing: 'cubic-bezier(.23,1,.32,1)', fill: 'backwards' });
}

function render(run) {
  const waiting = !run.loaded && !run.stopped && !run.timedOut && !run.errors.length;
  const verdict = waiting ? (run.ask !== null ? 'Waiting for your answer' : run.step || 'Running...') : PC.verdict(run);
  $('status').textContent = verdict + (!waiting && run.truncated ? ' (output truncated)' : '');
  if (!waiting) PC.history.mark(project.id, run.version, verdict);
  const state = waiting ? (run.ask !== null ? 'partial' : 'running') : { FAIL: 'fail', INCOMPLETE: 'partial' }[verdict] || 'clean';
  $('status').dataset.state = state;
  $('badge').dataset.state = state;
  $('badge').textContent = run.errors.length || '';
  $('badge').hidden = false;
  document.body.classList.toggle('running', state === 'running');
  $('full').hidden = !!run.python || run.stopped;
  if (state === 'fail' && run.took === undefined) fullScreen(false); // it did not even start: show why
  if (!waiting) run.took ??= (run.ask === null ? Date.now() : run.askedAt) - run.start - run.waited; // without the time you took to answer
  $('fix').dataset.repair = state !== 'clean' && !waiting;
  if (state === 'clean') project.sentError = project.tried = ''; // solved: the same error later is a new one
  $('fix').textContent = $('fix').dataset.repair === 'true' ? 'Fix it with an AI' : 'Ask for a change';
  $('fix').classList.toggle('primary', state === 'fail');
  const facts = $('facts').querySelectorAll('dd');
  $('facts').querySelector('dt').textContent = run.python ? 'Time' : 'Loaded in';
  const more = (list) => (list.length >= 200 ? '+' : ''); // runner.js keeps the first 200
  facts[0].textContent = waiting ? '...' : (run.took / 1000).toFixed(1) + ' s';
  facts[1].textContent = run.errors.length + more(run.errors);
  facts[1].parentNode.classList.toggle('bad', !!run.errors.length);
  const lines = run.logs.length && run.logs.join('\n').split('\n').length;
  facts[2].textContent = lines + more(run.logs) + (lines === 1 ? ' line' : ' lines');
  $('facts').hidden = false;
  const made = (run.rowEls ||= new Map());
  let fresh = 0;
  const rows = [['error', run.errors], ['loop', run.loops], ['blocked', run.blocked], ['log', run.logs], ['note', run.notes]]
    .flatMap(([kind, list]) => list.map((text, i) => {
      const shown = (kind === 'blocked' ? (/^connect-src /.test(text) ? 'No internet in PocketCode: ' + text.slice(12) : 'blocked: ' + text) : text);
      const old = made.get(kind + i);
      if (old?.textContent === shown) return old;
      const li = document.createElement('li');
      made.set(kind + i, li);
      enter(li, fresh++);
      li.className = kind;
      const to = (kind === 'error' || kind === 'loop') && place(text);
      const el = to ? li.appendChild(document.createElement('button')) : li;
      el.textContent = shown;
      if (to) {
        el.type = 'button';
        el.addEventListener('click', () => jump(...to));
      }
      return li;
    }));
  $('output').replaceChildren(...rows);
  if (run.python && run.loaded) $('stop').disabled = true; // a page goes on after loading, a program does not
  const ask = waiting && run.ask !== null;
  if (ask && $('answer').hidden) {
    $('answer').querySelector('label').textContent = run.ask || 'The program waits for text';
    $('answer').hidden = false;
    $('answer-text').value = '';
    $('answer-text').focus({ preventScroll: true });
    $('answer').scrollIntoView({ block: 'nearest' });
  }
  $('answer').hidden = !ask;
  const wrote = run.made.filter((f) => f.text !== null && !PC.badName(f.name) && textOf(f.name) !== f.text);
  $('made').hidden = !wrote.length;
  $('made').querySelector('span').textContent = 'Keep ' + (wrote.length === 1 ? PC.short(wrote[0].name) : wrote.length + ' files') + ' the program wrote';
}

// The running page takes the whole screen. The project remembers it.
function fullScreen(on) {
  document.body.classList.toggle('full', on);
  if (!on) underline(); // the tabs had no size while they were hidden
  $('status').dataset.name = project.name;
  $('close').setAttribute('aria-label', on ? 'Leave full screen' : 'Back to code');
}
for (const [id, on] of [['full', true], ['close', false]]) $(id).addEventListener('click', () => {
  if (!on && !document.body.classList.contains('full')) return openSheet(false);
  fullScreen(on);
  openSheet(true); // the phone may have been turned meanwhile
  $(on ? 'close' : 'full').focus({ preventScroll: true });
  project.full = on;
  PC.store.save(project);
});
