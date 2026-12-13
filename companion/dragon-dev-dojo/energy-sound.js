/* Original synthesized energy ambience. Audio is never created before a click. */
(()=>{
 let audio=null,master=null,analyser=null,enabled=false,motion=false,active=false,lastChime=0,chimes=0;
 const button=document.querySelector('#sound');
 function refresh(){
  active=enabled&&motion&&!document.hidden;
  if(master){const now=audio.currentTime;master.gain.cancelScheduledValues(now);master.gain.setTargetAtTime(active ? .38 : 0,now,.07)}
 }
 function initialize(){
  const Constructor=window.AudioContext||window.webkitAudioContext;
  if(!Constructor)throw Error('Audio is unavailable');
  audio=new Constructor({latencyHint:'interactive'});master=audio.createGain();master.gain.value=0;
  const limiter=audio.createDynamicsCompressor();limiter.threshold.value=-18;limiter.ratio.value=8;
  analyser=audio.createAnalyser();analyser.fftSize=256;
  master.connect(limiter);limiter.connect(analyser);analyser.connect(audio.destination);
  for(const [frequency,volume] of [[65.41,.065],[130.82,.025]]){
   const oscillator=audio.createOscillator(),gain=audio.createGain();oscillator.type='sine';oscillator.frequency.value=frequency;gain.gain.value=volume;
   oscillator.connect(gain);gain.connect(master);oscillator.start();
  }
  const buffer=audio.createBuffer(1,audio.sampleRate*2,audio.sampleRate),samples=buffer.getChannelData(0);let seed=731;
  for(let i=0;i<samples.length;i++){seed=(Math.imul(seed,1664525)+1013904223)|0;samples[i]=(seed/2147483648)*.22}
  const noise=audio.createBufferSource(),filter=audio.createBiquadFilter(),gain=audio.createGain();noise.buffer=buffer;noise.loop=true;
  filter.type='bandpass';filter.frequency.value=440;filter.Q.value=.65;gain.gain.value=.17;
  noise.connect(filter);filter.connect(gain);gain.connect(master);noise.start();
 }
 async function toggle(){
  try{
   if(!audio)initialize();enabled=!enabled;
   if(enabled)await audio.resume();refresh();
   button.textContent=enabled?'Sound: on':'Sound: off';button.setAttribute('aria-pressed',String(enabled));
   if(enabled)chime(0,true);else setTimeout(()=>{if(!enabled)audio.suspend().catch(()=>{})},250);
  }catch{enabled=false;active=false;button.textContent='Sound unavailable';button.disabled=true}
 }
 function chime(count,force=false){
  if(!audio||!enabled||(!active&&!force)||performance.now()-lastChime<110)return;
  lastChime=performance.now();chimes++;
  const now=audio.currentTime,oscillator=audio.createOscillator(),gain=audio.createGain();
  oscillator.type='sine';oscillator.frequency.setValueAtTime([392,440,523.25,587.33,659.25][count%5],now);
  gain.gain.setValueAtTime(0,now);gain.gain.linearRampToValueAtTime(.055,now+.012);gain.gain.exponentialRampToValueAtTime(.0001,now+.24);
  oscillator.connect(gain);gain.connect(master);oscillator.start(now);oscillator.stop(now+.25);
 }
 button.addEventListener('click',toggle);
 document.addEventListener('visibilitychange',refresh);
 window.energySound={motion(value){if(motion!==Boolean(value)){motion=Boolean(value);refresh()}},chime,state:()=>{let rms=0;if(analyser&&audio.state==='running'){const samples=new Float32Array(analyser.fftSize);analyser.getFloatTimeDomainData(samples);rms=Math.sqrt(samples.reduce((total,value)=>total+value*value,0)/samples.length)}return{enabled,active,context:audio?.state||'not-created',chimes,rms}}};
})();
