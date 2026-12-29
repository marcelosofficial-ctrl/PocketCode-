// Makes the files in this folder again. Run in an empty folder outside the repository:
//   npm init -y && npm i --ignore-scripts $(node <repo>/docs/vendor/libs/build.mjs) && node <repo>/docs/vendor/libs/build.mjs <out>
// Without <out> it prints the exact packages. Change a version: change CACHE in ../../libs.js too.
import { execFileSync } from 'node:child_process';
import { copyFileSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';

const PACKAGES = { esbuild: '0.28.2', sucrase: '3.35.1', react: '18.3.1', 'react-dom': '18.3.1', 'prop-types': '15.8.1', recharts: '2.15.4', 'lucide-react': '0.577.0', lucide: '0.577.0',
  'framer-motion': '12.43.0', '@tailwindcss/browser': '4.3.5', 'chart.js': '4.6.4', three: '0.188.0', d3: '7.9.2', jquery: '3.8.0', lodash: '4.18.1', 'canvas-confetti': '1.9.4', bootstrap: '5.3.9' };
const out = process.argv[2];
if (!out) {
  console.log(Object.entries(PACKAGES).map(([n, v]) => n + '@' + v).join(' '));
  process.exit();
}
mkdirSync(out, { recursive: true });
const at = 'node_modules/';

// Copied as published.
const COPY = { 'react.js': 'react/umd/react.production.min.js', 'react-dom.js': 'react-dom/umd/react-dom.production.min.js', 'prop-types.js': 'prop-types/prop-types.min.js',
  'recharts.js': 'recharts/umd/Recharts.js', 'tailwind.js': '@tailwindcss/browser/dist/index.global.js', 'chart.js': 'chart.js/dist/chart.umd.js', 'jquery.js': 'jquery/dist/jquery.min.js',
  'lodash.js': 'lodash/lodash.min.js', 'confetti.js': 'canvas-confetti/dist/confetti.browser.js', 'bootstrap.css': 'bootstrap/dist/css/bootstrap.min.css', 'bootstrap.js': 'bootstrap/dist/js/bootstrap.bundle.min.js',
  'lucide.js': 'lucide/dist/umd/lucide.min.js' };
for (const [to, from] of Object.entries(COPY)) writeFileSync(out + '/' + to, readFileSync(at + from, 'utf8').replace(/\n\/[/*]# sourceMappingURL=.*\s*$/, '\n'));

// d3.csvParse makes its row reader with new Function, which the sandbox forbids. The same without it:
const d3 = readFileSync(at + 'd3/dist/d3.min.js', 'utf8');
const maker = /new Function\("d","return \{"\+(\w+)\.map\(.*?\.join\(","\)\+"\}"\)/;
if (!maker.test(d3)) throw new Error('d3 changed: look for new Function');
writeFileSync(out + '/d3.js', d3.replace(maker, '(d=>Object.fromEntries($1.map((n,i)=>[n,d[i]||""])))'));

// Bundled, as one global each. React comes from the page.
writeFileSync('react-shim.cjs', 'module.exports = window.React;');
writeFileSync('jsx-shim.cjs', 'const jsx = (type, props, key) => window.React.createElement(type, key === undefined ? props : { ...props, key });\nmodule.exports = { jsx, jsxs: jsx, Fragment: window.React.Fragment };');
const BUNDLE = { 'sucrase.js': ['Sucrase', 'export { transform } from "sucrase";'],
  'three.js': ['THREE', 'export * from "three"; export { OrbitControls } from "three/addons/controls/OrbitControls.js";'],
  'lucide-react.js': ['LucideReact', 'export * from "lucide-react";'], 'motion.js': ['Motion', 'export * from "framer-motion";'] };
for (const [to, [name, code]] of Object.entries(BUNDLE)) {
  writeFileSync('entry.mjs', code);
  execFileSync(process.execPath, [at + 'esbuild/bin/esbuild', 'entry.mjs', '--bundle', '--minify', '--format=iife', '--target=safari16', '--global-name=' + name, '--legal-comments=inline',
    '--define:process.env.NODE_ENV="production"', '--alias:react=./react-shim.cjs', '--alias:react/jsx-runtime=./jsx-shim.cjs', '--outfile=' + out + '/' + to], { stdio: 'inherit' });
}

// What those contain themselves.
for (const n of readdirSync(at).flatMap((d) => (d[0] === '@' ? readdirSync(at + d).map((x) => d + '/' + x) : [d]))) {
  if (/^(?:d3-.*|delaunator|robust-predicates|internmap|motion-.*|scheduler|tslib|ts-interface-checker|lines-and-columns|@kurkle\/color|@popperjs\/core|@jridgewell\/.*)$/.test(n)) PACKAGES[n] = JSON.parse(readFileSync(at + n + '/package.json', 'utf8')).version;
}
const texts = Object.entries(PACKAGES).filter(([n]) => n !== 'esbuild').map(([n, v]) => {
  const file = readdirSync(at + n).find((f) => /^licen[cs]e/i.test(f));
  if (!file) throw new Error('no licence text in ' + n);
  return `==== ${n} ${v} ====\n\n${readFileSync(at + n + '/' + file, 'utf8').trim()}\n`;
});
writeFileSync(out + '/LICENSES.txt', texts.join('\n\n') + '\n\n==== inside recharts ====\n\n' + readFileSync(at + 'recharts/umd/Recharts.js.LICENSE.txt', 'utf8'));
