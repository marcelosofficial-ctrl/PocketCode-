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
  // Your words stay in sight while the AI works on them.
  const asked = project.asked && project.goal?.trim();
  $('asked').replaceChildren(...(asked ? ['You asked for: ', make('b', { textContent: asked })] : ['Say what you want, give it to any AI, paste its answer. It runs right here.']));
  $('answer-in').hidden = !asked;
  $('begin').textContent = asked ? 'Change my words' : 'Ask an AI';
  $('begin').classList.toggle('primary', !asked);
  $('example').hidden = !!asked;
  document.body.classList.toggle('is-empty', !hide); // a class: :has() on the body is slow while typing
};

const wide = matchMedia('(min-width: 900px) and (min-height: 500px)'); // output sits beside the code (style.css)
// The running page takes the whole screen. The project remembers it.
function fullScreen(on) {
  document.body.classList.toggle('full', on);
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
function openSheet(open) {
  if (!open) fullScreen(false);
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
  $('answer').hidden = $('made').hidden = $('facts').hidden = true;
  document.body.classList.remove('running');
  fullScreen(false);
  $('full').hidden = true;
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
  const { id } = project;
  current = PC.run(project.files, startFile(), $('preview'), render, {
    saved: PC.store.saved(id),
    keep: (json) => PC.store.keep(id, json) || say('What your app wants to keep was not saved: this browser has no room left.', true),
  });
  fullScreen(!!project.full && !current.python);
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
wide.addEventListener('change', () => document.body.classList.contains('full') || openSheet(false)); // turning the phone keeps the full screen
addEventListener('keydown', (e) => { if (e.key === 'Escape' && !document.querySelector('dialog[open]')) $('close').click(); });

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
    $('copied').scrollIntoView({ block: 'nearest' });
    return false;
  }
  $('copied').scrollIntoView({ block: 'nearest' });
  return true;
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
$('begin').addEventListener('click', () => $('ask-ai').click());

openProject(project);
PC.pictures.tidy().catch(() => {});
document.fonts?.ready.then(() => select(file)); // the underline is measured, so measure again once fonts are in

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
