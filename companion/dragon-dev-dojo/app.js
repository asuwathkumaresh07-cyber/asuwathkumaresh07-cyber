const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
const INK='#101827',PAPER='#FFF1D6',KI='#FF9F1C';
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const videos=all('[data-anime-video]'),video=$('#cast-video'),visibleVideos=new Set();let heroVisible=false,stageVisible=false;
function focusMotion(){
 for(const clip of videos){if(!reduced&&!document.hidden&&visibleVideos.has(clip)){if(clip.paused)clip.play().catch(()=>{})}else clip.pause()}
 window.energySound?.motion(!document.hidden&&((stageVisible&&!paused)||(!reduced&&videos.some(clip=>visibleVideos.has(clip)&&!clip.paused&&clip.readyState>=2))));
}
const footageObserver=new IntersectionObserver(entries=>{for(const entry of entries){if(entry.intersectionRatio>=.15)visibleVideos.add(entry.target);else visibleVideos.delete(entry.target)}heroVisible=visibleVideos.has(video);focusMotion()},{threshold:[0,.15,1]});
videos.forEach(clip=>{footageObserver.observe(clip);clip.addEventListener('playing',focusMotion);clip.addEventListener('loadeddata',focusMotion)});document.addEventListener('visibilitychange',focusMotion);
const canvas=$('#dragon-canvas'),ctx=canvas.getContext('2d'),wrap=$('.stage-wrap');
new IntersectionObserver(entries=>{stageVisible=entries[0].intersectionRatio>=.55;focusMotion()},{threshold:[0,.55,1]}).observe(wrap);
const dragonArt={fox:null};
const dragonArtReady=new Promise(resolve=>{const sprite=new Image();sprite.onload=()=>{dragonArt.fox=sprite;resolve({source:'generated-kurama'})};sprite.onerror=()=>resolve({source:'vector-fallback'});sprite.src='assets/kurama-body.png'});
let foxFacing=1;
const foxGrowth=eaten=>1+.55*eaten/(eaten+32);
let provider='github',snapshot=null,sim=null,pending=null,paused=reduced,guide=false,speed=1,progress=0,last=0,doneAt=0,mouse=null,panHold=0;
const OX=66,OY=97,PITCH=20;
const key=p=>p[0]+','+p[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const dirs=[[1,0],[0,1],[-1,0],[0,-1]];
const snapshots={};

function statistics(data){if(data.metrics)return data.metrics;const today=data.date,counts=data.submissions;let d=new Date(today+'T00:00:00Z'),current=0,longest=0,run=0,total=0,active=0;const day=dt=>dt.toISOString().slice(0,10);if(!counts[today])d.setUTCDate(d.getUTCDate()-1);while(counts[day(d)]){current++;d.setUTCDate(d.getUTCDate()-1)}for(let i=364;i>=0;i--){const at=new Date(today+'T00:00:00Z');at.setUTCDate(at.getUTCDate()-i);const n=counts[day(at)]||0;total+=n;if(n){active++;run++}else run=0;longest=Math.max(longest,run)}return {current,longest,active,total}}
async function loadProvider(name){provider=name;$('#stage-loading').hidden=false;$('#stage-loading').style.display='grid';all('[data-provider]').forEach(b=>{const chosen=b.dataset.provider===name;b.classList.toggle('selected',chosen);b.setAttribute('aria-pressed',String(chosen))});let data;let fresh=false;try{const url='https://raw.githubusercontent.com/asuwathkumaresh07-cyber/asuwathkumaresh07-cyber/main/assets/aot/live/'+name+'.json?t='+Math.floor(Date.now()/60000);const response=await fetch(url,{cache:'no-store'});if(!response.ok)throw new Error('Fetch failed');data=await response.json();if(!data.dragon)throw new Error('New route not published yet');fresh=true}catch{data=await(await fetch('data/'+name+'.json')).json()}if(provider!==name)return;data.metrics=statistics(data);snapshots[name]=data;snapshot=data;for(const metric of ['current','longest','active','total'])$('#'+metric).textContent=data.metrics[metric].toLocaleString();$('#total-label').textContent=name==='github'?'Contributions':'Submissions';$('#source-state').textContent=data.verification_status==='retained_snapshot'?'Saved GitHub snapshot (upstream empty) · '+data.username:(fresh?'Public activity · '+data.username:'Saved public snapshot · '+data.username);$('#fetched').textContent='Fetched '+data.fetched_at+' · UTC calendar';$('#stage-loading').style.display='none';reset()}
function reset(){if(!snapshot)return;foxFacing=1;const start=snapshot.dragon.spawn||snapshot.dragon.frames?.[0]?.head||[-1,3];sim={origin:[...start],body:[0,1,2].map(i=>[start[0]-i,start[1]]),trail:[[...start]],foods:new Map(snapshot.dragon.foods.map(f=>[[f.x,f.y].join(','),f])),initial:snapshot.dragon.foods.length,eaten:0,length:3,dir:[1,0],collision:false,steps:0};pending=chooseNext();progress=0;doneAt=0;updateUi();draw(performance.now())}
function neighbors(p){const ordered=[sim.dir,...dirs.filter(d=>!eq(d,sim.dir))];return ordered.map(d=>[p[0]+d[0],p[1]+d[1]]).filter(q=>q[0]>=-3&&q[0]<=snapshot.dragon.columns&&q[1]>=-1&&q[1]<=7)}
function pathTo(goals){const occupied=new Set(sim.body.slice(0,-1).map(key)),start=sim.body[0],queue=[start],previous=new Map([[key(start),null]]);let found=null;for(let i=0;i<queue.length;i++){const p=queue[i];if(goals.has(key(p))&&!eq(p,start)){found=p;break}for(const q of neighbors(p)){if(!occupied.has(key(q))&&!previous.has(key(q))){previous.set(key(q),p);queue.push(q)}}}if(!found)return null;const route=[];while(!eq(found,start)){route.push(found);found=previous.get(key(found))}return route.reverse()}
function safeMove(next){const future=sim.body.map(p=>[...p]),ate=sim.foods.has(key(next)),capacity=Math.ceil(3+(sim.eaten+(ate?1:0))*.22);if(future.some(p=>eq(p,next))&&!(eq(next,future.at(-1))&&future.length>=capacity))return false;future.unshift(next);while(future.length>capacity)future.pop();if(sim.foods.size===1&&ate)return true;const blocked=new Set(future.slice(0,-1).map(key)),tail=future.at(-1),queue=[next],seen=new Set([key(next)]);for(let i=0;i<queue.length;i++){const p=queue[i];if(eq(p,tail))return true;for(const q of neighbors(p))if(!blocked.has(key(q))&&!seen.has(key(q))){seen.add(key(q));queue.push(q)}}return false}
function chooseNext(){if(!sim||!sim.foods.size)return null;let route;if(guide&&mouse){const ordered=[...sim.foods.values()].sort((a,b)=>Math.hypot(a.x-mouse[0],a.y-mouse[1])-Math.hypot(b.x-mouse[0],b.y-mouse[1]));for(const f of ordered){route=pathTo(new Set([[f.x,f.y].join(',')]));if(route&&safeMove(route[0]))break}}else route=pathTo(new Set(sim.foods.keys()));if(route&&safeMove(route[0]))return route[0];route=pathTo(new Set([key(sim.body.at(-1))]));if(route&&safeMove(route[0]))return route[0];return neighbors(sim.body[0]).find(safeMove)||null}
function commitStep(){if(!pending)return false;const next=pending,old=sim.body[0];let ate=false;if(sim.foods.has(key(next))){sim.foods.delete(key(next));sim.eaten++;ate=true}sim.length=3+sim.eaten*.22;const capacity=Math.ceil(sim.length);const allowedTail=eq(next,sim.body.at(-1))&&sim.body.length>=capacity;if(sim.body.some(p=>eq(p,next))&&!allowedTail){sim.collision=true;pending=null;$('#dragon-status').textContent='Kurama resting. Replay to restart.';return false}sim.dir=[next[0]-old[0],next[1]-old[1]];if(sim.dir[0])foxFacing=Math.sign(sim.dir[0]);sim.body.unshift(next);while(sim.body.length>capacity)sim.body.pop();sim.trail.push(next);sim.steps++;pending=chooseNext();if(!pending)doneAt=performance.now();updateUi();if(ate)window.energySound?.chime(sim.eaten);return ate}
function updateUi(){$('#fed').textContent=sim.eaten;$('#food-total').textContent=sim.initial;$('#dragon-length').textContent=foxGrowth(sim.eaten).toFixed(2);$('#dragon-status').textContent=!sim.foods.size?'All active days eaten. Kurama approves.':guide?'Mouse guidance on. Empty cells stay empty.':'Kurama is seeking the nearest reachable active day.';$('#pause').textContent=paused?'Resume':'Pause';$('#guide').setAttribute('aria-pressed',String(guide));focusMotion()}
function routePoint(distance){
 const count=sim.trail.length+(pending?1:0),end=pending||sim.trail.at(-1),before=pending?sim.trail.at(-1):(sim.trail.at(-2)||[end[0]-1,end[1]]);
 const at=i=>{if(i<0)return[sim.origin[0]+i,sim.origin[1]];if(i<sim.trail.length)return sim.trail[i];if(i<count)return pending;return[end[0]+(end[0]-before[0])*(i-count+1),end[1]+(end[1]-before[1])*(i-count+1)]};
 const i=Math.floor(distance),t=distance-i,p=[at(i-1),at(i),at(i+1),at(i+2)];
 return [0,1].map(axis=>.5*(2*p[1][axis]+(-p[0][axis]+p[2][axis])*t+(2*p[0][axis]-5*p[1][axis]+4*p[2][axis]-p[3][axis])*t*t+(-p[0][axis]+3*p[1][axis]-3*p[2][axis]+p[3][axis])*t*t*t));
}
function trailPoint(lag){return routePoint(sim.steps+(pending?progress:0)-lag)}
function wavyPoint(lag){
 const travel=sim.steps+(pending?progress:0),p=trailPoint(lag),a=trailPoint(lag-.12),b=trailPoint(lag+.12);
 const dx=a[0]-b[0],dy=a[1]-b[1],m=Math.hypot(dx,dy)||1;
 const wave=.24*Math.min(1,lag/1.15)*Math.sin(Math.PI*2*(lag/3.4-travel/4.8));
 return[p[0]-dy/m*wave,p[1]+dx/m*wave];
}
function bodySection(lag){const p=pixel(wavyPoint(lag)),a=pixel(wavyPoint(Math.max(0,lag-.06))),b=pixel(wavyPoint(lag+.06)),dx=a[0]-b[0],dy=a[1]-b[1],m=Math.hypot(dx,dy)||1;return{p,n:[-dy/m,dx/m],angle:Math.atan2(dy,dx),r:6.5*Math.min(1,Math.max(0,(sim.length-lag)/.85))}}
const pixel=p=>[OX+p[0]*PITCH+7,OY+p[1]*PITCH+7];
function star(x,y,r){ctx.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?r*.42:r;const px=x+Math.cos(a)*rr,py=y+Math.sin(a)*rr;if(i===0)ctx.moveTo(px,py);else ctx.lineTo(px,py)}ctx.closePath();ctx.fill()}
function kuramaTailCenter(index,travel,t){
 const angle=Math.PI-.84+index*1.68/8,length=48+11*Math.sin(index/8*Math.PI)+(index%3)*2,bx=-44,by=-12+(index-4)*.42,dx=Math.cos(angle)*length,dy=Math.sin(angle)*length,nx=-Math.sin(angle),ny=Math.cos(angle),phase=travel*.48-index*.63,bend=(9+(index%2)*3)*Math.sin(index*1.08+.7),u=1-t;
 const p0=[bx,by],p1=[bx-15,by+(index-4)*.8],p2=[bx+dx*.68+nx*bend,by+dy*.68+ny*bend],p3=[bx+dx,by+dy];
 const x=u*u*u*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t*t*t*p3[0],y=u*u*u*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t*t*t*p3[1],wave=Math.sin(t*Math.PI*2.6-phase)*7.5*Math.sin(t*Math.PI*.8)*Math.pow(t,.7)+Math.sin(phase)*2*Math.pow(t,3);
 return[x+nx*wave,y+ny*wave];
}
function kuramaTail(index,travel){
 const left=[],right=[];
 for(let step=0;step<=20;step++){const t=step/20,[x,y]=kuramaTailCenter(index,travel,t),a=kuramaTailCenter(index,travel,Math.max(0,t-.008)),b=kuramaTailCenter(index,travel,Math.min(1,t+.008)),dx=b[0]-a[0],dy=b[1]-a[1],m=Math.hypot(dx,dy)||1,nx=-dy/m,ny=dx/m,r=(.22+2.5*(1-t)+3.6*Math.pow(Math.sin(Math.PI*t),.8))*(1+.035*Math.sin(t*Math.PI*8+index));left.push([x+nx*r,y+ny*r]);right.push([x-nx*r,y-ny*r])}
 return left.concat(right.reverse());
}

function drawFoxFallback(){
 ctx.fillStyle='#ff8a1f';ctx.strokeStyle='#632b14';ctx.lineWidth=1.1;const body=new Path2D('M-43-10Q-33-21-18-13L-9-17 0-14 5-18 5-6 12-1 8 6-3 8-13 3-18 11-27 11-32 4-40 9-48 9-46 1Z');ctx.fill(body);ctx.stroke(body);const legs=new Path2D('m-41 1-7 16h8l10-17m9 0 3 17h8l-2-18');ctx.fillStyle='#df671c';ctx.fill(legs);ctx.stroke(legs);const ears=new Path2D('M-6-12-7-23 1-15m1 2 7-9-2 16');ctx.fillStyle='#ff8a1f';ctx.fill(ears);ctx.stroke(ears);ctx.fillStyle='#f4e2b4';ctx.fill(new Path2D('m-5-10 7 5-7 2m1 5 10 1-8 4'));ctx.fillStyle='#251b1a';ctx.fill(new Path2D('m-1-8 5 1-3 3Z'));ctx.beginPath();ctx.arc(10,-1,1.6,0,Math.PI*2);ctx.fill();
}
function drawDragon(time){
 // The collision body remains a faint chakra trail; the creature is one upright fox.
 ctx.save();ctx.beginPath();sim.body.forEach((point,i)=>{const p=pixel(point);i?ctx.lineTo(...p):ctx.moveTo(...p)});ctx.strokeStyle='#ff8a1f2b';ctx.lineWidth=2.2;ctx.lineCap='round';ctx.setLineDash([2,4]);ctx.stroke();ctx.restore();
 const travel=sim.steps+(pending?progress:0),p=pixel(trailPoint(0)),facing=pending&&pending[0]!==sim.body[0][0]?Math.sign(pending[0]-sim.body[0][0]):foxFacing,scale=.70*PITCH/21*foxGrowth(sim.eaten);
 ctx.save();ctx.translate(...p);ctx.scale(facing*scale,scale);
 const paint=ctx.createLinearGradient(0,-43,0,17);paint.addColorStop(0,'#ffc369');paint.addColorStop(.45,'#ff8a1f');paint.addColorStop(1,'#b84e15');
 for(let index=0;index<9;index++){const points=kuramaTail(index,travel),n=points.length;ctx.beginPath();ctx.moveTo(...points[0]);for(let i=0;i<n;i++){const a=points[(i-1+n)%n],b=points[i],c=points[(i+1)%n],d=points[(i+2)%n];ctx.bezierCurveTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,...c)}ctx.closePath();ctx.fillStyle=paint;ctx.fill();ctx.strokeStyle='#632b14';ctx.lineWidth=1.05;ctx.lineJoin='round';ctx.stroke()}
 if(dragonArt.fox)ctx.drawImage(dragonArt.fox,-56,-24,68,34);else drawFoxFallback();ctx.restore();
 if(innerWidth<650&&performance.now()>panHold){const target=p[0]*canvas.clientWidth/canvas.width-wrap.clientWidth*.5;wrap.scrollLeft=Math.max(0,Math.min(wrap.scrollWidth-wrap.clientWidth,target))}
}
function draw(time){ctx.clearRect(0,0,1200,360);ctx.fillStyle='#14151a';ctx.fillRect(0,0,1200,360);if(!sim)return;ctx.fillStyle='#fff1d6aa';ctx.font='14px Space,Arial';ctx.fillText('KURAMA / NINE TAILS. REAL ACTIVE DAYS.',66,39);ctx.fillText(guide?'POINTER GUIDANCE':'KURAMA AUTOPILOT',875,39);for(let x=0;x<snapshot.dragon.columns;x++)for(let y=0;y<7;y++){ctx.fillStyle='#fff1d60d';ctx.fillRect(OX+x*PITCH,OY+y*PITCH,14,14)}for(const f of sim.foods.values()){const x=OX+f.x*PITCH+7,y=OY+f.y*PITCH+7;ctx.shadowColor='#ff9f1c88';ctx.shadowBlur=8;ctx.fillStyle=KI;ctx.beginPath();ctx.arc(x,y,6.4,0,Math.PI*2);ctx.fill();ctx.shadowBlur=0;ctx.fillStyle=INK;star(x,y,3.1)}if(mouse&&guide){const p=pixel(mouse);ctx.strokeStyle='#ff9f1c77';ctx.lineWidth=1;ctx.beginPath();ctx.arc(p[0],p[1],12+Math.sin(time/240)*2,0,Math.PI*2);ctx.stroke()}drawDragon(time);ctx.fillStyle='#fff1d688';ctx.font='14px Space,Arial';ctx.fillText('START',30,300);ctx.fillText(snapshot.dragon.from,66,329);ctx.textAlign='right';ctx.fillText(snapshot.dragon.to,1130,329);ctx.textAlign='left'}
function tick(time){if(last){const dt=Math.min(100,time-last);if(sim&&!paused&&stageVisible){if(pending){progress+=dt/(170/speed);while(progress>=1&&pending){progress-=1;commitStep()}}else if(doneAt&&time-doneAt>3200){reset()}}}last=time;if(stageVisible)draw(time);requestAnimationFrame(tick)}
function pointer(event){const r=canvas.getBoundingClientRect(),x=(event.clientX-r.left)*1200/r.width,y=(event.clientY-r.top)*360/r.height;mouse=[(x-OX-7)/PITCH,(y-OY-7)/PITCH];if(!sim)return;const near=[...sim.foods.values()].find(f=>Math.hypot(OX+f.x*PITCH+7-x,OY+f.y*PITCH+7-y)<11);const tooltip=$('#orb-tooltip');if(near){tooltip.hidden=false;tooltip.textContent=near.date+' · '+near.count+(provider==='github'?' contributions':' submissions');tooltip.style.left=Math.max(0,Math.min(wrap.clientWidth-190,event.clientX-wrap.getBoundingClientRect().left+12+wrap.scrollLeft))+'px';tooltip.style.top=Math.max(0,event.clientY-wrap.getBoundingClientRect().top-38)+'px'}else tooltip.hidden=true}
canvas.addEventListener('pointermove',pointer);canvas.addEventListener('pointerleave',()=>$('#orb-tooltip').hidden=true);canvas.addEventListener('pointerdown',event=>{pointer(event);guide=true;updateUi();panHold=performance.now()+3500});wrap.addEventListener('touchstart',()=>panHold=performance.now()+3500,{passive:true});
$('#pause').addEventListener('click',()=>{paused=!paused;if(!paused&&!pending)doneAt=performance.now();updateUi()});$('#replay').addEventListener('click',reset);$('#guide').addEventListener('click',()=>{guide=!guide;updateUi()});$('#step').addEventListener('click',()=>{paused=true;progress=0;commitStep();updateUi()});$('#speed').addEventListener('change',e=>speed=Number(e.target.value));all('[data-provider]').forEach(b=>b.addEventListener('click',()=>loadProvider(b.dataset.provider).catch(showError)));
function showError(error){$('#stage-loading').textContent="Could not load Kurama's activity log. Please reload.";$('#source-state').textContent='Data unavailable';console.error(error)}
if(innerWidth<650)$('#arena-note').textContent='The arena follows Kurama as he moves. Swipe to explore the calendar, or tap near an active chakra orb to guide him.';
window.__dojo={state:()=>sim,provider:()=>provider,artReady:dragonArtReady,fastForward(n=1000){paused=true;guide=false;let i=0;while(pending&&i++<n)commitStep();draw(performance.now());return {eaten:sim.eaten,total:sim.initial,length:sim.length,collision:sim.collision,steps:sim.steps}},reset,loadProvider};
const requestedProvider=new URLSearchParams(location.search).get('provider');
loadProvider(requestedProvider==='leetcode'?'leetcode':'github').catch(showError);requestAnimationFrame(tick);
