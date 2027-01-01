'use strict';
// Dialogs that show changes before making them: paste an AI reply, history. Helpers come from panels.js and app.js.

// One changed file: lines added and removed, and the changes themselves when opened.
function changes(before, after, name) {
  if (PC.isPicture(name)) return make('p', { className: 'doubt' }, name + ': ' + (after ? PC.pictures.about(after) : 'goes away'));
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
let touched = false; // the user changed a name or a tick
const textOf = (name) => project.files.find((f) => f.name === name)?.text;
const chosen = () => found.filter((f) => f.use);

function countChosen() {
  // Only grey when there is nothing to use: a button that will not say why helps nobody.
  $('paste-ok').disabled = !found.length;
  $('paste-ok').textContent = chosen().length ? 'Use ' + plural(chosen().length, 'file') + ' and run' : found.length ? 'Use anyway' : 'Use';
}

// A file can come from one block only, so ticking one unticks its twins.
function use(item, yes) {
  if (yes) for (const f of found) if (f.name === item.name) f.use = false;
  item.use = yes;
}
// Two files whose names differ only in capitals are one file.
const rename = (item, to) => { item.name = project.files.find((f) => f.name.toLowerCase() === to.toLowerCase())?.name || to; };

function listFound() {
  $('paste-list').replaceChildren(...found.map((item) => {
    const old = textOf(item.name);
    const tick = make('input', { type: 'checkbox', name: 'use', className: 'tick', checked: item.use, disabled: !item.name });
    tick.setAttribute('aria-label', 'Use ' + (item.name || 'this block'));
    tick.addEventListener('change', () => { touched = true; use(item, tick.checked); listFound(); });
    const name = make('button', { type: 'button' }, make('b', { textContent: item.name ? PC.short(item.name) : 'Choose a file name' }), make('small', { textContent: !item.name ? '' : old === undefined ? 'new' : old === item.text ? 'same' : item.added === item.name ? 'add' : 'replace' }));
    name.addEventListener('click', async () => {
      const to = await ask('Put this in which file?', item.name, (n) => PC.badName(n));
      if (!to) return;
      touched = true;
      rename(item, to);
      use(item, true);
      listFound();
    });
    const li = make('li', {}, make('div', { className: 'row' }, tick, name));
    const doubt = item.name && PC.doubt(item.name, item.text, project.files, item.open);
    if (doubt) li.append(make('p', { className: 'doubt', textContent: doubt }));
    else if (item.added === item.name) li.append(make('p', { className: 'fine', textContent: 'Only a few rules, so they go at the end. Nothing is removed.' }));
    if (old !== item.text) li.append(changes(old || '', item.text, item.name));
    return li;
  }));
  $('paste-whole').hidden = !parts().length;
  countChosen();
}
// Files the AI gave only in part, of those it can know.
const parts = () => found.filter((f) => textOf(f.name) && PC.isPart(f.name, f.text, project.files, f.open));

const OURS = 'How to answer:\n- Give the complete content'; // the request itself, copied by PocketCode
function readPasted() {
  let reply = $('paste-text').value;
  if (reply.includes(OURS) && reply.includes(PC.END)) reply = reply.slice(reply.lastIndexOf(PC.END) + PC.END.length).trim() || OURS; // copied together with the request
  const mine = reply.includes(OURS);
  touched = false;
  const { items, other } = mine ? { items: [], other: 0 } : PC.readReply(reply, project.files, file.name);
  found = items;
  // A new page comes with new styles. Without one, a few rules are an addition.
  if (!found.some((f) => PC.isPage(f.name))) for (const item of found) {
    const all = PC.addCss(item.name, item.text, project.files, item.open);
    if (all) Object.assign(item, { text: all, added: item.name });
  }
  // Ticked at first: named, whole and different. Of two blocks for one file, the longer.
  for (const item of [...found].sort((a, b) => a.text.length - b.text.length)) {
    use(item, !!item.name && item.text !== textOf(item.name) && (!textOf(item.name)?.trim() || !PC.doubt(item.name, item.text, project.files, item.open))); // nothing to lose in a new file
  }
  $('paste-info').classList.toggle('doubt', !!reply.trim() && !found.length);
  $('paste-info').textContent = !reply.trim() ? '' : mine ? 'This is your request, not the answer. Paste it into your AI first, then copy what it writes back.' : (found.length ? 'Found ' + plural(found.length, 'file') + '. Tap a name to change where it goes.'
    : 'There is no code in this text. Copy the whole answer with the copy button under it, or copy only the code.') + (other ? ' Skipped ' + plural(other, 'block') + ' that is not a file for this project.' : '');
  listFound();
}

async function readClipboard(asked) {
  try {
    const text = await navigator.clipboard.readText();
    if (!asked && ($('paste-text').value || !$('paste').open)) return;
    $('paste-text').value = text;
    readPasted();
  } catch {
    if (!asked) return;
    $('paste-text').focus();
    $('paste-info').textContent = 'The browser did not allow it. Press and hold in the box, then choose Paste.';
  }
}
on('paste-open', () => {
  $('paste-text').value = '';
  readPasted();
  show('paste');
  if (!globalThis.Sucrase) PC.jsxTool().then(() => touched || readPasted(), () => {}); // to read JSX that comes without a name
  readClipboard(false); // iPhones first ask with a small "Paste" button
});
$('paste-text').addEventListener('input', readPasted);
on('paste-clip', () => readClipboard(true));
on('paste-no', () => $('paste').close());
on('paste-ok', async () => {
  let items = chosen();
  if (!items.length) { // the longest block for each name
    const all = [...found].sort((a, b) => a.text.length - b.text.length);
    for (const item of all) {
      if (item.name) continue;
      const to = await ask('Which file is this? For example index.html or main.py', '', (n) => PC.badName(n));
      if (!to || !$('paste').open) return;
      touched = true;
      rename(item, to);
      listFound();
    }
    items = [...new Map(all.map((f) => [f.name, f])).values()];
  }
  if (!items.length || !$('paste').open) return;
  const names = items.map((f) => f.name);
  const news = items.filter((f) => f.text !== textOf(f.name)).map((f) => f.name);
  const { asked } = project;
  $('paste').close();
  project.asked = false;
  project.tried = project.sentError; // if it comes back, the answer did not help
  replace('Before an AI reply', () => {
    for (const { name, text } of items) {
      const old = project.files.find((f) => f.name === name);
      if (old) old.text = text;
      else project.files.push({ name, text });
    }
    sync(project.files.find((f) => f.name === names[0]));
  }, news.length ? 'Changed ' + news.join(', ') + '.' : 'Nothing new: your files were already like this.', news);
  const [text, bad, back] = [$('notice').querySelector('span').textContent, $('notice').classList.contains('bad'), undo];
  $('run').click();
  fullScreen(false); // what changed, and the way back, stay in sight
  say(text, bad, () => { project.asked = asked; back(); }); // running clears the notice, and with it the way back
  $('run').style.pointerEvents = 'none'; // Run lies where this button was: a double tap must not run again
  setTimeout(() => { $('run').style.pointerEvents = ''; }, 600);
});

// History: open a version to see what going back would change.
function goBack(version) {
  $('history').close();
  replace('Before going back', () => { putBack(version.files, file.name); loadPictures(); }, 'Went back to ' + when(version.at) + '.', version.files.filter((v) => v.text !== textOf(v.name)).map((v) => v.name));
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
      const part = changes(now || '', then || '', name);
      part.querySelector('summary')?.prepend(make('b', { textContent: name + (then === undefined ? ' (goes away)' : now === undefined ? ' (comes back)' : '') }));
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

