'use strict';
// Find in files, and the app as one web page. Helpers come from panels.js and app.js.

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
  const page = startFile();
  if (!page || PC.isPython(page.name)) return say('This project has no web page to save.', true);
  const { doc, notes } = PC.link(project.files, page);
  await handOut(new File([doc], fileTitle() + '.html', { type: 'text/html' }), notes[0] ? 'Saved, but: ' + notes[0] : 'Saved as one web page. It opens in any browser.');
});
