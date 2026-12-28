'use strict';
// UI only. Sandbox and message rules live in runner.js. Never use innerHTML or eval here.
const $ = (id) => document.getElementById(id);
const KEY = 'pocketcode:draft'; // prefix matters: every <user>.github.io project shares one storage
const BOXES = ['html', 'css', 'js'];
let current = null;

const parts = () => Object.fromEntries(BOXES.map((b) => [b, $(b).value]));
function save() {
  try { localStorage.setItem(KEY, JSON.stringify(parts())); } catch { $('status').textContent = 'Draft could not be saved on this device.'; }
}
try {
  const draft = JSON.parse(localStorage.getItem(KEY)) || {};
  for (const b of BOXES) $(b).value = typeof draft[b] === 'string' ? draft[b] : '';
} catch { /* unreadable draft: start empty, never auto-run */ }
for (const b of BOXES) $(b).addEventListener('input', save);

function render(run) {
  const waiting = !run.loaded && !run.stopped && !run.timedOut && !run.errors.length;
  $('status').textContent = waiting ? 'Running...' : PC.verdict(run) + (run.truncated ? ' (output truncated)' : '');
  const rows = [['error', run.errors], ['loop', run.loops], ['blocked', run.blocked], ['log', run.logs], ['note', run.notes]]
    .flatMap(([kind, list]) => list.map((text) => {
      const li = document.createElement('li');
      li.className = kind;
      li.textContent = (kind === 'blocked' ? 'blocked: ' : '') + text;
      return li;
    }));
  $('output').replaceChildren(...rows);
}

$('run').addEventListener('click', () => {
  save(); // before running: pasted code may freeze the page
  if (current) current.stop();
  $('report').hidden = true;
  $('copied').textContent = '';
  current = PC.run(parts(), $('preview'), render);
  $('stop').disabled = false;
  $('copy').disabled = false;
  render(current);
});

$('stop').addEventListener('click', () => {
  current.stop();
  $('stop').disabled = true;
  render(current);
});

$('copy').addEventListener('click', async () => {
  const box = $('report');
  box.value = PC.report(current, navigator.userAgent, $('include').checked);
  box.hidden = false;
  try {
    await navigator.clipboard.writeText(box.value);
    $('copied').textContent = 'Report copied.';
  } catch {
    box.focus();
    box.select();
    $('copied').textContent = 'Could not copy automatically. The text is selected: copy it by hand.';
  }
});

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
