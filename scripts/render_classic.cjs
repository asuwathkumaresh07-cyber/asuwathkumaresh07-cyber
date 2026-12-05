// Classic Naruto motion identity: character backgrounds, scrolls and leaf seals.
const fs=require('node:fs'),path=require('node:path');
const {Resvg}=require('@resvg/resvg-js');
const root=path.resolve(__dirname,'..'),out=path.join(root,'assets/classic');
const config=JSON.parse(fs.readFileSync(path.join(__dirname,'classic_theme.json'),'utf8'));
const O='#FF8A1F',I='#14151A',P='#F4E2B4';
const fontFiles=['arial.ttf','arialbd.ttf','arialbi.ttf','consola.ttf'].map(f=>path.join(process.env.WINDIR||'C:/Windows','Fonts',f)).filter(f=>fs.existsSync(f));
const fonts=fontFiles.length?{loadSystemFonts:false,fontFiles}:{loadSystemFonts:true};
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const sources={};
for(const name of ['naruto','naruto-smile','kakashi','sasuke']){
  const folder=path.join(root,'.classic-frames/source',name);
  const frames=JSON.parse(fs.readFileSync(path.join(folder,'frames.json'),'utf8'));
  sources[name]={duration:frames.reduce((n,f)=>n+f.duration,0),frames:frames.map(f=>({...f,uri:'data:image/png;base64,'+fs.readFileSync(path.join(folder,f.file)).toString('base64')}))};
}
function anime(name,phase,loopMs){
  const s=sources[name],repeat=Math.max(1,Math.round(loopMs/s.duration));
  let ms=(phase*s.duration*repeat)%s.duration;
  for(const f of s.frames){if(ms<f.duration)return f.uri;ms-=f.duration;}
  return s.frames[0].uri;
}
function leaf(x,y,size,t,color){
  return `<g transform="translate(${x} ${y}) scale(${size/64})" fill="none" stroke="${color}" stroke-linecap="round" stroke-linejoin="round"><circle r="35" stroke-width="1" stroke-dasharray="38 17 8 13" opacity=".6" transform="rotate(${t*90})"/><path d="M-18 17-29 22-21 4q-4-25 21-25 23 0 23 19 0 19-19 19-15 0-15-13 0-11 12-11 11 0 10 9-1 7-8 6m17-22 16-10" stroke-width="4"/></g>`;
}
function wrap(s,max){let line='',lines=[];for(const word of s.split(' ')){if((line+' '+word).trim().length>max&&line){lines.push(line);line=word;}else line=(line+' '+word).trim();}if(line)lines.push(line);return lines;}
function texture(w,h,color){
  return Array.from({length:10},(_,i)=>`<path d="M${i*137%w} ${12+i*19%h}h${20+i*3}" stroke="${color}" stroke-width=".7" opacity=".055"/>`).join('');
}
function heading(h,index,f,mobile){
  const t=f/20,phase=f/80,w=mobile?640:1200,height=mobile?244:184;
  const bg=h.paper?P:I,fg=h.paper?I:P;
  const px=mobile?198:705,pw=mobile?442:495;
  const titles=wrap(h.title,mobile?31:100),subs=wrap(h.subtitle,mobile?47:100);
  const subtitleY=mobile?131:111;
  const status=h.professional?'MISSION FILE / PROJECT CASE STUDY':['SUMMONING CLONES...','THE COMPILER REMAINS UNIMPRESSED.','BELIEVE IT. THEN CHECK THE LOGS.'][Math.floor(phase*3)];
  const typed=h.professional?status:status.slice(0,Math.min(status.length,Math.floor((phase*3%1)*65)));
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${height}" viewBox="0 0 ${w} ${height}">
  <defs><clipPath id="outer"><rect width="${w}" height="${height}" rx="12"/></clipPath><linearGradient id="veil"><stop offset="0" stop-color="${bg}"/><stop offset="${mobile?'.43':'.57'}" stop-color="${bg}"/><stop offset="${mobile?'.75':'.76'}" stop-color="${bg}" stop-opacity=".85"/><stop offset="1" stop-color="${bg}" stop-opacity="${h.paper?'.22':'.2'}"/></linearGradient></defs>
  <style>.sans{font-family:Arial,Helvetica,sans-serif}.mono{font-family:Consolas,'Courier New',monospace}</style>
  <g clip-path="url(#outer)"><rect width="${w}" height="${height}" fill="${bg}"/>
  <image x="${px}" y="0" width="${pw}" height="${height}" preserveAspectRatio="xMidYMid slice" href="${anime(h.character,phase,4000)}"/>
  <rect width="${w}" height="${height}" fill="url(#veil)"/>
  ${texture(w,height,fg)}
  <path d="M0 0h${w}M0 ${height}h${w}" stroke="${O}" stroke-width="8"/>
  <path d="M14 0v${height}m${w-28}-${height}v${height}" stroke="${fg}" stroke-opacity=".3" stroke-width="1.5"/>
  ${leaf(mobile?47:63,mobile?70:85,mobile?45:56,t,O)}
  <text x="${mobile?96:125}" y="${mobile?26:31}" class="mono" font-size="${mobile?9:10}" letter-spacing="2" fill="${h.paper?I:O}" opacity=".8">KONOHA / ${h.professional?'MISSION ARCHIVE':'SHINOBI FIELD NOTES'}</text>
  ${titles.map((line,i)=>`<text x="${mobile?94:122}" y="${mobile?(titles.length===1?77:59+i*31):76}" class="sans" font-size="${mobile?(h.professional?32:26):(h.title.length>32?32:35)}" font-style="italic" font-weight="900" letter-spacing="-.5" fill="${fg}">${esc(line)}</text>`).join('')}
  ${subs.map((line,i)=>`<text x="${mobile?96:125}" y="${subtitleY+i*23}" class="mono" font-size="${mobile?17:16}" fill="${fg}" opacity=".85">${esc(line)}</text>`).join('')}
  <path d="M${mobile?96:125} ${height-46}H${mobile?550:945}" stroke="${fg}" stroke-opacity=".18"/>
  <path d="M${(mobile?96:125)+phase*(mobile?370:710)} ${height-46}h50" stroke="${O}" stroke-width="2.5"/>
  <text x="${mobile?96:125}" y="${height-20}" class="mono" font-size="${mobile?11:12}" letter-spacing=".5" fill="${fg}" opacity=".75">&gt; ${esc(typed)}${!h.professional&&f%20<10?' ▌':''}</text>
  <text x="${w-28}" y="${height-17}" text-anchor="end" class="mono" font-size="10" fill="${fg}" opacity=".7">${h.character.toUpperCase().replace('-SMILE','')} / ${String(index+1).padStart(2,'0')}</text>
  </g></svg>`;
}
function hero(f,mobile){
  const t=f/20,phase=f/120,w=mobile?720:1200,h=mobile?860:520;
  const jokes=['99 clones. Same missing semicolon.','Talk-no-jutsu cannot fix TypeScript.','Must be the compiler. Obviously.'];
  const j=jokes[Math.floor(f/40)],typed=j.slice(0,Math.min(j.length,Math.floor((f%40)/20*32)));
  const scrollY=mobile?718:351,scrollW=mobile?660:625,x=mobile?30:50;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">
  <defs><clipPath id="outer"><rect width="${w}" height="${h}" rx="15"/></clipPath><linearGradient id="fade" ${mobile?'x1="0" y1="0" x2="0" y2="1"':''}><stop offset="0" stop-color="${I}"/><stop offset="${mobile?'.32':'.43'}" stop-color="${I}"/><stop offset="${mobile?'.5':'.68'}" stop-color="${I}" stop-opacity=".83"/><stop offset="1" stop-color="${I}" stop-opacity=".08"/></linearGradient><linearGradient id="bottom" x1="0" y1="0" x2="0" y2="1"><stop stop-color="${I}" stop-opacity="0"/><stop offset="1" stop-color="${I}"/></linearGradient></defs>
  <style>.sans{font-family:Arial,Helvetica,sans-serif}.mono{font-family:Consolas,'Courier New',monospace}</style>
  <g clip-path="url(#outer)"><rect width="${w}" height="${h}" fill="${I}"/>
  <image x="${mobile?50:480}" y="${mobile?285:0}" width="${mobile?670:720}" height="520" preserveAspectRatio="xMidYMid slice" href="${anime('naruto',phase,6000)}"/>
  <image x="${mobile?-110:210}" y="${mobile?300:0}" width="${mobile?500:640}" height="${mobile?400:520}" preserveAspectRatio="xMidYMid slice" opacity=".2" href="${anime('sasuke',phase,6000)}"/>
  <rect width="${w}" height="${h}" fill="url(#fade)"/>
  <rect y="${mobile?620:390}" width="${w}" height="${mobile?240:130}" fill="url(#bottom)"/>
  ${texture(w,h,P)}
  <path d="M0 3h${w}M0 ${h-3}h${w}" stroke="${O}" stroke-width="6"/>
  ${Array.from({length:16},(_,i)=>`<path d="M${(i*127+t*42)%w} ${40+i*41%h}l15-7" stroke="${O}" opacity=".14" stroke-width="1.5"/>`).join('')}
  <text x="${mobile?36:54}" y="${mobile?39:41}" class="mono" font-size="${mobile?11:12}" letter-spacing="3" fill="${O}">KONOHAGAKURE / DEVELOPER DOSSIER</text>
  <text x="${mobile?28:43}" y="${mobile?127:138}" class="sans" font-style="italic" font-weight="900" font-size="${mobile?78:90}" letter-spacing="-4" fill="${P}">WHATEVER<tspan fill="${O}">07</tspan></text>
  <text x="${mobile?36:54}" y="${mobile?167:176}" class="mono" font-size="${mobile?19:18}" letter-spacing="3" fill="${P}">ASUWATH KUMARESH</text>
  <text x="${mobile?30:48}" y="${mobile?249:263}" class="sans" font-style="italic" font-weight="900" font-size="${mobile?62:66}" fill="${O}">BELIEVE IT.</text>
  <text x="${mobile?35:54}" y="${mobile?294:310}" class="sans" font-weight="900" font-size="${mobile?31:35}" fill="${P}">THE BUILD FAILED AGAIN.</text>
  <g transform="translate(${x} ${scrollY})"><path d="M0 0h${scrollW}v104H0Z" fill="${P}"/><path d="M0 0v104m${scrollW} -104v104" stroke="${O}" stroke-width="12"/><path d="M18 12h${scrollW-36}M18 92h${scrollW-36}" stroke="${I}" stroke-opacity=".2"/>
  <text x="24" y="31" class="mono" font-size="11" letter-spacing="1.5" fill="${I}">FORBIDDEN TECHNIQUE: DEBUGGING</text>
  <text x="24" y="70" class="mono" font-size="${mobile?22:22}" fill="${I}">&gt; ${esc(typed)}${f%20<10?'▌':''}</text></g>
  ${leaf(mobile?636:1107,mobile?385:66,mobile?48:56,t,O)}
  <text x="${mobile?35:54}" y="${h-25}" class="mono" font-size="${mobile?10:12}" letter-spacing="1.5" fill="${P}" opacity=".65">NINJA WAY: SHIP. DEBUG. BLAME THE CACHE.</text>
  </g></svg>`;
}
function activity(f){
  const data=JSON.parse(fs.readFileSync(path.join(out,'activity-snapshot.json'),'utf8'));
  const days=data.calendar.weeks.flatMap(w=>w.contributionDays),active=days.filter(d=>d.contributionCount>0).length,max=Math.max(1,...days.map(d=>d.contributionCount));
  const langTotal=Object.values(data.languages).reduce((a,b)=>a+b,0);
  const langs=Object.entries(data.languages).slice(0,5).map(([name,n])=>`${name} ${(n/langTotal*100).toFixed(1)}%`).join(' / ');
  const cells=data.calendar.weeks.map((week,x)=>week.contributionDays.map(day=>`<rect x="${55+x*17}" y="${211+day.weekday*17}" width="13" height="13" rx="2" fill="${day.contributionCount?O:I}" opacity="${day.contributionCount?.25+day.contributionCount/max*.75:.09}"/>`).join('')).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420" viewBox="0 0 1200 420"><style>.sans{font-family:Arial,sans-serif}.mono{font-family:Consolas,monospace}</style><rect width="1200" height="420" rx="12" fill="${P}"/>
  <image x="920" y="170" width="280" height="210" opacity=".12" href="${anime('naruto-smile',f/80,4000)}"/>
  <path d="M0 3h1200M0 417h1200" stroke="${O}" stroke-width="6"/>
  <text x="52" y="55" class="sans" font-style="italic" font-weight="900" font-size="36" fill="${I}">VILLAGE ACTIVITY LOG</text>
  <text x="54" y="87" class="mono" font-size="16" fill="${I}" opacity=".7">SNAPSHOT: ${esc(data.updated)} / NUMBERS STAY PUT. THE SCANNER DOES NOT.</text>
  ${[[data.calendar.totalContributions,'CONTRIBUTIONS'],[data.repositories,'PUBLIC ORIGINAL REPOS'],[active,'ACTIVE DAYS'],[data.stars,'PUBLIC-REPO STARS']].map(([n,label],i)=>`<text x="${55+i*280}" y="151" class="sans" font-weight="900" font-size="44" fill="${I}">${n}</text><text x="${57+i*280}" y="178" class="mono" font-size="12" letter-spacing="1" fill="${I}" opacity=".7">${label}</text>`).join('')}
  ${cells}<rect x="${55+(f/80)*890}" y="207" width="15" height="126" fill="${O}" opacity=".15"/>
  <text x="55" y="366" class="mono" font-size="14" fill="${I}">${esc(langs)}</text>
  <text x="55" y="395" class="mono" font-size="12" fill="${I}" opacity=".65">Language share = public repository code bytes. Animation is decorative.</text>
  ${leaf(1126,64,53,f/20,O)}</svg>`;
}
const jobs=[];
for(const mobile of [false,true])jobs.push({name:mobile?'hero-mobile':'hero',count:120,render:f=>hero(f,mobile)});
for(const [index,h] of config.entries())for(const mobile of [false,true])jobs.push({name:'headings/'+h.id+(mobile?'-mobile':''),count:80,render:f=>heading(h,index,f,mobile)});
jobs.push({name:'activity',count:80,render:activity});
for(const job of jobs){
  if(process.argv.includes('--preview')){
    const target=path.join(out,job.name+'.png');fs.mkdirSync(path.dirname(target),{recursive:true});
    fs.writeFileSync(target,new Resvg(job.render(30),{font:fonts}).render().asPng());continue;
  }
  const dir=path.join(root,'.classic-frames/render',job.name);fs.mkdirSync(dir,{recursive:true});
  for(let f=0;f<job.count;f++){
    const png=new Resvg(job.render(f),{font:fonts}).render().asPng();
    fs.writeFileSync(path.join(dir,`${String(f).padStart(3,'0')}.png`),png);
    if(f===30){const target=path.join(out,job.name+'.png');fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,png);}
  }
  console.log('Rendered '+job.name);
}
