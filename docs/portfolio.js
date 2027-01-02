// Derived from the 2012 records in urban-mobility-forecasting/data/hour.csv.
// Each row contains mean rentals for 00:00–23:00, excluding absent observations.
// Source and license are linked below the gallery.
const hourly = [[33.03,23.68,18.26,10.32,3.81,15.58,52.68,139.84,286.87,166.16,115.58,137.52,170.06,181.87,167.23,181.42,218.81,311.23,283.97,208.13,148.29,110.84,82.55,54.06],
  [37.45,20.66,16.03,6.74,2.59,15.17,60.59,190.41,353.1,196.41,125.79,150.28,195.24,196.45,172.14,193.21,242.52,362.07,331.76,232.17,165.45,132,99.34,59.52],
  [50.94,37.03,20.7,11.13,5.32,20.9,81.77,235.48,445.52,263.58,192.71,237.58,297.23,305.81,287.26,301.16,365.84,559.13,543.65,376.32,255.48,195.58,142.1,87],
  [55.4,33.4,23.1,12.48,5.21,19.83,86.2,254.13,458,290.67,232.63,279.23,329.67,333.17,330.5,342,413.27,613.77,564.27,408.97,275.67,202.33,148,96.17],
  [73.26,44.61,29.58,14.23,7.26,22.42,99.81,278.97,468.52,297.52,244.65,305.58,356.9,366.19,330.23,358.13,443.06,645.48,610.35,448.9,322.97,235.32,189.13,125.16],
  [82.27,48.93,31.9,15.7,10,30.3,121.33,341.2,508.4,311.43,258.83,303.87,365.33,364.07,351.5,346.87,437.2,680.7,633.5,488.83,380.93,290.3,217.67,139.93],
  [92.84,52.81,38.29,17.74,8.9,32,115.84,319.84,499.94,305.9,255.35,288.94,336.35,328.94,319.03,325.16,421.77,647.94,618.26,494.94,379.9,293.29,222.77,151.23],
  [82.32,49.35,31.45,14.68,9.52,31.1,121.32,336.65,537.61,330.45,264.74,303.55,368.9,356.35,329.19,348.94,457.13,724.74,679.52,515.29,378.52,286.26,214.77,147.1],
  [86.73,51.93,37.53,20.63,10.17,34.97,122.43,343.23,533.1,319.63,288.37,360.43,432.23,432.6,408.7,412.97,508.97,750.77,698.1,502.97,351.77,255,191.9,130.63],
  [76.73,49.66,31.48,14.76,9.45,32.38,116.52,323.14,556.97,331.31,259.52,322.31,401.07,375.73,362.13,389.23,492.7,712.93,608.43,415,306.57,222.13,176.17,123.33],
  [59.33,37.27,20.93,10.36,7.73,25.57,86.93,255.87,453.7,271.97,204.4,238.03,300.6,311.27,295.43,316.27,372.7,492.8,430.1,306.8,211.1,162.07,125.4,92.87],
  [44.71,31.9,20.74,10.03,6.67,20.1,66.9,189.71,359.81,211.77,154.23,196.84,247.58,247.23,235.77,250.87,298.16,375.97,333.1,233.1,164.94,129.9,93.19,68.06]];
const months = 'January February March April May June July August September October November December'.split(' ');
const surface = document.querySelector('#surface');
const slider = document.querySelector('#month');
const NS = 'http://www.w3.org/2000/svg';

function add(tag, attrs, parent=surface) {
  const node = document.createElementNS(NS, tag);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
  parent.appendChild(node);
  return node;
}

// Project each month on a diagonal and scale height by the hourly mean.
function point(hour, month, value=0) {
  return [168 + hour*23 - month*13, 211 + hour*1.45 + month*11 - value*.372];
}

function ridge(values, month) {
  // Horizontal tangents at extrema keep the curves inside the observed range.
  const points = values.map((v, i) => point(i, month, v));
  let path = 'M'+points[0];
  for (let i=1; i<points.length; i++) {
    const [x,y] = points[i-1], [u,v] = points[i];
    path += ' C'+[x+10,y,u-10,v,u,v];
  }
  return path;
}

function buildChart() {
  const defs = add('defs', {});
  const glow = add('radialGradient',{id:'glow'},defs);
  add('stop',{offset:'0%', 'stop-color':'#abfff0'},glow);
  add('stop',{offset:'100%', 'stop-color':'#2dffdd','stop-opacity':0},glow);
  for (let h=0; h<24; h++) {
    const [x,y]=point(h,11);
    add('path',{d:'M'+point(h,0)+' L'+[x,y],stroke:'#4e5473','stroke-width':.7});
    if (h%4===0 || h===23) {
      add('text',{x,y:y+30,'font-size':18,fill:'#bfc8df','text-anchor':'middle'}).textContent=
        (h%12 || 12)+(h<12?'am':'pm');
    }
  }
  for(let m=0;m<12;m++) {
    add('path',{d:'M'+point(0,m)+' L'+point(23,m),stroke:'#747da5','stroke-width':.5});
  }
  // Extra contours interpolate between the twelve measured monthly profiles.
  for(let k=0;k<=88;k++) {
    const m=k/8, j=Math.floor(m), f=m-j;
    const row=hourly[j].map((v,i)=>v+(hourly[Math.ceil(m)][i]-v)*f);
    const color='hsl('+(176+9.8*m)+' 94% '+(61+1.2*m)+'%)';
    const path=ridge(row,m);
    if(k%8===0) {
      add('path',{d:path+' L'+point(23,m)+' L'+point(0,m)+'Z',fill:'#0a0c20',opacity:.51});
    }
    add('path',{d:path,fill:'none',stroke:color,'stroke-width':k%8===0?1.7:1,opacity:k%8===0?.95:.51});
  }
  for(let h=0;h<24;h++) {
    const d=hourly.map((row,i)=>point(h,i,row[h])).join(' L');
    add('path',{d:'M'+d,stroke:'#e0ebff',opacity:.22,fill:'none','stroke-width':.9});
  }
}

const focusLine = document.createElementNS(NS,'g');
function selectMonth() {
  const m = slider.valueAsNumber-1, values = hourly[m];
  const high = Math.max(...values), time = values.indexOf(high);
  const [x,y] = point(time,m,high);
  focusLine.replaceChildren();
  const d = ridge(values,m);
  const foot = point(time,11);
  add('path',{d:'M'+[x,y]+' L'+point(time,m)+' L'+foot,stroke:'#b6fff1',
    'stroke-dasharray':'4 5',opacity:.68,fill:'none','stroke-width':1.5},focusLine);
  add('circle',{cx:foot[0],cy:foot[1],r:4,fill:'#a2fff0'},focusLine);
  add('path',{d,fill:'none',stroke:'#0a1827','stroke-width':6,opacity:.8},focusLine);
  add('path',{d,fill:'none',stroke:'#90ffe6','stroke-width':3.3},focusLine);
  values.forEach((v,i)=>{
    const [cx,cy] = point(i,m,v);
    add('circle',{cx,cy,r:2.8,fill:'white'},focusLine);
  });
  add('circle',{cx:x,cy:y,r:21,fill:'url(#glow)'},focusLine);
  add('circle',{cx:x,cy:y,r:6,fill:'white'},focusLine);
  const tagY=Math.max(25,y-31);
  add('path',{d:'M'+[x+6,y-6]+' L'+[x+31,tagY]+'h14',stroke:'#a3ffe9',fill:'none','stroke-width':1.6},focusLine);
  add('rect',{x:x+45,y:tagY-20,width:57,height:36,rx:5,fill:'#0c1122',opacity:.95},focusLine);
  add('text',{x:x+52,y:tagY+7,fill:'#ecfffa','font-size':26,'font-weight':'bold'},focusLine).textContent=Math.round(high);
  slider.style.setProperty('--pos',(m/11*100)+'%');
  slider.setAttribute('aria-valuetext',months[m]+' 2012');
  document.querySelector('#period').textContent=months[m]+' 2012';
  document.querySelector('#peak').textContent='Peak avg. '+Math.round(high)+' rentals at '+(time%12 || 12)+(time<12?' am':' pm');
}

buildChart();
surface.appendChild(focusLine);
selectMonth();
slider.addEventListener('input',selectMonth);
document.querySelector('.scrub').hidden=false;

const views=document.querySelector('.views');
views.hidden=false;
views.querySelectorAll('button').forEach(btn=>btn.addEventListener('click',()=>{
  document.querySelectorAll('.work').forEach(group=>group.classList.toggle('list',btn.id==='list'));
  for (const b of views.querySelectorAll('button')) b.setAttribute('aria-pressed',String(b===btn));
}));

// The retrospective example stays available offline. Live scores use a separate page.
const replay=JSON.parse(document.getElementById('example').textContent);
const river=document.getElementById('riverPlot');
const reveal=document.getElementById('reveal');
function drawRiver(){
  river.replaceChildren();
  const shown=reveal.getAttribute('aria-pressed')==='true';
  const mobile=river.clientWidth<460;
  const w=mobile?370:570, h=mobile?246:258, left=44, right=w-24, bottom=h-35;
  river.setAttribute('viewBox','0 0 '+w+' '+h);
  const x=i=>left+(right-left)*i/13;
  const y=v=>bottom-(bottom-30)*v/1050;
  function plot(tag,attributes,label){
    const el=document.createElementNS(NS,tag);
    for(const [key,value] of Object.entries(attributes))el.setAttribute(key,value);
    if(label!=null)el.textContent=label;
    river.appendChild(el);
  }
  function label(a,b,str,anchor='middle',fill='#c6d7e3'){
    plot('text',{x:a,y:b,fill,'text-anchor':anchor,'font-size':mobile?13:14},str);
  }
  const rule=(a,b,c,d,color,dash='none')=>plot('line',{x1:a,y1:b,x2:c,y2:d,stroke:color,'stroke-dasharray':dash});
  plot('rect',{x:x(6.5),y:23,width:x(8.5)-x(6.5),height:bottom-23,fill:'#ffffff',opacity:.065});
  for(const v of [0,250,500,750,1000]){
    rule(left,y(v),right,y(v),'#354758');
    label(left-7,y(v)+5,String(v),'end');
  }
  label(left,14,'ft³/s','start');
  label(x(7.5),14,'2-day lag');
  label(x(11),14,'Forecast');
  for(const [i,d] of [[0,'May 28'],[6,'Jun 3'],[9,'Jun 6'],[13,'Jun 10']])label(x(i),bottom+22,d);
  rule(left,y(replay.threshold),right,y(replay.threshold),'#a9bcca','4 5');
  label(left+4,y(replay.threshold)-8,'90th percentile','start');
  function line(values,start,color,dash='none'){
    const pts=values.map((v,i)=>[x(start+i),y(v)]);
    plot('polyline',{points:pts.map(p=>p.join(',')).join(' '),stroke:color,'stroke-width':2.7,fill:'none','stroke-dasharray':dash});
    for(const [cx,cy] of pts)plot('circle',{cx,cy,r:3.6,fill:color});
  }
  line(replay.history,0,'#f7fcff');
  line(replay.trees.flow,9,'#89f0db');
  line(replay.shared.flow,9,'#ffb479','6 4');
  if(shown)line(replay.observed,9,'#f7fcff');
  river.setAttribute('aria-label','Poudre daily mean flow. June 3 reading 115 cubic feet per second. June 8 forecasts were 180 for local trees and 341 for the shared Transformer.'+(shown?' The June 8 reading was 987.':''));
}
reveal.hidden=false;
reveal.addEventListener('click',()=>{
  const show=reveal.getAttribute('aria-pressed')!=='true';
  reveal.setAttribute('aria-pressed',String(show));
  reveal.textContent=show?'Hide readings':'Reveal readings';
  document.getElementById('finding').textContent=show?
    'June 8 reached 987 ft³/s. Trees predicted 180 and the shared Transformer predicted 341. Both missed the rise.':
    'The highest five-day prediction was 411 ft³/s. The historical threshold was 542.3 ft³/s.';
  drawRiver();
});
drawRiver();
window.addEventListener('resize',drawRiver);
// scrub the daily observations or toggle between the archived model estimates
(() => {
  const byId=id=>document.getElementById(id);
  const flowData=JSON.parse(byId('june').textContent);
  const buttons=[...document.querySelectorAll('[data-flow]')];
  const slider=byId('date'), play=byId('play'), motion=byId('motion');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const initialFlow=flowData[Number(slider.defaultValue)-1];
  const draw=headwatersScene(byId('current'),initialFlow);
  const names={observed:'Observed',trees:'Local trees',shared:'Shared Transformer'};
  const mediaIcons={
    play:'<path d="M5 2v14l11-7Z"/>',
    pause:'<path d="M5 3v12M13 3v12" fill="none" stroke="currentColor" stroke-width="3"/>'
  };
  let mode='observed', target=initialFlow, flow=target;
  let moving=!reduced.matches, visible=true, raf=0, last=0, clock=0, timer;
  function animate(time) {
    raf=0;
    if(!visible || document.hidden) return;
    if(time-last>=32 || !last) {
      const dt=Math.min(.075,(time-last)/1000);
      if(moving)clock+=dt*(.015+.017*Math.sqrt(flow/1000));
      flow+= (target-flow)*(1-Math.exp(-dt*7));
      if(Math.abs(flow-target)<.5 || reduced.matches || !moving)flow=target;
      draw(flow,clock);
      last=time;
    }
    if(moving || flow!==target) start();
  }
  function start(){
    if(!raf && visible && !document.hidden) raf=requestAnimationFrame(animate);
  }
  function icon(btn,running,action){
    btn.querySelector('svg').innerHTML=running?mediaIcons.pause:mediaIcons.play;
    btn.title=action;
    btn.setAttribute('aria-label',action);
  }
  function setMotion(on){
    moving=on;
    icon(motion,on,on?'Pause river animation':'Animate river');
    start();
  }
  let paused=false;
  function stop(){
    clearInterval(timer);
    timer=null;
    paused=false;
    icon(play,false,'Play ten-day replay');
  }
  function render(){
    const day=+slider.value;
    if(day<6)mode='observed';
    const date='June '+day;
    byId('when').textContent=date+', 2024';
    const values={observed:flowData[day-1],trees:replay.trees.flow[day-6],shared:replay.shared.flow[day-6]};
    for(const b of buttons){
      const key=b.dataset.flow;
      b.disabled=values[key]==null;
      b.querySelector('b').textContent=values[key]??'—';
      b.setAttribute('aria-pressed',String(mode===key));
      b.title=b.disabled?'Forecasts start June 6':'Show '+names[key]+' flow in the river';
    }
    target=values[mode];
    slider.setAttribute('aria-valuetext',date+', 2024. Observed '+values.observed+' cubic feet per second.');
    byId('statusFlow').textContent=(day<6?'Forecasts begin June 6':names[mode]+' · '+target+' ft³/s')+'  ·  '+(day<6?'Observed '+target+' ft³/s':'Pick a flow to compare');
    const points=flowData.map((value,i)=>[i*100,70-60*value/1000]);
    const path=points.map(p=>p.join(',')).join(' ');
    const [x,y]=points[day-1];
    byId('spark').innerHTML='<defs><linearGradient id="wet" x2="0" y2="1"><stop stop-color="#59e7dd" stop-opacity=".39"/><stop offset="1" stop-color="#59e7dd" stop-opacity=".015"/></linearGradient></defs>'+
      '<polygon points="0,80 '+path+' 900,80" fill="url(#wet)"/>'+
      '<polyline points="'+path+'" stroke="#74e9dc" stroke-width="2" fill="none" vector-effect="non-scaling-stroke"/>'+
      '<path d="M'+x+' 1V80" stroke="#e7fffc" vector-effect="non-scaling-stroke"/>'+
      points.map(([a,b],i)=>'<path d="M'+a+' '+b+'h.01" stroke="'+(day-1===i?'white':'#7ff4e4')+'" stroke-linecap="round" stroke-width="'+(day-1===i?10:4)+'" vector-effect="non-scaling-stroke"/>').join('');
    document.querySelectorAll('.scrubDates span').forEach((s,i)=>s.classList.toggle('picked',i===day-1));
    if(!moving||reduced.matches){flow=target;draw(flow,clock)}
    start();
  }
  play.onclick=()=>{
    if(timer){
      stop();
      paused=true;
      icon(play,false,'Resume ten-day replay');
      return;
    }
    mode='observed';
    if(!paused)slider.value=1;
    paused=false;
    render();
    icon(play,true,'Pause ten-day replay');
    timer=setInterval(()=>{
      // Show the last reading for a full interval before returning to low flow.
      if(slider.value===slider.max){
        stop();
        slider.value=slider.min;
      }else slider.stepUp();
      render();
    },1050);
  };
  buttons.forEach(b=>b.onclick=()=>{stop();mode=b.dataset.flow;render()});
  slider.oninput=()=>{stop();render()};
  motion.onclick=()=>setMotion(!moving);
  if('IntersectionObserver' in window)new IntersectionObserver(([entry])=>{
    visible=entry.isIntersecting;
    if(visible) start();
  }).observe(byId('replay'));
  document.addEventListener('visibilitychange',()=>{
    if(document.hidden)stop();else start();
  });
  reduced.addEventListener('change',()=>setMotion(!reduced.matches));
  document.querySelector('.numbers').addEventListener('toggle',drawRiver);
  document.querySelector('.transport').hidden=false;
  motion.hidden=false;
  slider.value=slider.defaultValue;
  setMotion(moving);
  render();
})();
