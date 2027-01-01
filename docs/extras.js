'use strict';
// Find in files, the app as one web page, coming back to an app, files an app makes. Helpers come from panels.js and app.js.

const MAX_HITS = 100;
function listHits() {
  const wanted = $('find-text').value.toLowerCase();
  const hits = [];
  if (wanted) {
    for (const f of project.files) {
      if (PC.isPicture(f.name)) continue;
      f.text.split('\n').forEach((text, i) => {
        const at = text.toLowerCase().indexOf(wanted);
        if (at >= 0) hits.push({ f, line: i + 1, text: text.slice(Math.max(0, at - 24), at + 120).trim() });
      });
    }
  }
  $('find-info').textContent = !wanted ? 'Searches every file of this project.'
    : !hits.length ? 'Nothing found.' : plural(hits.length, 'line') + (hits.length > MAX_HITS ? ', showing the first ' + MAX_HITS : '');
  $('find-list').replaceChildren(...hits.slice(0, MAX_HITS).map(({ f, line, text }) => {
    const b = make('button', { type: 'button' }, make('small', { textContent: PC.short(f.name) + ' line ' + line }), make('span', { textContent: text }));
    b.addEventListener('click', () => { $('find').close(); jump(f, line); });
    return make('li', {}, b);
  }));
}
on('m-find', () => {
  $('menu').close();
  show('find');
  $('find-text').select();
  listHits();
});
$('find-text').addEventListener('input', listHits);

// Everything in one .html file that opens in any browser. It leaves the sandbox, so only for code the user means to use.
on('p-page', async () => {
  $('projects').close();
  await loadPictures();
  const pages = project.files.filter((f) => PC.isPage(f.name));
  const page = pages.find((f) => f === file) || pages.find((f) => f.name === 'index.html') || pages[0];
  if (!page) return say('This project has no web page to save.', true);
  if (!mayShare(project.files)) return;
  const { doc, notes, errors = [] } = await PC.linkAll(project.files, page).catch((e) => ({ notes: [e.message] }));
  if (!doc) return say('The libraries could not be loaded: ' + notes[0] + '.', true);
  await handOut(new File([doc], fileTitle() + '.html', { type: 'text/html' }), errors[0] || notes[0] ? 'Saved, but: ' + (errors[0] || notes[0]) : 'Saved as one web page. It opens in any browser.');
});

// Coming back: an app that ran well opens as an app, not as code. ready is false from the start of each run until the app
// has lasted a while, so one that freezes or crashes the browser opens as code next time.
let resuming = false;
function settle(run) {
  const own = project;
  setTimeout(() => {
    if (project !== own || current !== run || run.stopped || run.python || $('status').dataset.state !== 'clean') return;
    if (!run.files.every((f) => textOf(f.name) === f.text)) return; // edited meanwhile
    own.ready = true;
    PC.store.save(own);
  }, 2000);
}
function resume() {
  if (!project.ready || project.asked) return; // asked: you came back to paste the answer
  resuming = true;
  $('run').click();
}

// A file the app made ("Export"). The sandbox cannot save it, so the user does. Name and bytes are hostile.
let gift = null;
function give(name, type, bytes) {
  if ($('give').open) return;
  name = name.replace(/[\\/:*?"<>|\p{C}]/gu, '_').slice(-100) || 'file';
  gift = new File([bytes], name, { type: /^[\w.+-]+\/[\w.+-]+$/.test(type) ? type : '' });
  $('give-name').textContent = name + ', ' + (bytes.byteLength < 1000 ? bytes.byteLength + ' bytes' : Math.round(bytes.byteLength / 1000) + ' KB');
  show('give');
}
on('give-no', () => $('give').close());
on('give-ok', () => { $('give').close(); handOut(gift, 'Saved ' + gift.name + '.'); });

// iPhones clear a site after 7 days without a visit, but not an app on the Home Screen. Only their browsers know "standalone".
const SEEN = 'pocketcode:safe-seen';
function keepSafe() {
  const saved = !!PC.store.saved(project.id);
  if (saved) navigator.storage?.persist?.().catch(() => {}); // other browsers: ask not to clean up
  $('safe').hidden = !saved || navigator.standalone !== false || !!localStorage.getItem(SEEN);
}
on('safe-zip', () => $('p-save').click());
on('safe-ok', () => { $('safe').hidden = true; try { localStorage.setItem(SEEN, '1'); } catch { /* full: it asks again */ } });

// The answer held only a part of a file (parts in changes.js).
on('paste-whole', async () => {
  const files = project.files.filter((f) => parts().some((p) => p.name === f.name));
  if (!mayShare(files)) return;
  const done = await navigator.clipboard.writeText(PC.askWhole(files)).then(() => true, () => false);
  if (done) {
    project.asked = true; // the phone may reload this page while you are away
    PC.store.save(project);
    $('paste-text').value = '';
    readPasted();
  }
  $('paste-info').textContent = done ? 'Copied. Paste it in the same AI chat and send it. Then paste the new answer here.' : 'The browser did not allow copying. Ask your AI: give me the complete file, with your change in it.';
});

resume();
