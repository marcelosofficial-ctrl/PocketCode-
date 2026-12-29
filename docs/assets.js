'use strict';
// Project files that a page asks for by name: pictures, and text through fetch().
globalThis.PC = globalThis.PC || {};
(() => {
  // A picture as an address that needs no network, or '' when it cannot be shown.
  PC.address = (f) => (/\.svg$/i.test(f.name) ? 'data:image/svg+xml,' + encodeURIComponent(f.text).replace(/['()]/g, (c) => '%' + c.charCodeAt(0).toString(16))
    : PC.isPicture(f.name) ? PC.pictures.url(f.text) : '');

  // url(photo.jpg) in styles. find(ref) returns a file, null or undefined as in link.js. missing(ref) is told what is not there.
  PC.cssUrls = (css, find, missing) => css.replace(/url\(\s*(?:"([^"]*)"|'([^']*)'|([^"')\s]+))\s*\)/gi, (all, a, b, c) => {
    const ref = a ?? b ?? c;
    const file = find(ref);
    if (file === null) missing(ref);
    const to = file && PC.address(file);
    return to ? `url(${to})` : all;
  });

  // Runs inside the page, before any pasted code. It is sent as text: keep it self-contained.
  // data: { name: text } for fetch(). pictures: { name: data address } for names that scripts put together.
  PC.inPage = function (page, data, pictures) {
    const { URL, Blob, Response } = window; // pasted code may use these names for itself
    const home = document.baseURI.replace(/[^/]*$/, '');
    const path = (ref) => {
      let to = String(ref);
      if (to.startsWith(home)) to = to.slice(home.length); // some browsers write the full address back
      if (/^([a-z][\w+.-]*:|\/\/|#)/i.test(to)) return '';
      try { return decodeURIComponent(new URL(to, 'http://x/' + page).pathname.slice(1)); } catch { return ''; }
    };
    const bytes = (address) => Uint8Array.from(atob(address.slice(address.indexOf(',') + 1)), (c) => c.charCodeAt(0));
    const blob = (name) => new Blob([bytes(pictures[name])], { type: /^data:([\w/]+)/.exec(pictures[name])[1] });
    const made = {};
    const swap = (ref) => {
      const name = path(ref);
      return Object.hasOwn(pictures, name) ? (made[name] ||= /^data:image\/svg/.test(pictures[name]) ? pictures[name] : URL.createObjectURL(blob(name))) : ref;
    };
    // The other way round, so that img.src.includes('off.png') works.
    const nameOf = (address) => Object.keys(pictures).find((name) => address && (made[name] === address || pictures[name] === address));

    // fetch('data.json') answers from the project. Anything else goes on to the real fetch.
    const realFetch = window.fetch.bind(window);
    window.fetch = (what, ...rest) => {
      const name = typeof what === 'string' ? path(what) : '';
      if (Object.hasOwn(data, name)) return Promise.resolve(new Response(data[name]));
      if (Object.hasOwn(pictures, name)) return Promise.resolve(new Response(blob(name)));
      return realFetch(what, ...rest);
    };

    // img.src = 'cat.png', also for images that never enter the page (canvas games).
    const src = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src');
    Object.defineProperty(HTMLImageElement.prototype, 'src', { ...src, get() { const v = src.get.call(this); const name = nameOf(v); return name ? home + encodeURI(name) : v; }, set(v) { src.set.call(this, swap(v)); } });
    const setAttribute = Element.prototype.setAttribute;
    Element.prototype.setAttribute = function (name, value) {
      return setAttribute.call(this, name, this instanceof HTMLImageElement && /^src$/i.test(name) ? swap(value) : value);
    };
    const getAttribute = Element.prototype.getAttribute;
    Element.prototype.getAttribute = function (name) {
      const v = getAttribute.call(this, name);
      return (v && this instanceof HTMLImageElement && /^src$/i.test(name) && nameOf(v)) || v;
    };
    // Images and backgrounds that arrive as text (innerHTML, el.style.background = ...).
    const fix = (el) => {
      if (el instanceof HTMLImageElement) {
        const ref = getAttribute.call(el, 'src');
        if (ref && swap(ref) !== ref) el.src = ref;
      }
      const style = el.getAttribute('style');
      if (!style || !/url\(/i.test(style)) return;
      const next = style.replace(/url\(\s*(["']?)([^"')]+)\1\s*\)/gi, (all, quote, ref) => (swap(ref) === ref ? all : `url("${swap(ref)}")`));
      if (next !== style) setAttribute.call(el, 'style', next);
    };
    if (Object.keys(pictures).length) {
      new MutationObserver((list) => {
        for (const m of list) {
          if (m.type === 'attributes') fix(m.target);
          for (const el of m.addedNodes) if (el.nodeType === 1) [el, ...el.querySelectorAll('img, [style]')].forEach(fix);
        }
      }).observe(document, { subtree: true, childList: true, attributes: true, attributeFilter: ['src', 'style'] });
    }
  };
})();
