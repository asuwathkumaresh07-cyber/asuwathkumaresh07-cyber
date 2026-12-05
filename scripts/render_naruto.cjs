// npm install --no-save @resvg/resvg-js
const fs = require('node:fs');
const path = require('node:path');
const { Resvg } = require('@resvg/resvg-js');
const root = process.env.PROFILE_ROOT || path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'assets/naruto-debug-jutsu.svg'), 'utf8');
const frames = path.join(root, '.naruto-frames');
fs.mkdirSync(frames, { recursive: true });
const total = 72;
for (let i = 0; i < total; i++) {
  const t = i / 6;
  const joke = ['one', 'two', 'three'][Math.floor(t / 4)];
  let svg = source.replace(/<style>[\s\S]*?<\/style>/, `<style>.mono{font-family:Consolas,'Courier New',monospace}.sans{font-family:Arial,Helvetica,sans-serif}.joke{opacity:0}.${joke}{opacity:1}</style>`);
  const dy = -4.5 * (1 - Math.cos(t * Math.PI * 2 / 3));
  svg = svg.replace('<g class="float"', `<g transform="translate(0 ${dy})" class="float"`);
  svg = svg.replace('<g class="chakra">', `<g class="chakra" transform="rotate(${t * 40} 958 229)">`);
  if (i % 30 === 14) svg = svg.replace('<g class="eyes">', '<g class="eyes" transform="translate(0 208) scale(1 .07) translate(0 -208)">');
  if (i % 6 >= 3) svg = svg.replace('<rect class="cursor"', '<rect opacity="0" class="cursor"');
  const png = new Resvg(svg, { font: { loadSystemFonts: true } }).render().asPng();
  fs.writeFileSync(path.join(frames, `${String(i).padStart(3,'0')}.png`), png);
  if (i === 0) fs.writeFileSync(path.join(root, 'assets/naruto-debug-jutsu.png'), png);
}
console.log(`Rendered ${total} frames; encode with encode_naruto.py`);
