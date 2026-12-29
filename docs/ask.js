'use strict';
// Everything that leaves for an AI: the request with the user's own words, the quick one after a run, and the report.
const agent = () => navigator.userAgent;
function mayShare(files) {
  const name = PC.secretIn(files);
  return !name || confirm(name + ' seems to hold a secret key. Anyone who gets the text can use it. Go on?');
}
const shareText = (text, then) => navigator.share({ text }).then(then, () => {}); // closing the share sheet is not an error

// After a run
const quick = () => PC.packet(current.files, current, agent());
$('copy').addEventListener('click', () => ($('include').checked && !mayShare(current.files)) || copy(PC.report(current, agent(), $('include').checked), 'Report copied.'));
// After an error one tap makes the request. Without one, the user says what should change.
$('fix').addEventListener('click', async () => {
  if ($('fix').dataset.repair !== 'true') return $('ask-ai').click();
  if (!mayShare(current.files)) return;
  const wrong = [...current.errors, ...current.loops].join('\n');
  const again = wrong && project.tried === wrong;
  if (!await copy(PC.packet(current.files, current, agent(), again ? 'Fix the error below. Your last answer did not help, it still fails in the same way. Look for another cause.' : ''), 'Copied with all your files.')) return;
  $('report').hidden = true;
  project.sentError = wrong;
  sent();
});
// The request is on the clipboard: what comes next.
function sent() {
  project.asked = true;
  PC.store.save(project);
  showEmpty();
  show('sent');
}
on('sent-no', () => $('sent').close());
for (const id of ['sent-ok', 'answer-in']) on(id, () => { $('sent').close(); $('paste-open').click(); });
$('share').hidden = $('request-share').hidden = !navigator.share;
$('share').addEventListener('click', () => mayShare(current.files) && shareText(quick()));

// Ask an AI, at any time
const IDEAS = ['Fix what is wrong.', 'Make it look much better.', 'Explain it to me in simple words. Do not change anything.'];
// The last run counts only while the files are still the ones that ran.
const fresh = () => (current && JSON.stringify(current.files) === JSON.stringify(project.files) ? current : null);
const request = () => PC.packet(project.files, fresh(), agent(), $('request-text').value.trim());

let byHand = false; // the box holds the whole request instead of the user's words
function countRequest() {
  const n = project.files.filter((f) => f.text && !PC.isPicture(f.name)).length;
  $('request-info').textContent = 'Adds ' + (n ? 'your ' + plural(n, 'file') + (fresh() ? ', the result of the last run' : '') + ' and ' : '') + 'the rules an AI needs. Nothing is sent: you paste it into any AI you like.';
  $('request-ok').disabled = $('request-share').disabled = !$('request-text').value.trim();
}
$('ideas').append(...IDEAS.map((text) => {
  const b = make('button', { type: 'button', textContent: text.split('.')[0] });
  b.addEventListener('click', () => { $('request-text').value = text; countRequest(); });
  return b;
}));
on('ask-ai', () => {
  $('request-text').value = project.goal || '';
  byHand = false;
  $('ideas').hidden = isEmpty();
  countRequest();
  show('request');
  $('request-text').focus();
});
$('request-text').addEventListener('input', countRequest);
$('request').addEventListener('close', () => { // half-typed words are still there next time
  if (byHand) return;
  project.goal = $('request-text').value.slice(0, 5000);
  PC.store.save(project);
  showEmpty();
});
on('request-no', () => $('request').close());
on('request-share', () => mayShare(project.files) && shareText(request(), () => { $('request').close(); project.asked = true; PC.store.save(project); showEmpty(); }));
on('request-ok', async () => {
  if (!mayShare(project.files)) return;
  const text = request();
  try {
    await navigator.clipboard.writeText(text);
    project.goal = $('request-text').value.slice(0, 5000);
    $('request').close();
    sent();
  } catch {
    byHand = true;
    project.goal = $('request-text').value.slice(0, 5000);
    project.asked = true; // the empty screen then offers "Paste the answer"
    PC.store.save(project);
    showEmpty();
    $('request-text').value = text;
    $('request-text').select();
    $('request-info').textContent = 'Could not copy automatically. The text is selected: copy it by hand.';
  }
});
