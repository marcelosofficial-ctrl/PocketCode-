'use strict';
// UI only: files, editor and output. Dialogs live in panels.js, storage in store.js.
// Sandbox and message rules live in runner.js. Never use innerHTML or eval here.
const EXAMPLE = {
  'index.html': '<h1>Pocket counter</h1>\n<p>Taps: <b id="count">0</b></p>\n<button id="tap">Tap me</button>\n',
  'style.css': 'body {\n  font-family: system-ui, sans-serif;\n  padding: 24px;\n}\n\nbutton {\n  font-size: 17px;\n  padding: 10px 18px;\n}\n',
  'script.js': "// Runs after the HTML above\nlet taps = 0;\n\ndocument.querySelector('#tap').onclick = () => {\n  taps += 1;\n  document.querySelector('#count').textContent = taps;\n  console.log(`tapped ${taps}`);\n};\n\nconsole.log('ready');\n",
};
let current = null; // the last run
let project = PC.store.first();
let file = null; // the file on screen
const views = new Map(); // file -> { tab, pane, area }

// undo: what the Undo button does. The notice goes with the next edit or run, so Undo never drops newer typing.
let undo = null;
function say(text, bad, back) {
  undo = back;
  $('undo').hidden = !back;
  $('notice').querySelector('span').textContent = text;
  $('notice').classList.toggle('bad', !!bad);
  $('notice').hidden = !text;
}

$('undo').addEventListener('click', () => undo());

function save() {
  project.open = file.name;
  project.updated = Date.now();
  const ok = PC.store.save(project);
  say(ok ? '' : 'Not saved: this browser has no room left. Save a zip, then delete an old project.', true);
  return ok;
}

const isEmpty = () => project.files.every((f) => !f.text);
const showEmpty = () => {
  const hide = !isEmpty() || document.activeElement === views.get(file)?.area;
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

function select(next) {
  file = next;
  for (const [f, v] of views) {
    v.tab.setAttribute('aria-selected', String(f === file));
    v.tab.tabIndex = f === file ? 0 : -1;
    v.pane.hidden = f !== file;
  }
  const { tab, area } = views.get(file);
  $('tabs').style.setProperty('--x', tab.offsetLeft + 'px');
  $('tabs').style.setProperty('--n', tab.offsetWidth - 24); // 24 = the tab's side padding
  $('tabs').scrollLeft = tab.offsetLeft - ($('tabs').clientWidth - tab.offsetWidth) / 2;
  openSheet(false);
  if (area) PC.keys($('keys'), PC.lang(file.name), () => area);
  showEmpty();
}

let count = 0;
const make = (tag, props = {}, ...children) => {
  const el = Object.assign(document.createElement(tag), props);
  el.append(...children);
  return el;
};

// One tab and one editor for a file. Each keeps its own undo history and scroll position.
function view(f) {
  const id = 'file-' + (count += 1);
  const tab = make('button', { type: 'button' });
  tab.setAttribute('role', 'tab');
  tab.setAttribute('aria-controls', id);
  // A tapped file slides in from its side; arrow keys and error jumps stay instant.
  tab.addEventListener('click', () => {
    const { pane } = views.get(f);
    const step = Math.sign(project.files.indexOf(f) - project.files.indexOf(file));
    select(f);
    if (step && !still.matches) pane.animate([{ opacity: 0, transform: `translateX(${step * 12}px)` }, { opacity: 1, transform: 'none' }],
      { duration: 200, easing: 'cubic-bezier(.23,1,.32,1)' });
  });
  if (PC.isPicture(f.name)) {
    const pane = make('div', { className: 'code picture', id }, make('img', { alt: '' }), make('p'));
    pane.setAttribute('role', 'tabpanel');
    return { tab, pane };
  }
  const area = make('textarea', { wrap: 'off', spellcheck: false, autocapitalize: 'off', autocomplete: 'off' });
  area.setAttribute('autocorrect', 'off');
  const gutter = make('pre', { className: 'gutter' });
  const colours = make('pre', { className: 'hl' });
  for (const el of [gutter, colours]) el.setAttribute('aria-hidden', 'true');
  const pane = make('div', { className: 'code', id }, make('div', { className: 'lines' }, gutter, make('div', { className: 'layers' }, colours, area)));
  pane.setAttribute('role', 'tabpanel');
  PC.typing(area);
  area.addEventListener('input', () => { f.text = area.value; PC.paint(area); save(); });
  area.addEventListener('focus', () => { $('keys').hidden = false; showEmpty(); });
  area.addEventListener('blur', () => { $('keys').hidden = true; showEmpty(); });
  return { tab, pane, area };
}

function showPicture(f, pane) {
  const [img, about] = pane.children;
  const picture = PC.pictures.get(f.text);
  about.textContent = PC.pictures.about(f.text) + (picture ? '. Use it in your code as ' + f.name : '. This browser no longer has it. Add it again.');
  if (img.dataset.shows === f.text || !picture) return;
  img.dataset.shows = f.text;
  img.alt = f.name;
  URL.revokeObjectURL(img.src);
  img.src = URL.createObjectURL(new Blob([picture.bytes], { type: picture.type }));
}

// Bring the tabs and editors in line with the project, then show one file. Untouched files keep their undo history.
function sync(next) {
  for (const [f, v] of views) {
    if (project.files.includes(f)) continue;
    v.tab.remove();
    v.pane.remove();
    views.delete(f);
  }
  for (const f of project.files) {
    if (!views.has(f)) views.set(f, view(f));
    const { tab, pane, area } = views.get(f);
    if (area && area.value !== f.text) area.value = f.text;
    tab.textContent = PC.short(f.name);
    tab.setAttribute('aria-label', f.name);
    pane.dataset.file = f.name;
    pane.setAttribute('aria-label', f.name);
    $('tabs').append(tab);
    $('panes').append(pane);
    if (!area) { showPicture(f, pane); continue; }
    area.dataset.lang = PC.lang(f.name);
    area.setAttribute('aria-label', f.name);
    PC.paint(area);
  }
  $('project').querySelector('span').textContent = project.name;
  $('project').setAttribute('aria-label', project.name + ', projects');
  select(project.files.includes(next) ? next : project.files[0]);
}

// Pictures come from the browser's database, a moment after the rest.
async function loadPictures() {
  const { files } = project;
  if (PC.pictures.ready(files)) return;
  await PC.pictures.load(files);
  if (files === project.files) for (const [f, { pane, area }] of views) if (!area) showPicture(f, pane);
}

function openProject(next) {
  if (current) current.stop();
  current = null;
  $('preview').replaceChildren();
  $('output').replaceChildren();
  $('status').textContent = 'Not run yet.';
  delete $('status').dataset.state;
  $('badge').hidden = true;
  $('stop').disabled = $('copy').disabled = $('fix').disabled = $('share').disabled = true;
  $('report').hidden = true;
  $('copied').textContent = '';
  $('answer').hidden = $('made').hidden = true;
  $('preview').classList.remove('off');
  project = next;
  say(''); // an Undo belongs to the project it came from
  sync(project.files.find((f) => f.name === project.open) || project.files.find((f) => f.text));
  loadPictures();
}

// The same project open in another tab: take over what was just saved there.
addEventListener('storage', (e) => {
  const next = e.key === PC.store.key(project.id) && e.newValue && PC.store.load(project.id);
  if (!next) return;
  const name = file.name;
  project = next;
  say('');
  sync(project.files.find((f) => f.name === name));
  loadPictures();
});

$('tabs').addEventListener('keydown', (e) => {
  const step = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
  if (!step) return;
  const all = project.files;
  select(all[(all.indexOf(file) + step + all.length) % all.length]);
  views.get(file).tab.focus();
});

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

$('answer').addEventListener('submit', (e) => {
  e.preventDefault();
  current.answer($('answer-text').value);
});

// The open page or script runs, except that main.py speaks for every Python file. Otherwise index.html, or what there is.
function startFile() {
  const all = project.files.filter((f) => f.text && (PC.isPage(f.name) || PC.isPython(f.name)));
  const named = (name) => all.find((f) => f.name === name);
  if (PC.isPython(file.name) && named('main.py')) return named('main.py');
  return all.find((f) => f === file) || named('index.html') || named('main.py') || all[0] || project.files.find((f) => PC.isPage(f.name));
}

$('run').addEventListener('click', async () => {
  save(); // before running: pasted code may freeze the page
  if (!PC.pictures.ready(project.files)) await loadPictures();
  if (current) current.stop();
  $('report').hidden = true;
  $('copied').textContent = '';
  openSheet(true); // before the frame exists, so pasted code measures a real size
  $('answer').hidden = true;
  current = PC.run(project.files, startFile(), $('preview'), render);
  $('preview').classList.toggle('off', current.python); // Python has no page to look at
  current.version = PC.history.add(project, 'Run');
  $('stop').disabled = false;
  $('copy').disabled = $('fix').disabled = $('share').disabled = false;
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
addEventListener('keydown', (e) => { if (e.key === 'Escape' && !document.querySelector('dialog[open]')) openSheet(false); });

async function copy(text, done) {
  const out = $('report');
  out.value = text;
  out.hidden = false;
  try {
    await navigator.clipboard.writeText(text);
    $('copied').textContent = done;
    if (!still.matches) $('copied').animate([{ opacity: 0, transform: 'translateY(4px)' }, { opacity: 1, transform: 'none' }], { duration: 180, easing: 'cubic-bezier(.23,1,.32,1)' });
  } catch {
    out.focus();
    out.select();
    $('copied').textContent = 'Could not copy automatically. The text is selected: copy it by hand.';
  }
  $('copied').scrollIntoView({ block: 'nearest' });
}
// Everything copied here is meant for an AI, so ask before a key goes along.
function loadExample() {
  const files = Object.entries(EXAMPLE).map(([name, text]) => ({ name, text }));
  if (isEmpty()) project.files = files; // nothing to lose
  else openProject(PC.store.fresh('Pocket counter', files));
  sync(files[2]);
  save();
}
$('example').addEventListener('click', loadExample);

openProject(project);
PC.pictures.tidy().catch(() => {});
document.fonts?.ready.then(() => select(file)); // the underline is measured, so measure again once fonts are in

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
