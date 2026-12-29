'use strict';
// Dialogs: menu, projects, names. Uses project, file, views, sync, save, say and openProject from app.js,
// which loads after this file, so nothing here may touch them before a tap.
const $ = (id) => document.getElementById(id);
const show = (id) => $(id).showModal();
const on = (id, action) => $(id).addEventListener('click', action);
for (const d of document.querySelectorAll('dialog')) d.addEventListener('click', (e) => { if (e.target === d) d.close(); }); // backdrop

// Ask for a name. check(value) returns why it cannot be used, or ''. Resolves to the name, or null if cancelled.
function ask(title, value, check) {
  const box = $('ask');
  const input = $('ask-text');
  $('ask-title').textContent = title;
  $('ask-error').textContent = '';
  input.value = value;
  box.showModal();
  input.focus();
  input.setSelectionRange(0, value.includes('.') ? value.lastIndexOf('.') : value.length);
  return new Promise((done) => {
    let answer = null;
    box.querySelector('form').onsubmit = (e) => {
      const name = input.value.trim();
      const why = check(name);
      $('ask-error').textContent = why;
      if (why) e.preventDefault();
      else answer = name;
    };
    box.addEventListener('close', () => done(answer), { once: true });
  });
}
on('ask-no', () => $('ask').close());

// Files
on('add', async () => {
  const name = await ask('New file', '', (n) => PC.badName(n, project.files));
  if (!name) return;
  const made = { name, text: '' };
  project.files.push(made);
  sync(made);
  save();
  views.get(made).area.focus();
});

on('more', () => {
  for (const [id, verb] of [['m-rename', 'Rename '], ['m-clear', 'Clear '], ['m-delete', 'Delete ']]) $(id).querySelector('span').textContent = verb + file.name;
  $('m-delete').disabled = project.files.length === 1;
  show('menu');
});
on('m-example', () => { $('menu').close(); loadExample(); });
on('m-rename', async () => {
  $('menu').close();
  const name = await ask('Rename ' + file.name, file.name, (n) => PC.badName(n, project.files.filter((f) => f !== file)));
  if (!name) return;
  file.name = name;
  sync(file);
  save();
});
on('m-clear', () => {
  $('menu').close();
  if (!file.text || !confirm('Delete the code in ' + file.name + '?')) return;
  PC.history.add(project, 'Before clearing ' + file.name);
  file.text = '';
  sync(file);
  save();
});
on('m-delete', () => {
  $('menu').close();
  if (file.text && !confirm('Delete ' + file.name + '?')) return;
  PC.history.add(project, 'Before deleting ' + file.name);
  const at = project.files.indexOf(file);
  project.files.splice(at, 1);
  sync(project.files[Math.max(0, at - 1)]);
  save();
});

// Projects
const plural = (n, word) => n + ' ' + word + (n === 1 ? '' : 's');
const goodTitle = (n) => (n && n.length <= 60 ? '' : 'Type a name, up to 60 characters.');
const start = (next) => { openProject(next); return save(); };

on('project', () => {
  save(); // so the open project is in the list
  $('project-list').replaceChildren(...PC.store.list().map((p) => {
    const b = make('button', { type: 'button' }, make('b', { textContent: p.name }), make('small', { textContent: plural(p.files.length, 'file') + ', ' + new Date(p.updated).toLocaleDateString() }));
    if (p.id === project.id) b.setAttribute('aria-current', 'true');
    b.addEventListener('click', () => {
      $('projects').close();
      if (p.id !== project.id) start(p);
    });
    return make('li', {}, b);
  }));
  show('projects');
});
on('p-new', async () => {
  $('projects').close();
  const name = await ask('New project', '', goodTitle);
  if (name) start(PC.store.fresh(name));
});
on('p-rename', async () => {
  $('projects').close();
  const name = await ask('Rename this project', project.name, goodTitle);
  if (!name) return;
  project.name = name;
  sync(file);
  save();
});
on('p-delete', () => {
  $('projects').close();
  if (!confirm('Delete the project "' + project.name + '" with its files and history from this device? This cannot be undone.')) return;
  PC.store.remove(project.id);
  start(PC.store.list()[0] || PC.store.fresh('My project'));
});

// Save as zip: the share sheet on a phone (Save to Files, AirDrop), otherwise a download.
on('p-save', async () => {
  $('projects').close();
  const name = (project.name.replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '') || 'project') + '.zip';
  const zip = new File([PC.pack(project)], name, { type: 'application/zip' });
  if (matchMedia('(pointer: coarse)').matches && navigator.canShare?.({ files: [zip] })) {
    try { return void await navigator.share({ files: [zip] }); } catch (e) { if (e.name === 'AbortError') return; }
  }
  const a = make('a', { href: URL.createObjectURL(zip), download: name });
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 60000);
  say('Saved ' + name + '.');
});

// A zip becomes a new project. Loose files join the open one.
on('p-open', () => { $('projects').close(); $('pick').click(); });
$('pick').addEventListener('change', async () => {
  const picked = [...$('pick').files];
  $('pick').value = '';
  const zip = picked.find((f) => /\.zip$/i.test(f.name));
  let got;
  try { got = zip ? PC.unpack(new Uint8Array(await zip.arrayBuffer())) : await PC.readFiles(picked); } catch { return say('Could not open ' + (zip || picked[0]).name + '.', true); }
  const left = got.skipped.length ? ' Left out (not text, too big or a name PocketCode cannot use): ' + got.skipped.slice(0, 5).join(', ') + (got.skipped.length > 5 ? ' and ' + (got.skipped.length - 5) + ' more.' : '.') : '';
  if (!got.files.length) return say('Nothing to open.' + left, true);
  if (zip) {
    const next = PC.store.fresh(zip.name.replace(/\.zip$/i, '').slice(0, 60) || 'Project', got.files);
    next.open = got.files.find((f) => f.name === 'index.html')?.name;
    if (start(next)) say('Opened ' + plural(got.files.length, 'file') + ' as a new project.' + left);
    return;
  }
  const twin = (f) => project.files.find((o) => o.name.toLowerCase() === f.name.toLowerCase());
  const over = got.files.filter((f) => twin(f)?.text);
  if (over.length && !confirm('Replace ' + over.map((f) => f.name).join(', ') + '?')) return;
  PC.history.add(project, 'Before adding files');
  for (const f of got.files) {
    if (twin(f)) twin(f).text = f.text;
    else project.files.push(f);
  }
  sync(twin(got.files[0]));
  if (save()) say('Added ' + plural(got.files.length, 'file') + '.' + left);
});

// One changed file: lines added and removed, and the changes themselves when opened.
function changes(before, after) {
  const lines = PC.diff(before, after);
  const total = (op) => lines.filter(([o]) => o === op).length;
  const box = make('details', {}, make('summary', {}, make('i', { textContent: '+' + total('+') }), make('i', { textContent: '-' + total('-') }), 'lines'));
  box.addEventListener('toggle', () => {
    if (box.querySelector('pre')) return;
    const near = lines.map((_, i) => lines.slice(Math.max(0, i - 2), i + 3).some(([op]) => op !== ' '));
    const out = make('pre');
    lines.forEach(([op, text], i) => {
      if (near[i]) out.append(make('span', { className: { '+': 'add', '-': 'del' }[op] || '', textContent: op + ' ' + text }));
      else if (near[i - 1] || !i) out.append(make('span', { className: 'skip', textContent: '  ...' }));
    });
    box.append(out);
  });
  return box;
}

// Paste an AI reply
let found = [];
const textOf = (name) => project.files.find((f) => f.name === name)?.text;
const chosen = () => found.filter((f) => f.use);

function countChosen() {
  $('paste-ok').disabled = !chosen().length;
  $('paste-ok').textContent = chosen().length ? 'Use ' + plural(chosen().length, 'file') : 'Use';
}

// A file can come from one block only, so ticking one unticks its twins.
function use(item, yes) {
  if (yes) for (const f of found) if (f.name === item.name) f.use = false;
  item.use = yes;
}

function listFound() {
  $('paste-list').replaceChildren(...found.map((item) => {
    const old = textOf(item.name);
    const tick = make('input', { type: 'checkbox', className: 'tick', checked: item.use, disabled: !item.name });
    tick.setAttribute('aria-label', 'Use ' + (item.name || 'this block'));
    tick.addEventListener('change', () => { use(item, tick.checked); listFound(); });
    const name = make('button', { type: 'button' }, make('b', { textContent: item.name || 'Choose a file name' }), make('small', { textContent: !item.name ? '' : old === undefined ? 'new' : old === item.text ? 'same' : 'replace' }));
    name.addEventListener('click', async () => {
      const to = await ask('Put this in which file?', item.name, (n) => PC.badName(n));
      if (!to) return;
      item.name = project.files.find((f) => f.name.toLowerCase() === to.toLowerCase())?.name || to;
      use(item, true);
      listFound();
    });
    const li = make('li', {}, make('div', { className: 'row' }, tick, name));
    const doubt = item.name && PC.doubt(item.name, item.text, project.files, item.open);
    if (doubt) li.append(make('p', { className: 'doubt', textContent: doubt }));
    if (old !== item.text) li.append(changes(old || '', item.text));
    return li;
  }));
  countChosen();
}

function readPasted() {
  const reply = $('paste-text').value;
  const { items, other } = PC.readReply(reply, project.files, file.name);
  found = items;
  // Ticked at first: named, whole and different. Of two blocks for one file, the longer.
  for (const item of [...found].sort((a, b) => a.text.length - b.text.length)) {
    use(item, !!item.name && item.text !== textOf(item.name) && !PC.doubt(item.name, item.text, project.files, item.open));
  }
  $('paste-info').textContent = !reply.trim() ? '' : (found.length ? 'Found ' + plural(found.length, 'file') + '. Tap a name to change where it goes.'
    : 'No files found. Use the copy button of the AI app, so that the code blocks come along.') + (other ? ' Skipped ' + plural(other, 'block') + ' that is not a file for this project.' : '');
  listFound();
}

on('paste-open', () => {
  $('paste-text').value = '';
  readPasted();
  show('paste');
});
$('paste-text').addEventListener('input', readPasted);
on('paste-clip', async () => {
  try {
    $('paste-text').value = await navigator.clipboard.readText();
    readPasted();
  } catch {
    $('paste-text').focus();
    $('paste-info').textContent = 'The browser did not allow it. Press and hold in the box, then choose Paste.';
  }
});
on('paste-no', () => $('paste').close());
on('paste-ok', () => {
  const items = chosen();
  PC.history.add(project, 'Before an AI reply');
  for (const { name, text } of items) {
    const old = project.files.find((f) => f.name === name);
    if (old) old.text = text;
    else project.files.push({ name, text });
  }
  $('paste').close();
  sync(project.files.find((f) => f.name === items[0].name));
  if (save()) say('Changed ' + items.map((f) => f.name).join(', ') + '. Press Run to try it. History can undo it.');
});

// History: open a version to see what going back would change.
function goBack(version) {
  PC.history.add(project, 'Before going back');
  // Files that exist on both sides stay the same object, so their editors keep their undo history.
  project.files = version.files.map((v) => Object.assign(project.files.find((f) => f.name === v.name) || {}, v));
  $('history').close();
  sync(project.files.find((f) => f.name === file.name));
  if (save()) say('Went back to ' + when(version.at) + '. History also has the version you left.');
}

const when = (at) => {
  const d = new Date(at);
  const time = d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return d.toDateString() === new Date().toDateString() ? time : d.toLocaleDateString([], { month: 'short', day: 'numeric' }) + ', ' + time;
};

function versionRow(v) {
  const [word, look] = { FAIL: ['errors', 'fail'], 'NO ERRORS OBSERVED': ['no errors', 'clean'], INCOMPLETE: ['stopped early', ''] }[v.result] || ['', ''];
  const box = make('details', {}, make('summary', {}, make('b', { textContent: v.why }), make('small', { className: look, textContent: word }), make('small', { textContent: when(v.at) })));
  box.addEventListener('toggle', () => {
    if (!box.open || box.childElementCount > 1) return;
    const names = [...new Set([...v.files, ...project.files].map((f) => f.name))];
    for (const name of names) {
      const then = v.files.find((f) => f.name === name)?.text;
      const now = textOf(name);
      if (then === now) continue;
      const part = changes(now || '', then || '');
      part.querySelector('summary').prepend(make('b', { textContent: name + (then === undefined ? ' (goes away)' : now === undefined ? ' (comes back)' : '') }));
      box.append(part);
    }
    if (box.childElementCount === 1) return void box.append(make('p', { className: 'doubt', textContent: 'The same as your files now.' }));
    const back = make('button', { type: 'button', className: 'back', textContent: 'Go back to this version' });
    back.addEventListener('click', () => goBack(v));
    box.append(back);
  });
  return make('li', {}, box);
}

on('m-history', () => {
  $('menu').close();
  const list = PC.history.list(project.id).reverse();
  $('history-info').textContent = list.length ? 'Open one to see what would change.' : 'Nothing here yet. A version is kept each time you press Run, and before anything is replaced.';
  $('history-list').replaceChildren(...list.map(versionRow));
  show('history');
});
