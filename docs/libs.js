'use strict';
// The libraries in vendor/libs. Code asks for them as on the web (a CDN address, or import ... from 'react'); link.js
// puts the copy from here into the page. They are only downloaded when a project uses them.
globalThis.PC = globalThis.PC || {};
(() => {
  // Gets files with load.js. progress(percent) while downloading, the first time only. Resolves to { key: ArrayBuffer }.
  PC.loadFiles = (what, progress) => new Promise((done, fail) => {
    const w = new Worker('load.js');
    const end = (act, value) => { w.terminate(); act(value); };
    w.onmessage = ({ data }) => {
      if ('percent' in data) progress(data.percent);
      else if (data.files) end(done, data.files);
      else end(fail, new Error(data.failed));
    };
    w.onerror = () => end(fail, new Error('the loader did not start'));
    w.postMessage(what);
  });

  // key: [bytes, the global it makes, what must come first]. The file is vendor/libs/<key>.js, or <key> with an ending.
  const LIBS = {
    react: [10751, 'React'], 'react-dom': [131835, 'ReactDOM', 'react'], 'prop-types': [1722, 'PropTypes'],
    recharts: [502910, 'Recharts', 'react', 'prop-types'], 'lucide-react': [923232, 'LucideReact', 'react'], motion: [190364, 'Motion', 'react'],
    tailwind: [287414, 'tailwind'], 'bootstrap.css': [232315], bootstrap: [80621, 'bootstrap'], chart: [225755, 'Chart'], three: [781708, 'THREE'],
    d3: [280565, 'd3'], jquery: [88176, 'jQuery'], lodash: [73234, '_'], confetti: [24914, 'confetti'], lucide: [397998, 'lucide'],
  };
  PC.LIBRARIES = 'React 18, Tailwind CSS, Bootstrap 5, Lucide icons, Recharts, Framer Motion, Chart.js, three.js with OrbitControls, D3, jQuery, lodash and canvas-confetti';

  // Names on npm and cdnjs that mean one of them. '' stands for something that is not needed here.
  const NAMES = {
    react: 'react', 'react-dom': 'react-dom', 'prop-types': 'prop-types', recharts: 'recharts', 'lucide-react': 'lucide-react', 'framer-motion': 'motion', motion: 'motion',
    tailwindcss: 'tailwind', '@tailwindcss/browser': 'tailwind', bootstrap: 'bootstrap', 'twitter-bootstrap': 'bootstrap', 'chart.js': 'chart', three: 'three', 'three.js': 'three',
    d3: 'd3', jquery: 'jquery', lodash: 'lodash', 'lodash.js': 'lodash', 'lodash-es': 'lodash', 'canvas-confetti': 'confetti', lucide: 'lucide',
    '@babel/standalone': '', 'babel-standalone': '',
  };
  const SITES = [[/^cdn\.tailwindcss\.com/, 'tailwind'], [/^code\.jquery\.com\/jquery-[\d.]+(?:\.slim)?(?:\.min)?\.js/, 'jquery'], [/^d3js\.org\/d3\./, 'd3']];

  // The library that an address or an import means: its key, '' for one to leave out, or undefined.
  PC.library = (ref) => {
    let path = ref;
    const url = /^(?:https?:)?\/\/([^?#]+)/i.exec(ref)?.[1];
    if (url) {
      const site = SITES.find(([test]) => test.test(url));
      if (site) return site[1];
      path = /^(?:unpkg\.com|cdn\.jsdelivr\.net\/npm|esm\.sh|esm\.run|cdn\.skypack\.dev|cdnjs\.cloudflare\.com\/ajax\/libs|cdn\.bootcdn\.net\/ajax\/libs)\/(.+)/i.exec(url)?.[1];
    } else if (/^(?:[./#]|[a-z][\w+.-]*:)/i.test(ref)) return undefined;
    const [, name, rest = ''] = /^((?:@[^/]+\/)?[^/@]+)(?:@[^/]+)?(?:\/(.*))?$/.exec(path || '') || [];
    const key = Object.hasOwn(NAMES, name?.toLowerCase() || '') ? NAMES[name.toLowerCase()] : undefined;
    // Only the parts that are in vendor/libs: three.js has hundreds of extras.
    if (key === 'three' && /examples|addons/.test(rest) && !/\/OrbitControls(?:\.min)?(?:\.js)?$/.test(rest)) return undefined;
    if (key === 'bootstrap' && /\.css$/i.test(rest)) return /icons/.test(rest) ? undefined : 'bootstrap.css';
    return key;
  };
  PC.libraryGlobal = (key) => LIBS[key][1];
  PC.libraryFirst = (key) => LIBS[key].slice(2);

  const texts = new Map(); // key -> text, while the app is open
  PC.libraryText = (key) => texts.get(key);

  // Change the number when a file in vendor/libs changes.
  const CACHE = 'pocketcode:libs-1';
  const file = (key) => (key.includes('.') ? key : key + '.js');
  const tool = () => new Promise((done, fail) => { // sucrase runs in the app: it turns JSX and TypeScript into JavaScript
    const s = document.createElement('script');
    s.src = 'vendor/libs/sucrase.js';
    s.onload = done;
    s.onerror = () => { s.remove(); fail(new Error('the file did not arrive')); };
    document.head.append(s);
  });

  // PC.link, again and again until every library it asks for is here. Same arguments and answer.
  PC.linkAll = async (files, page, boot, progress = () => {}) => {
    for (;;) {
      const built = PC.link(files, page, boot);
      const keys = built.wants.filter((k) => k !== 'jsx');
      if (!built.wants.length) return built;
      if (built.wants.includes('jsx')) await tool();
      if (!keys.length) continue;
      const got = await PC.loadFiles({ cache: CACHE, folder: 'vendor/libs/', files: Object.fromEntries(keys.map((k) => [k, file(k)])), total: keys.reduce((sum, k) => sum + LIBS[k][0], 0) }, progress);
      for (const k of keys) texts.set(k, new TextDecoder().decode(got[k]));
    }
  };

  PC.isScript = (name) => /\.(?:m?js|[jt]sx|ts)$/i.test(name);
  // JSX or TypeScript as JavaScript on the same lines. Returns { code }, { error, line }, or null while the tool is not here.
  PC.toJs = (code, name) => {
    if (!globalThis.Sucrase) return null;
    const transforms = [/\.tsx?$/i.test(name) && 'typescript', !/\.ts$/i.test(name) && 'jsx'].filter(Boolean);
    try { return { code: Sucrase.transform(code, { transforms, production: true, keepUnusedImports: false }).code }; }
    catch (e) { return { error: String(e.message).replace(/^Error transforming [^:]*: /, '').replace(/ \(\d+:\d+\)$/, ''), line: e.loc?.line || 0 }; }
  };

  // React only gives a number for what went wrong.
  const REACT = { 31: 'an object cannot be shown as it is, show one of its values', 130: 'a component is undefined: check its import or export', 185: 'setState runs again and again: check useEffect and event handlers',
    299: 'the element for createRoot is not in the page', 301: 'setState runs while drawing, so it never ends', 310: 'more hooks than the last time: no hooks after an early return', 321: 'a hook outside a component' };
  PC.explain = (text) => {
    const why = REACT[/Minified React error #(\d+)/.exec(text)?.[1]];
    return why ? ' [' + why + ']' : '';
  };

  // const and let at the top of a script as var.
  PC.withVar = (code) => {
    try {
      return acorn.parse(code, { ecmaVersion: 'latest' }).body.filter((n) => n.type === 'VariableDeclaration' && n.kind !== 'var')
        .reduceRight((out, n) => out.slice(0, n.start) + 'var' + out.slice(n.start + n.kind.length), code);
    } catch { return code; }
  };

  // The component to show when no code does it: App, or the only one that no other file uses. react: files with JSX.
  PC.lonely = (react, modules, files) => {
    if (files.some((f) => (PC.isScript(f.name) || PC.isPage(f.name)) && /\b(?:createRoot|hydrateRoot|ReactDOM\.render)\b/.test(f.text))) return '';
    const inUse = new Set([...modules.values()].flatMap((m) => (m ? m.needs.map((f) => f.name) : [])));
    const all = react.map((f) => f.name).filter((n) => modules.get(n)?.exports?.has('default') && !inUse.has(n));
    return all.find((n) => /(?:^|\/)App\./i.test(n)) || all[0] || '';
  };
  // AIs leave out the Tailwind tag when they answer with one component. Only without styles of its own.
  PC.looksTailwind = (files) => !files.some((f) => /\.css$/i.test(f.name) && f.text.trim())
    && files.some((f) => /className=[^>]*?["'`\s](?:flex|grid|p[xy]?-\d|m[xytb]?-\d|text-(?:sm|lg|\dxl|center|\w+-\d00)|bg-\w+-\d00|min-h-screen|rounded-\w+)["'`\s]/.test(f.text));

  // bg-black bg-opacity-50 (Tailwind 3) as bg-black/50.
  PC.oldTailwind = (files) => (!files.some((f) => /-opacity-\d/.test(f.text)) ? files
    : files.map((f) => ({ ...f, text: f.text.replace(/\b(bg|text|border)-([a-z]+(?:-\d+)?)(\s+)\1-opacity-(\d+)/g, '$1-$2/$4$3') })));

  // Runs in the page in front of Tailwind 4. Most AIs write for version 3: it had a config object and a grey default border.
  // It is sent as text: keep it self-contained.
  PC.tailwindFirst = function () {
    const css = (text) => {
      const s = document.createElement('style');
      s.type = 'text/tailwindcss';
      s.textContent = text;
      document.head.append(s);
    };
    css('@layer base { *, ::after, ::before, ::backdrop, ::file-selector-button { border-color: var(--color-gray-200, currentColor); } button, [role="button"] { cursor: pointer; } }');
    const SPACES = { colors: 'color', fontFamily: 'font', borderRadius: 'radius', spacing: 'spacing', boxShadow: 'shadow', animation: 'animate', screens: 'breakpoint', maxWidth: 'container', letterSpacing: 'tracking', lineHeight: 'leading', fontWeight: 'font-weight', fontSize: 'text' };
    const flat = (value, name, out) => {
      if (Array.isArray(value)) out.push(name + ': ' + (/^--text-/.test(name) ? value[0] : value.join(', ')) + ';');
      else if (value && typeof value === 'object') for (const k in value) flat(value[k], k === 'DEFAULT' ? name : name + '-' + k.replace('.', '\\.'), out);
      else if (value !== undefined && typeof value !== 'function') out.push(name + ': ' + value + ';');
      return out;
    };
    window.tailwind = {
      set config(c) {
        const theme = { ...c?.theme, ...c?.theme?.extend };
        const lines = Object.keys(SPACES).flatMap((k) => flat({ ...c?.theme?.[k], ...c?.theme?.extend?.[k] }, '--' + SPACES[k], []));
        const frames = Object.entries({ ...theme.keyframes }).map(([name, steps]) => `@keyframes ${name} { ${Object.entries(steps).map(([at, rules]) =>
          `${at} { ${Object.entries(rules).map(([p, v]) => p.replace(/[A-Z]/g, (x) => '-' + x.toLowerCase()) + ': ' + v + ';').join(' ')} }`).join(' ')} }`);
        css(`@theme { ${lines.join(' ')} ${frames.join(' ')} }` + (/class|selector/.test(c?.darkMode) ? ' @custom-variant dark (&:where(.dark, .dark *));' : ''));
      },
      get config() { return {}; },
    };
  };
})();
