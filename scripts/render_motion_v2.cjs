// Render a responsive, motion-designed profile hero with actual anime GIF frames.
// npm install --no-save --package-lock=false @resvg/resvg-js
const fs = require('node:fs');
const path = require('node:path');
const { Resvg } = require('@resvg/resvg-js');
const root = path.resolve(__dirname, '..');
const sourceDir = path.join(root, '.motion-v2/source');
const source = JSON.parse(fs.readFileSync(path.join(sourceDir,'frames.json'),'utf8'));
const animeDuration = source.reduce((n,f) => n+f.duration,0);
const animeFrames = source.map(f => 'data:image/png;base64,' + fs.readFileSync(path.join(sourceDir,f.file)).toString('base64'));
const FPS=20, COUNT=120;
const O='#FF9300', W='#FFF3D6', G='#073B2A';
function animeAt(t) {
  let ms=(t*1000)%animeDuration;
  for(let i=0;i<source.length;i++){if(ms<source[i].duration)return animeFrames[i];ms-=source[i].duration;}
  return animeFrames[0];
}
function escape(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;');}
function type(t){
  const lines=['summoning shadow clones...','99 clones. same stack trace.','fine. I will read the docs.'];
  const phase=t%6, index=Math.floor(phase/2), local=phase%2;
  const msg=lines[index];
  return msg.slice(0, Math.min(msg.length, Math.floor(local*34)));
}
function particles(t,width,height){
  return Array.from({length:22},(_,i)=>{
    const x=(i*157+t*(18+i%4*9))%width;
    const y=(i*83+Math.sin(t*1.047+i)*14)%height;
    return `<circle cx="${x}" cy="${y}" r="${i%3===0?2:1}" fill="${i%2?O:W}" opacity="${i%3===0?.3:.12}"/>`;
  }).join('');
}
function seal(cx,cy,r,t){
  const rot=t*60;
  return `<g fill="none" stroke="${O}"><circle cx="${cx}" cy="${cy}" r="${r}" opacity=".13"/><circle cx="${cx}" cy="${cy}" r="${r+12}" opacity=".08"/><g transform="rotate(${rot} ${cx} ${cy})"><circle cx="${cx}" cy="${cy}" r="${r}" stroke-width="3" stroke-dasharray="90 55 30 68" opacity=".7"/><circle cx="${cx}" cy="${cy}" r="${r+18}" stroke-dasharray="1 17" stroke-width="3" opacity=".4"/></g></g>`;
}
function speedlines(t,w,h){
  return Array.from({length:9},(_,i)=>{
    const x=((i*137+t*90)% (w+190))-190, y=40+i*(h-80)/9;
    return `<path d="M${x} ${y}h${55+i%3*35}" stroke="${O}" stroke-width="1" opacity=".08"/>`;
  }).join('');
}
function shot(t,x,y,w,h){
  return `<rect x="${x-9}" y="${y-9}" width="${w+18}" height="${h+18}" rx="24" fill="${G}" stroke="${O}" stroke-opacity=".6"/>
  <image x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#animeClip)" href="${animeAt(t)}"/>
  <rect x="${x}" y="${y+h-70}" width="${w}" height="70" fill="url(#shade)" clip-path="url(#animeClip)"/>
  <text x="${x+18}" y="${y+h-18}" class="mono" fill="${W}" font-size="13" letter-spacing="2">NARUTO / RASENGAN.EXE</text>
  <circle cx="${x+w-23}" cy="${y+22}" r="4" fill="${O}" opacity="${.6+.4*Math.sin(t*Math.PI)**2}"/>`;
}
function frame(t,mobile){
  const w=mobile?720:1200,h=mobile?820:500;
  const x=mobile?50:740,y=mobile?348:82, aw=mobile?620:410,ah=mobile?350:308;
  const typed=escape(type(t)),cursor=Math.floor(t*2)%2===0?'▌':'';
  const scan=80+(t/6)*1040;
  const common=`<defs><linearGradient id="back"><stop stop-color="${G}"/><stop offset="1" stop-color="${G}" stop-opacity=".9"/></linearGradient><linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="${G}" stop-opacity="0"/><stop offset="1" stop-color="${G}" stop-opacity=".96"/></linearGradient><clipPath id="animeClip"><rect x="${x}" y="${y}" width="${aw}" height="${ah}" rx="18"/></clipPath></defs>
  <style>.sans{font-family:'Arial',sans-serif}.mono{font-family:'Consolas','Courier New',monospace}.bold{font-weight:900}</style>
  <rect width="${w}" height="${h}" rx="24" fill="${G}"/>
  ${speedlines(t,w,h)}${particles(t,w,h)}
  ${seal(x+aw/2,y+ah/2,Math.min(aw,ah)/2+39,t)}
  <path d="M28 1h${w-56}" stroke="${W}" stroke-opacity=".12"/>
  <path d="M${mobile?40:scan} 1h${mobile?130:100}" stroke="${O}" stroke-width="3"/>
  <text x="${mobile?50:48}" y="${mobile?44:46}" class="mono" font-size="${mobile?14:13}" fill="${O}" letter-spacing="3">ASUWATH KUMARESH / DEVELOPER</text>`;
  const title=mobile?`
  <text x="46" y="126" class="sans bold" font-size="78" fill="${W}" letter-spacing="-4">WHATEVER<tspan fill="${O}">07</tspan></text>
  <text x="50" y="186" class="sans bold" font-size="38" fill="${W}">MAIN CHARACTER ENERGY.</text>
  <text x="50" y="234" class="sans bold" font-size="35" fill="${O}">SIDE-QUEST ATTENTION SPAN.</text>
  <text x="50" y="277" class="mono" font-size="18" fill="${W}" opacity=".65">SOFTWARE / SECURITY / APPLIED AI</text>
  <path d="M50 309h620" stroke="${W}" stroke-opacity=".15"/>`:`
  <text x="44" y="133" class="sans bold" font-size="84" fill="${W}" letter-spacing="-4">WHATEVER<tspan fill="${O}">07</tspan></text>
  <text x="48" y="204" class="sans bold" font-size="42" fill="${W}" letter-spacing="-1">MAIN CHARACTER ENERGY.</text>
  <text x="48" y="258" class="sans bold" font-size="35" fill="${O}" letter-spacing="-1">SIDE-QUEST ATTENTION SPAN.</text>
  <text x="50" y="302" class="mono" font-size="16" fill="${W}" opacity=".65">SOFTWARE / SECURITY / APPLIED AI</text>
  <path d="M50 328h620" stroke="${W}" stroke-opacity=".16"/>`;
  const terminal=mobile?`
  <rect x="40" y="733" width="640" height="48" rx="12" fill="${W}" fill-opacity=".05" stroke="${W}" stroke-opacity=".1"/>
  <text x="58" y="764" class="mono" font-size="20" fill="${O}">&gt; <tspan fill="${W}">${typed}${cursor}</tspan></text>`:`
  <rect x="48" y="351" width="622" height="53" rx="12" fill="${W}" fill-opacity=".05" stroke="${W}" stroke-opacity=".1"/>
  <text x="66" y="384" class="mono" font-size="21" fill="${O}">&gt; <tspan fill="${W}">${typed}${cursor}</tspan></text>
  <text x="50" y="456" class="mono" font-size="13" fill="${W}" opacity=".55" letter-spacing="2">LESS FILLER. MORE SHIPPING.</text>
  <text x="740" y="443" class="mono" font-size="13" fill="${O}" letter-spacing="2">CHAKRA LOADING / BUGS REMAIN</text>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${common}${title}${shot(t,x,y,aw,ah)}${terminal}</svg>`;
}
for(const mobile of [false,true]){
  const name=mobile?'hero-mobile-v2':'hero-motion-v2', folder=path.join(root,'.motion-v2',name);
  fs.mkdirSync(folder,{recursive:true});
  for(let i=0;i<COUNT;i++){
    const svg=frame(i/FPS,mobile);
    const png=new Resvg(svg,{font:{loadSystemFonts:true}}).render().asPng();
    fs.writeFileSync(path.join(folder,`${String(i).padStart(3,'0')}.png`),png);
    if(i===30)fs.writeFileSync(path.join(root,'assets',name+'.png'),png);
  }
  console.log(`Rendered ${name}: ${COUNT} frames at ${FPS} fps`);
}
