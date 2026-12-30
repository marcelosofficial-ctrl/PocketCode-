'use strict';
// Touch and pointer motion: dragging the output sheet, artwork that leans. Loads after app.js.
// Phone: the output sheet follows the finger on its top bar. A flick or a third of the way closes it.
const sheet = $('sheet');
const bar = sheet.querySelector('.verdict');
let drag = null;
bar.addEventListener('pointerdown', (e) => {
  if (wide.matches || !e.isPrimary || e.button || e.target.closest('button') || document.body.classList.contains('full')) return;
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
