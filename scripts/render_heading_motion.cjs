// Render the established profile's vector heading system to animation frames.
const fs=require('node:fs');
const path=require('node:path');
const {Resvg}=require('@resvg/resvg-js');
const root=path.resolve(__dirname,'..');
const headings=JSON.parse(fs.readFileSync(path.join(__dirname,'heading_motion.json'),'utf8'));
const out=path.join(root,'assets/headings');
fs.mkdirSync(out,{recursive:true});
const O='#FF9300',W='#FFF3D6',G='#073B2A',fps=20,count=80;
const fontFiles=['arial.ttf','arialbd.ttf','consola.ttf'].map(f=>path.join(process.env.WINDIR||'C:/Windows','Fonts',f)).filter(f=>fs.existsSync(f));
const fontOptions=fontFiles.length?{loadSystemFonts:false,fontFiles}:{loadSystemFonts:true};
const escape=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
function icon(name,t){
  const a=t*90, p=(t%4)/4;
  const stroke=`fill="none" stroke="${W}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"`;
  let body='';
  if(name==='code')body=`<path d="M-10-12-23 0-10 12m20-24L23 0 10 12m-7-29-6 34" ${stroke}/><path d="M-25 24h${12+p*38}" stroke="${O}" stroke-width="2"/>`;
  if(name==='shuriken')body=`<g transform="rotate(${a})"><path d="M0-28 7-9 28 0 9 7 0 28-7 9-28 0-9-7Z" fill="${O}"/><circle r="6" fill="${G}"/></g>`;
  if(name==='shield')body=`<path d="M0-28 23-17v19Q21 22 0 31-21 22-23 2v-19Z" ${stroke}/><path d="M-12 1-3 10 15-11" fill="none" stroke="${O}" stroke-width="4" stroke-dasharray="44" stroke-dashoffset="${(1-Math.min(1,p*4))*44}"/>`;
  if(name==='radar')body=`<circle r="25" ${stroke}/><circle r="13" ${stroke} opacity=".35"/><path d="M-27 0h54M0-27v54" ${stroke} opacity=".2"/><g transform="rotate(${a})"><path d="M0 0V-25A25 25 0 0 1 21-13Z" fill="${O}" opacity=".22"/><path d="M0 0V-25" stroke="${O}" stroke-width="3"/></g><circle cx="11" cy="-13" r="3" fill="${W}"/>`;
  if(name==='scroll'||name==='book')body=`<path d="M0-19Q-13-27-27-19v43Q-12 17 0 24 12 17 27 24v-43Q13-27 0-19v43" ${stroke}/><path d="M-20-10h13m-13 9h13m-13 9h13m14-18h13m-13 9h13m-13 9h13" ${stroke} opacity=".35"/><path d="M0-19Q${Math.sin(p*Math.PI*2)*24} -29 ${Math.sin(p*Math.PI*2)*22} 18L0 24Z" fill="${O}" opacity=".8"/>`;
  if(name==='timer')body=`<circle r="24" ${stroke}/><path d="M-7-33H7M0-33v9" ${stroke}/><circle r="24" fill="none" stroke="${O}" stroke-width="4" stroke-dasharray="${p*151} 151" transform="rotate(-90)"/><path d="M0 0 0-17" stroke="${O}" stroke-width="3" transform="rotate(${a})"/><circle r="3" fill="${W}"/>`;
  if(name==='gear')body=`<g transform="rotate(${a})"><circle r="21" ${stroke}/>${Array.from({length:8},(_,i)=>`<path d="M0-20v-11" stroke="${O}" stroke-width="7" transform="rotate(${i*45})"/>`).join('')}<circle r="9" ${stroke}/></g>`;
  if(name==='bars'||name==='chart')body=`<path d="M-28-23V25h58" ${stroke} opacity=".4"/>${[-17,-1,15].map((x,i)=>`<rect x="${x}" y="${13-(i+1)*9-Math.sin(p*Math.PI*2+i)*5}" width="10" height="${12+(i+1)*9+Math.sin(p*Math.PI*2+i)*5}" rx="2" fill="${i%2?W:O}"/>`).join('')}`;
  if(name==='play')body=`<rect x="-29" y="-23" width="58" height="46" rx="9" ${stroke}/><path d="M-7-12 14 0-7 12Z" fill="${O}"/><path d="M-23 30h${p*46}" stroke="${O}" stroke-width="3"/>`;
  if(name==='orbit')body=`<circle r="7" fill="${O}"/><ellipse rx="29" ry="13" ${stroke} transform="rotate(${a})"/><ellipse rx="29" ry="13" ${stroke} opacity=".5" transform="rotate(${-a+60})"/>`;
  return body;
}
function frame(h,index,t){
  const p=t/4,a=t*90,sweep=125+p*930;
  const label=h.professional?'PROJECT / CASE STUDY':'WHATEVER07 / FIELD NOTES';
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="134" viewBox="0 0 1200 134">
  <defs><linearGradient id="trail"><stop stop-color="${O}" stop-opacity="0"/><stop offset=".8" stop-color="${O}" stop-opacity=".15"/><stop offset="1" stop-color="${O}" stop-opacity=".7"/></linearGradient></defs>
  <style>.sans{font-family:Arial,Helvetica,sans-serif}.mono{font-family:Consolas,'Courier New',monospace}</style>
  <rect width="1200" height="134" rx="18" fill="${G}"/>
  <rect x=".5" y=".5" width="1199" height="133" rx="17.5" fill="none" stroke="${W}" stroke-opacity=".12"/>
  <g transform="translate(64 67)"><circle r="43" fill="${W}" fill-opacity=".035"/><circle r="43" fill="none" stroke="${O}" stroke-opacity=".6" stroke-width="1.5" stroke-dasharray="55 31 12 38" transform="rotate(${a})"/>${icon(h.icon,t)}</g>
  <text x="130" y="29" class="mono" font-size="10" letter-spacing="2.5" fill="${O}" opacity=".8">${label}</text>
  <text x="128" y="69" class="sans" font-size="${h.title.length>32?32:35}" font-weight="900" letter-spacing="-.5" fill="${W}">${escape(h.title)}</text>
  <text x="130" y="100" class="mono" font-size="16" fill="${W}" opacity=".7">${escape(h.subtitle)}</text>
  <path d="M130 119h1030" stroke="${W}" stroke-opacity=".12"/>
  <path d="M${sweep-120} 119h120" stroke="url(#trail)" stroke-width="2"/>
  <g transform="translate(1135 47)" fill="none" stroke="${O}" opacity=".45"><circle r="16" stroke-dasharray="20 8" transform="rotate(${-a})"/><circle r="8"/><path d="M-22 0h9M13 0h9M0-22v9M0 13v9"/></g>
  <text x="1135" y="96" text-anchor="middle" class="mono" font-size="11" fill="${O}" letter-spacing="2">${String(index+1).padStart(2,'0')}</text>
  </svg>`;
}
function wrap(text,max){
  const lines=[];let line='';
  for(const word of text.split(' ')){if((line+' '+word).trim().length>max&&line){lines.push(line);line=word;}else line=(line+' '+word).trim();}
  if(line)lines.push(line);return lines;
}
function mobileFrame(h,index,t){
  const title=wrap(h.title,32),sub=wrap(h.subtitle,49),a=t*90;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="640" height="210" viewBox="0 0 640 210">
  <style>.sans{font-family:Arial,Helvetica,sans-serif}.mono{font-family:Consolas,'Courier New',monospace}</style>
  <rect width="640" height="210" rx="16" fill="${G}"/>
  <rect x=".5" y=".5" width="639" height="209" rx="15.5" fill="none" stroke="${W}" stroke-opacity=".14"/>
  <g transform="translate(47 66)"><circle r="33" fill="${W}" fill-opacity=".035"/><circle r="33" fill="none" stroke="${O}" stroke-width="1.5" stroke-dasharray="45 20 12 28" transform="rotate(${a})"/><g transform="scale(.8)">${icon(h.icon,t)}</g></g>
  <text x="98" y="27" class="mono" font-size="9" letter-spacing="1.5" fill="${O}">${h.professional?'PROJECT / CASE STUDY':'WHATEVER07 / FIELD NOTES'}</text>
  ${title.map((line,i)=>`<text x="96" y="${title.length===1?72:58+i*32}" class="sans" font-size="${h.professional?32:27}" font-weight="900" fill="${W}">${escape(line)}</text>`).join('')}
  ${sub.map((line,i)=>`<text x="98" y="${126+i*23}" class="mono" font-size="17" fill="${W}" opacity=".75">${escape(line)}</text>`).join('')}
  <path d="M98 189h515" stroke="${W}" stroke-opacity=".13"/>
  <path d="M${98+(t/4)*420} 189h80" stroke="${O}" stroke-width="2" opacity=".7"/>
  <text x="601" y="28" class="mono" font-size="10" fill="${O}">${String(index+1).padStart(2,'0')}</text>
  </svg>`;
}
for(const [index,h] of headings.entries()){
  for(const mobile of [false,true]){
    if(process.argv.includes('--mobile-only')&&!mobile)continue;
    const name=h.id+(mobile?'-mobile':'');
    const dir=path.join(root,'.heading-frames',name);fs.mkdirSync(dir,{recursive:true});
    for(let i=0;i<count;i++){
      const png=new Resvg(mobile?mobileFrame(h,index,i/fps):frame(h,index,i/fps),{font:fontOptions}).render().asPng();
      fs.writeFileSync(path.join(dir,`${String(i).padStart(3,'0')}.png`),png);
      if(i===30)fs.writeFileSync(path.join(out,name+'.png'),png);
    }
    console.log(`Rendered ${name}: ${count} frames`);
  }
}
