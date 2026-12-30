'use strict';
// alert, confirm and prompt for the code of a run. The sandbox shows no browser windows, and code there cannot wait for an
// answer. So a question stops the handler that asked, appears in the page, and the same tap is done again with the answer.
globalThis.PC = globalThis.PC || {};
(() => {
  // Runs inside the sandbox, called by inside.js. It is sent as text: keep it self-contained.
  PC.asks = function (send, fmt, later) {
    let now = null; // the event being handled
    let given = []; // answers for it so far
    let next = 0;
    let box = null;
    let thrown = false; // just now, by a question
    const queue = [];
    const own = (e) => box && e.composedPath().includes(box);
    for (const type of ['click', 'dblclick', 'submit', 'change', 'input', 'keydown', 'keyup', 'pointerdown', 'pointerup', 'mousedown', 'mouseup', 'touchstart', 'touchend']) {
      addEventListener(type, (e) => {
        if (own(e)) return;
        now = e;
        later(() => { if (now === e) now = null; }); // still there after an await that is ready at once
      }, true);
    }

    // value: undefined without a text field. done: undefined for a message, or gets the answer (no: Cancel).
    const panel = (text, value, no, done) => {
      if (box) return void (queue.length < 20 && queue.push([text, value, no, done]));
      box = document.createElement('div');
      for (const [k, v] of [['all', 'initial'], ['display', 'block']]) box.style.setProperty(k, v, 'important');
      // A tap or key in here is none of the page's business.
      for (const type of ['click', 'keydown', 'keyup', 'keypress', 'input', 'change', 'pointerdown', 'pointerup', 'mousedown', 'mouseup', 'touchstart', 'touchend']) box.addEventListener(type, (e) => e.stopPropagation());
      const root = box.attachShadow({ mode: 'open' }); // out of reach of the page's own styles
      const el = (name, to, props) => to.appendChild(Object.assign(document.createElement(name), props));
      el('style', root, { textContent: 'dialog{box-sizing:border-box;width:min(320px,100vw - 32px);max-height:80vh;overflow:auto;padding:18px;border:0;border-radius:14px;background:#1b2023;color:#f2efe9;font:16px/1.45 system-ui,sans-serif}dialog::backdrop{background:rgba(0,0,0,.5)}p{margin:0 0 14px;white-space:pre-wrap;overflow-wrap:anywhere}input{box-sizing:border-box;width:100%;margin:0 0 14px;padding:10px;border:1px solid #59636a;border-radius:8px;background:#0a0c0d;color:inherit;font:inherit}form{margin:0}div{display:flex;justify-content:flex-end;gap:8px}button{min-width:76px;min-height:44px;border:1px solid #59636a;border-radius:8px;background:none;color:inherit;font:inherit}button:last-child{background:#f2efe9;color:#0a0c0d}' });
      const win = el('dialog', root, {});
      const form = el('form', win, {});
      win.setAttribute('aria-label', text.slice(0, 200));
      el('p', form, { textContent: text.slice(0, 1000) });
      const input = value !== undefined && el('input', form, { value });
      if (input) input.setAttribute('aria-label', text.slice(0, 200));
      const row = el('div', form, {});
      const mine = box;
      const end = (answer) => {
        if (box !== mine) return;
        box = null;
        win.close();
        mine.remove();
        if (done) done(answer);
        if (!box && queue.length) panel(...queue.shift());
      };
      if (done) el('button', row, { type: 'button', textContent: 'Cancel', onclick: () => end(no) });
      const yes = el('button', row, { textContent: 'OK' });
      win.oncancel = (e) => { e.preventDefault(); end(no); };
      form.onsubmit = (e) => { e.preventDefault(); e.stopPropagation(); end(input ? input.value : true); };
      document.documentElement.append(box);
      win.showModal();
      (input || yes).focus();
    };

    const question = (kind, m, no, value) => {
      if (next < given.length) return given[next++];
      const e = now;
      const text = fmt(m);
      send('log', kind + (e ? ': ' : ' (answered Cancel, no tap asked for it): ') + text);
      if (!e) return no;
      const before = given;
      const target = e.composedPath()[0] || e.target;
      e.preventDefault();
      e.stopImmediatePropagation(); // the others hear it when it is repeated
      now = null;
      panel(text, value, no, (answer) => {
        if (target.isConnected === false) return panel('The page changed meanwhile, so nothing was done. Please tap it again.');
        given = [...before, answer];
        next = 0;
        const mine = given;
        if (e.type === 'submit') target.requestSubmit(e.submitter?.isConnected ? e.submitter : undefined);
        else target.dispatchEvent(new e.constructor(e.type, e)); // same place, same keys
        later(() => { if (given === mine) given = []; });
      });
      thrown = true;
      later(() => { thrown = false; });
      throw Object.assign(new Error('waiting for the answer'), { pcLoop: true }); // inside.js keeps quiet about it
    };
    window.alert = (m = '') => {
      send('log', 'alert: ' + fmt(m));
      if (document.documentElement) panel(fmt(m));
    };
    window.confirm = (m = '') => question('confirm', m, false);
    window.prompt = (m = '', text = '') => question('prompt', m, null, String(text ?? ''));
    return () => thrown;
  };
})();
