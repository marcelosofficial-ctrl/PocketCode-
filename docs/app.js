'use strict';
// UI only. Sandbox and message rules live in runner.js. Never use innerHTML or eval here.
const $ = (id) => document.getElementById(id);
const KEY = 'pocketcode:draft'; // prefix matters: every <user>.github.io project shares one storage
const BOXES = ['html', 'css', 'js'];
const EXAMPLE = {
  html: '<h1>Pocket counter</h1>\n<p>Taps: <b id="count">0</b></p>\n<button id="tap">Tap me</button>\n',
  css: 'body {\n  font-family: system-ui, sans-serif;\n  padding: 24px;\n}\n\nbutton {\n  font-size: 17px;\n  padding: 10px 18px;\n}\n',
  js: "// Runs after the HTML above\nlet taps = 0;\n\ndocument.querySelector('#tap').onclick = () => {\n  taps += 1;\n  document.querySelector('#count').textContent = taps;\n  console.log(`tapped ${taps}`);\n};\n\nconsole.log('ready');\n",
};
let current = null;
let box = 'html';

const parts = () => Object.fromEntries(BOXES.map((b) => [b, $(b).value]));
function save() {
  try {
    localStorage.setItem(KEY, JSON.stringify(parts()));
    $('notice').hidden = true;
  } catch {
    $('notice').textContent = 'Draft could not be saved on this device.';
    $('notice').hidden = false;
  }
}

const isEmpty = () => BOXES.every((b) => !$(b).value);
const showEmpty = () => {
  const hide = !isEmpty() || document.activeElement === $(box);
  if (hide && !$('empty').hidden) $('empty').classList.add('seen'); // its artwork has drawn once
  $('empty').hidden = hide;
};

const wide = matchMedia('(min-width: 900px) and (min-height: 500px)'); // output sits beside the code (style.css)
function openSheet(open) {
  document.body.classList.toggle('output-open', open);
  $('show').setAttribute('aria-expanded', String(open));
  $('show').querySelector('span').textContent = open ? 'Code' : 'Output';
  $('editor').inert = open && !wide.matches;
  if (open && !wide.matches) {
    if (document.activeElement) document.activeElement.blur();
    $('keys').hidden = true;
  }
}

function select(name) {
  box = name;
  for (const b of BOXES) {
    $('tab-' + b).setAttribute('aria-selected', String(b === name));
    $('tab-' + b).tabIndex = b === name ? 0 : -1;
    $('pane-' + b).hidden = b !== name;
  }
  openSheet(false);
  PC.keys($('keys'), box, () => $(box));
  showEmpty();
}

function fill(values) {
  for (const b of BOXES) {
    $(b).value = values[b];
    PC.paint($(b));
  }
  showEmpty();
}

try {
  const draft = JSON.parse(localStorage.getItem(KEY)) || {};
  fill(Object.fromEntries(BOXES.map((b) => [b, typeof draft[b] === 'string' ? draft[b] : ''])));
} catch { fill({ html: '', css: '', js: '' }); /* unreadable draft: start empty, never auto-run */ }
select(BOXES.find((b) => $(b).value) || 'html');

for (const b of BOXES) {
  PC.typing($(b));
  $(b).addEventListener('input', () => { PC.paint($(b)); save(); });
  $(b).addEventListener('focus', () => { $('keys').hidden = false; showEmpty(); });
  $(b).addEventListener('blur', () => { $('keys').hidden = true; showEmpty(); });
  // A tapped file slides in from its side; arrow keys and error jumps stay instant.
  $('tab-' + b).addEventListener('click', () => {
    const step = Math.sign(BOXES.indexOf(b) - BOXES.indexOf(box));
    select(b);
    if (step && !still.matches) $('pane-' + b).animate([{ opacity: 0, transform: `translateX(${step * 12}px)` }, { opacity: 1, transform: 'none' }],
      { duration: 200, easing: 'cubic-bezier(.23,1,.32,1)' });
  });
}
document.querySelector('.files').addEventListener('keydown', (e) => {
  const step = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
  if (!step) return;
  select(BOXES[(BOXES.indexOf(box) + step + 3) % 3]);
  $('tab-' + box).focus();
});

// Error and loop rows end with a line number added by runner.js; pasted text can fake one, which only moves the cursor.
function place(text) {
  const m = / \((JS|HTML) line (\d+)\)$/.exec(text);
  if (m) return [m[1].toLowerCase(), +m[2]];
  const loop = /, line (\d+) \((JS|HTML) box\)$/.exec(text);
  return loop && [loop[2].toLowerCase(), +loop[1]];
}

function jump(name, line) {
  select(name);
  const area = $(name);
  const above = area.value.split('\n').slice(0, line - 1);
  const at = Math.min(area.value.length, above.join('\n').length + (above.length ? 1 : 0));
  const start = at + /^[ \t]*/.exec(area.value.slice(at))[0].length;
  area.focus({ preventScroll: true });
  area.setSelectionRange(start, start);
  const pane = $('pane-' + name);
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
  const verdict = waiting ? 'Running...' : PC.verdict(run);
  $('status').textContent = verdict + (!waiting && run.truncated ? ' (output truncated)' : '');
  const state = waiting ? 'running' : { FAIL: 'fail', INCOMPLETE: 'partial' }[verdict] || 'clean';
  $('status').dataset.state = state;
  $('badge').dataset.state = state;
  $('badge').textContent = run.errors.length || '';
  $('badge').hidden = false;
  const made = (run.rowEls ||= new Map());
  let fresh = 0;
  const rows = [['error', run.errors], ['loop', run.loops], ['blocked', run.blocked], ['log', run.logs], ['note', run.notes]]
    .flatMap(([kind, list]) => list.map((text, i) => {
      const shown = (kind === 'blocked' ? 'blocked: ' : '') + text;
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
}

$('run').addEventListener('click', () => {
  save(); // before running: pasted code may freeze the page
  if (current) current.stop();
  $('report').hidden = true;
  $('copied').textContent = '';
  openSheet(true); // before the frame exists, so pasted code measures a real size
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

$('show').addEventListener('click', () => openSheet(!document.body.classList.contains('output-open')));
wide.addEventListener('change', () => openSheet(false));
$('close').addEventListener('click', () => openSheet(false));
addEventListener('keydown', (e) => { if (e.key === 'Escape' && !$('menu').open) openSheet(false); });

// Phone: the output sheet follows the finger on its top bar. A flick or a third of the way closes it.
const sheet = $('sheet');
const bar = sheet.querySelector('.verdict');
let drag = null;
bar.addEventListener('pointerdown', (e) => {
  if (wide.matches || !e.isPrimary || e.button || e.target.closest('button')) return;
  bar.setPointerCapture(e.pointerId);
  drag = { from: e.clientY, y: 0, at: e.timeStamp, speed: 0 };
  sheet.style.transition = 'none';
  sheet.classList.add('dragging'); // or the preview frame swallows the release
});
bar.addEventListener('pointermove', (e) => {
  if (!drag) return;
  const raw = e.clientY - drag.from;
  const y = raw > 0 ? raw : (raw * 40) / (40 - raw); // above its place it resists
  drag.speed = (y - drag.y) / Math.max(1, e.timeStamp - drag.at);
  Object.assign(drag, { y, at: e.timeStamp });
  sheet.style.transform = `translateY(${y}px)`;
});
function drop(e) {
  if (!drag) return;
  const { y, at, speed } = drag;
  drag = null;
  sheet.style.transition = '';
  sheet.classList.remove('dragging');
  const flick = e.timeStamp - at < 80 && speed > 0.5;
  if (e.type === 'pointerup' && (flick || y > sheet.clientHeight / 3)) {
    openSheet(false);
  }
  sheet.style.transform = ''; // the stylesheet's transition carries on from where the finger let go
}
bar.addEventListener('pointerup', drop);
bar.addEventListener('pointercancel', drop);

// Empty screen only: the contour artwork leans a little toward the mouse or finger.
const art = $('art');
$('editor').addEventListener('pointermove', (e) => {
  if (still.matches || $('empty').hidden) return;
  const area = $('editor').getBoundingClientRect();
  art.style.transform = `translate(${((e.clientX - area.left) / area.width - 0.5) * -18}px, ${((e.clientY - area.top) / area.height - 0.5) * -14}px) scale(1.05)`;
}, { passive: true });
$('editor').addEventListener('pointerleave', () => { art.style.transform = ''; });

$('copy').addEventListener('click', async () => {
  const out = $('report');
  out.value = PC.report(current, navigator.userAgent, $('include').checked);
  out.hidden = false;
  try {
    await navigator.clipboard.writeText(out.value);
    $('copied').textContent = 'Report copied.';
    if (!still.matches) $('copied').animate([{ opacity: 0, transform: 'translateY(4px)' }, { opacity: 1, transform: 'none' }], { duration: 180, easing: 'cubic-bezier(.23,1,.32,1)' });
  } catch {
    out.focus();
    out.select();
    $('copied').textContent = 'Could not copy automatically. The text is selected: copy it by hand.';
  }
  $('copied').scrollIntoView({ block: 'nearest' });
});

function loadExample() {
  if (!isEmpty() && !confirm('Replace all three files with the example?')) return;
  fill(EXAMPLE);
  save();
  select('js');
}
$('example').addEventListener('click', loadExample);

$('more').addEventListener('click', () => {
  $('m-clear').querySelector('span').textContent = 'Clear ' + $('tab-' + box).textContent;
  $('menu').showModal();
});
$('menu').addEventListener('click', (e) => { if (e.target === $('menu')) $('menu').close(); }); // backdrop
$('m-example').addEventListener('click', () => { $('menu').close(); loadExample(); });
for (const [id, names] of [['m-clear', () => [box]], ['m-wipe', () => BOXES]]) {
  $(id).addEventListener('click', () => {
    $('menu').close();
    const gone = names();
    if (!gone.some((b) => $(b).value) || !confirm('Delete the code in ' + gone.map((b) => $('tab-' + b).textContent).join(', ') + '?')) return;
    fill({ ...parts(), ...Object.fromEntries(gone.map((b) => [b, ''])) });
    save();
    openSheet(false);
  });
}

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
