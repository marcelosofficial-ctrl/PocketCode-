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

// Replace or remove code, with a way back: an Undo button now, a version in the history later.
// names: files to point out in the tabs.
function replace(why, act, done, names = []) {
  const before = project.files.map((f) => ({ ...f }));
  const shown = file.name;
  PC.history.add(project, why);
  act();
  project.ready = false;
  const ok = save();
  say(ok ? done : $('notice').querySelector('span').textContent, !ok, () => {
    putBack(before, shown);
    if (save()) say('Undone.');
  });
  if (!still.matches) for (const f of project.files) if (names.includes(f.name)) views.get(f).tab.animate([{ backgroundColor: 'rgba(214,255,87,.28)' }, { backgroundColor: 'rgba(214,255,87,0)' }], 600);
}

// Files that exist on both sides stay the same object, so their editors keep their undo history.
function putBack(files, shown) {
  project.files = files.map((v) => Object.assign(project.files.find((f) => f.name === v.name) || {}, v));
  sync(project.files.find((f) => f.name === shown));
}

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
  for (const [id, verb] of [['m-rename', 'Rename '], ['m-clear', 'Clear '], ['m-delete', 'Delete ']]) $(id).querySelector('span').textContent = verb + PC.short(file.name);
  $('m-delete').disabled = project.files.length === 1;
  $('m-clear').hidden = PC.isPicture(file.name);
  $('m-empty').hidden = !PC.store.saved(project.id);
  show('menu');
});
on('m-empty', () => {
  $('menu').close();
  const { id } = project;
  if (current) { // or it would write everything back
    current.stop(true);
    $('stop').click();
  }
  const saved = PC.store.saved(id);
  PC.store.keep(id, '{}');
  say('Emptied what your app had saved. Press Run to start it fresh.', false, () => say(PC.store.keep(id, saved) ? 'Undone.' : 'Could not undo: no room left.'));
});
on('m-example', () => { $('menu').close(); loadExample(); });
// Handoff notes are a plain file, so they travel with the zip, the history and every AI request (report.js).
const NOTES = '# Notes for the next AI\n\n## What this app is\n\n\n## Works\n\n\n## Next\n\n\n## Decided, do not change\n\n';
on('m-notes', () => {
  $('menu').close();
  let notes = project.files.find((f) => f.name.toLowerCase() === 'notes.md');
  if (!notes) project.files.push(notes = { name: 'NOTES.md', text: NOTES });
  sync(notes);
  save();
});
on('m-rename', async () => {
  $('menu').close();
  const name = await ask('Rename ' + file.name, file.name, (n) => PC.badName(n, project.files.filter((f) => f !== file), PC.isPicture(file.name)));
  if (!name) return;
  file.name = name;
  sync(file);
  save();
});
on('m-clear', () => {
  $('menu').close();
  if (!file.text) return;
  replace('Before clearing ' + PC.short(file.name), () => {
    file.text = '';
    sync(file);
  }, 'Cleared ' + PC.short(file.name) + '.');
});
on('m-delete', () => {
  $('menu').close();
  replace('Before deleting ' + PC.short(file.name), () => {
    const at = project.files.indexOf(file);
    project.files.splice(at, 1);
    sync(project.files[Math.max(0, at - 1)]);
  }, 'Deleted ' + PC.short(file.name) + '.');
});

// Projects
const plural = (n, word) => n + ' ' + word + (n === 1 ? '' : 's');
const goodTitle = (n) => (n && n.length <= 60 ? '' : 'Type a name, up to 60 characters.');
on('made', () => {
  const files = current.made.filter((f) => f.text !== null && !PC.badName(f.name));
  const newer = files.find((f) => project.files.find((o) => o.name === f.name)?.text !== current.files.find((o) => o.name === f.name)?.text);
  if (newer) return say('You changed ' + newer.name + ' after this run. Run again, then keep the result.', true);
  const names = new Set(files.map((f) => f.name));
  const size = [...project.files.filter((f) => !names.has(f.name)), ...files].reduce((n, f) => n + f.text.length, 0);
  if (size > PC.LIMIT) return say('These files are too big to keep: a project holds up to 1 million characters.', true);
  replace('Before keeping files a program wrote', () => {
    for (const f of files) {
      const old = project.files.find((o) => o.name === f.name);
      if (old) old.text = f.text;
      else project.files.push({ ...f });
    }
    sync(project.files.find((f) => f.name === files[0].name));
  }, 'Added ' + files.map((f) => f.name).join(', ') + '.', files.map((f) => f.name));
  $('made').hidden = true;
});
const start = (next) => { openProject(next); return save(); };

on('project', () => {
  save(); // so the open project is in the list
  $('project-list').replaceChildren(...PC.store.list().map((p) => {
    const b = make('button', { type: 'button' }, make('b', { textContent: p.name }), make('small', {}, make('i', { textContent: p.files.some((f) => PC.isPython(f.name)) ? 'Python' : 'Web' }), ' / ' + plural(p.files.length, 'file') + ' / ' + new Date(p.updated).toLocaleDateString()));
    if (p.id === project.id) b.setAttribute('aria-current', 'true');
    b.addEventListener('click', () => {
      $('projects').close();
      if (p.id === project.id) return;
      start(p);
      resume();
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
on('p-python', async () => {
  $('projects').close();
  const name = await ask('New Python project', '', goodTitle);
  if (name) start(PC.store.fresh(name, [{ name: 'main.py', text: '' }]));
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
  if (current) current.stop(true);
  PC.store.remove(project.id);
  start(PC.store.list()[0] || PC.store.fresh('My project'));
});

// Hand a file to the user: the share sheet on a phone (Save to Files, AirDrop), otherwise a download.
const fileTitle = () => project.name.replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '') || 'project';
async function handOut(out, done) {
  if (matchMedia('(pointer: coarse)').matches && navigator.canShare?.({ files: [out] })) {
    try { await navigator.share({ files: [out] }); return; } catch (e) { if (e.name === 'AbortError') return; }
  }
  const a = make('a', { href: URL.createObjectURL(out), download: out.name });
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 60000);
  say(done);
}
on('p-save', async () => {
  $('projects').close();
  await loadPictures();
  const name = fileTitle() + '.zip';
  const loss = PC.packLoss(project);
  await handOut(new File([PC.pack(project, PC.store.saved(project.id))], name, { type: 'application/zip' }), 'Saved ' + name + '. ' + loss);
  if (loss) say('Saved ' + name + '. ' + loss, true);
});

// A zip becomes a new project. Loose files and photos join the open one.
on('p-open', () => { $('projects').close(); $('pick').click(); });
on('m-photos', () => { $('menu').close(); $('photos').click(); });
for (const id of ['pick', 'photos']) $(id).addEventListener('change', async () => {
  const picked = [...$(id).files];
  $(id).value = '';
  if (!picked.length) return;
  const into = project;
  const zip = picked.find((f) => /\.zip$/i.test(f.name));
  let got;
  try { got = zip ? await PC.unpack(new Uint8Array(await zip.arrayBuffer())) : await PC.readFiles(picked, project.files); } catch { return say('Could not open ' + (zip || picked[0]).name + '.', true); }
  const left = got.skipped.length ? ' Left out (too big, or not a file PocketCode can use): ' + got.skipped.slice(0, 5).join(', ') + (got.skipped.length > 5 ? ' and ' + (got.skipped.length - 5) + ' more.' : '.') : '';
  if (into !== project) return say('Nothing added: another project was opened meanwhile.', true);
  if (!got.files.length) return say('Nothing to open.' + left, true);
  if (zip) {
    const next = PC.store.fresh(zip.name.replace(/\.zip$/i, '').slice(0, 60) || 'Project', got.files);
    next.open = got.files.find((f) => f.name === 'index.html')?.name;
    if (got.saved) PC.store.keep(next.id, got.saved);
    if (start(next)) say('Opened ' + plural(got.files.length, 'file') + ' as a new project.' + left);
    return;
  }
  const twin = (f) => project.files.find((o) => o.name.toLowerCase() === f.name.toLowerCase());
  const over = got.files.filter((f) => twin(f)?.text).map((f) => twin(f).name);
  replace('Before adding files', () => {
    for (const f of got.files) {
      if (twin(f)) twin(f).text = f.text;
      else project.files.push(f);
    }
    sync(twin(got.files[0]));
  }, 'Added ' + plural(got.files.length, 'file') + (over.length ? ', replacing ' + over.join(', ') : '') + '.' + left, got.files.map((f) => twin(f)?.name || f.name));
});
