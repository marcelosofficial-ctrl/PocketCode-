'use strict';
// Most AIs write for Tailwind 3 and old three.js. What it takes to run that on the versions in vendor/libs.
globalThis.PC = globalThis.PC || {};
(() => {
  // AIs leave out the Tailwind tag when they answer with one component. Only without styles of its own.
  PC.looksTailwind = (files) => !files.some((f) => /\.css$/i.test(f.name) && f.text.trim())
    && files.some((f) => /className=[^>]{0,300}?["'`\s](?:flex|grid|p[xy]?-\d|m[xytb]?-\d|text-(?:sm|lg|\dxl|center|\w+-\d00)|bg-\w+-\d00|min-h-screen|rounded-\w+)["'`\s]/.test(f.text));

  // bg-black bg-opacity-50 (Tailwind 3) as bg-black/50.
  PC.oldTailwind = (files) => {
    const all = (test) => files.some((f) => !/\.(?:md|txt)$/i.test(f.name) && test.test(f.text));
    if (!all(/-opacity-\d/) || all(/\bbootstrap\b/i) || !(all(/cdn\.tailwindcss\.com|@tailwindcss\/browser|\/tailwindcss|@tailwind\b|@import\s+["']tailwindcss/) || PC.looksTailwind(files))) return files;
    return files.map((f) => (!PC.isScript(f.name) && !/\.(?:html?|css)$/i.test(f.name) ? f : { ...f,
      text: f.text.replace(/(?<![\w:-])((?:[\w-]{1,30}:){0,4}(bg|text|border)-)([a-z]+(?:-\d+)?)([ \t]+)\1opacity-(\d+)/g, '$1$3/$5$4')
        .replace(/(?<![\w:-])((?:[\w-]{1,30}:){0,4}(bg|text|border)-)opacity-(\d+)([ \t]+)\1([a-z]+(?:-\d+)?)(?![\w/-])/g, '$1$5/$3$4') }));
  };
  // tailwind.config.js of a build tool, as the same thing in a page.
  PC.tailwindConfig = (code) => '{ const module = {}, require = () => () => ({}); ' + code.replace(/^\s*import\b[^\n]*/gm, '').replace(/\bexport\s+default\b/, 'module.exports =') + '\n; tailwind.config = module.exports; }';

  // Runs in the page behind three.js, for code written for a version before 155: lights had other units then, and before
  // 152 colours were not converted. It is sent as text: keep it self-contained.
  PC.oldThree = function (age) {
    const T = window.THREE;
    const chunk = T.ShaderChunk;
    const was = chunk.lights_pars_begin;
    chunk.lights_pars_begin = was
      .replace(/vec3 irradiance = ambientLightColor;/, 'vec3 irradiance = ambientLightColor * PI;')
      .replace(/(vec3 irradiance = mix\([^;]*);/, '$1 * PI;')
      .replace(/light\.color = (directionalLight|pointLight)\.color;/g, 'light.color = $1.color * PI;')
      .replace(/light\.color = spotLight\.color \*/, 'light.color = PI * spotLight.color *')
      .replace(/(float getDistanceAttenuation\([^)]*\) \{)/, '$1 if ( decayExponent >= 0.0 ) return cutoffDistance > 0.0 && decayExponent > 0.0 ? pow( saturate( 1.0 - lightDistance / cutoffDistance ), decayExponent * 0.5 ) : 1.0;');
    if (age >= 152) return;
    T.ColorManagement.enabled = false;
    const is = (value) => ({ value, enumerable: true });
    window.THREE = Object.create(T, {
      LinearEncoding: is(3000), sRGBEncoding: is(3001),
      WebGLRenderer: is(class WebGLRenderer extends T.WebGLRenderer {
        constructor(...a) { super(...a); this.outputColorSpace = T.LinearSRGBColorSpace; }
        set outputEncoding(v) { this.outputColorSpace = v === 3001 ? T.SRGBColorSpace : T.LinearSRGBColorSpace; }
      }),
    });
  };

  // Runs in the page in front of Tailwind 4. Most AIs write for version 3: it had a config object and a grey default border.
  // It is sent as text: keep it self-contained.
  PC.tailwindFirst = function () {
    const css = (text) => {
      const s = document.createElement('style');
      s.type = 'text/tailwindcss';
      s.textContent = text;
      document.head.append(s);
    };
    css('@layer base { *, ::after, ::before, ::backdrop, ::file-selector-button { border-color: var(--color-gray-200, currentColor); } button, [role="button"] { cursor: pointer; } }'
      + ['bg', 'text', 'border'].map((k) => ` @utility ${k}-opacity-* { --old: --value(integer); }`).join('')); // so that @apply does not stop at them
    const SPACES = { colors: 'color', fontFamily: 'font', borderRadius: 'radius', spacing: 'spacing', boxShadow: 'shadow', animation: 'animate', screens: 'breakpoint', maxWidth: 'container', letterSpacing: 'tracking', lineHeight: 'leading', fontWeight: 'font-weight', fontSize: 'text', backgroundImage: 'background-image' };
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
