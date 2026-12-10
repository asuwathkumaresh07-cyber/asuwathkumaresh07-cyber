// Render authored Canvas motion scenes in headless Chrome; encode GIF, WebP and MP4.
const fs=require('node:fs'),path=require('node:path'),{spawn,spawnSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),preview=path.join(root,'.preview'),out=path.join(root,'assets/aot/eren-motion');
const ffmpeg=spawnSync('python',['-c','import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())'],{encoding:'utf8',windowsHide:true}).stdout.trim();
const configs=JSON.parse(fs.readFileSync(path.join(__dirname,'motion_scenes.json'),'utf8'));
const jobs=[{id:'hero'},{id:'scout-id'},...configs].flatMap(scene=>[false,true].map(mobile=>({scene,mobile,id:scene.id+(mobile?'-mobile':'')})));
const only=process.argv.find(a=>a.startsWith('--only='))?.slice(7);const selected=only?jobs.filter(j=>j.id===only):jobs;
const check=process.argv.includes('--preview');
fs.mkdirSync(out,{recursive:true});
const chrome=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless','--disable-gpu','--hide-scrollbars','--no-first-run','--remote-debugging-port=9227','--user-data-dir='+path.join(preview,'motion-chrome')],{stdio:'ignore',windowsHide:true});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function encode(id,folder){const input=path.join(folder,'%04d.png');let r;
  const hero=id.startsWith('hero'),mobile=id.endsWith('-mobile');
  const webpFilter=hero?['-vf',`fps=15,scale=${mobile?600:1200}:-2:flags=lanczos`]:[];
  const gifFilter=hero?`fps=10,scale=${mobile?520:960}:-2:flags=lanczos,`:'';
  const formats=[['webp',[...webpFilter,'-c:v','libwebp_anim','-q:v',hero?'78':'87','-loop','0']],['gif',['-filter_complex',`[0:v]${gifFilter}split[a][b];[a]palettegen=max_colors=${hero?192:256}:stats_mode=diff[p];[b][p]paletteuse=dither=sierra2_4a:diff_mode=rectangle`,'-loop','0']],['mp4',['-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart']]];
  for(const [ext,args] of formats){r=spawnSync(ffmpeg,['-y','-v','error','-framerate','20','-i',input,...args,path.join(out,id+'.'+ext)],{encoding:'utf8',windowsHide:true});if(r.status!==0)throw new Error(id+' '+ext+': '+r.stderr)}
}
(async()=>{if(process.argv.includes('--encode-only')){for(const job of selected){encode(job.id,path.join(preview,'eren-motion-frames',job.id));console.log(job.id,'encoded existing frames')}chrome.kill();return}let target;for(let i=0;i<60;i++){try{target=await(await fetch('http://127.0.0.1:9227/json/new?about:blank',{method:'PUT'})).json();break}catch{await sleep(200)}}if(!target)throw new Error('Chrome unavailable');
const ws=new WebSocket(target.webSocketDebuggerUrl);await new Promise(r=>ws.addEventListener('open',r,{once:true}));let id=0;const pending=new Map();ws.addEventListener('message',e=>{const m=JSON.parse(e.data);if(pending.has(m.id)){const p=pending.get(m.id);pending.delete(m.id);m.error?p.reject(m.error):p.resolve(m.result)}});const send=(method,params={})=>new Promise((resolve,reject)=>{const n=++id;pending.set(n,{resolve,reject});ws.send(JSON.stringify({id:n,method,params}))});
await send('Page.enable');await send('Network.enable');await send('Network.setCacheDisabled',{cacheDisabled:true});await send('Page.navigate',{url:'http://127.0.0.1:8096/scripts/motion-stage.html?revision='+Date.now()});await sleep(600);let init=await send('Runtime.evaluate',{expression:'window.ready',awaitPromise:true,returnByValue:true});if(init.exceptionDetails)throw new Error(JSON.stringify(init.exceptionDetails));
for(const job of selected){if(process.argv.includes('--resume')&&['webp','gif','mp4'].every(ext=>{const p=path.join(out,job.id+'.'+ext);return fs.existsSync(p)&&fs.statSync(p).size>1000})){console.log(job.id,'already rendered');continue}const folder=path.join(preview,'eren-motion-frames',job.id);fs.mkdirSync(folder,{recursive:true});const count=check?1:120;for(let frame=0;frame<count;frame++){const result=await send('Runtime.evaluate',{expression:`window.renderFrame(${JSON.stringify(job.scene)},${frame/20},${job.mobile})`,awaitPromise:true,returnByValue:true});if(result.exceptionDetails)throw new Error(JSON.stringify(result.exceptionDetails));fs.writeFileSync(path.join(folder,String(frame).padStart(4,'0')+'.png'),Buffer.from(result.result.value,'base64'));}fs.copyFileSync(path.join(folder,'0000.png'),path.join(out,job.id+'-still.png'));if(!check)encode(job.id,folder);console.log(job.id,check?'preview':'GIF + WebP + MP4 complete');}
ws.close();chrome.kill();})().catch(e=>{console.error(e);chrome.kill();process.exitCode=1});
