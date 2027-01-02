/* A discharge-driven illustration. Coordinates are artwork units, not a terrain survey.
   Draw the mountains once. Only the river layer animates. */
function headwatersScene(canvas, initialFlow) {
  const H=620, horizon=320;
  const ctx=canvas.getContext('2d');
  ctx.setTransform(canvas.width/680,0,0,canvas.height/320,-760*canvas.width/680,-300*canvas.height/320);
  const {min,max,floor,pow,sqrt,abs}=Math;
  let seed=375;
  function random(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
  const lerp=(a,b,t)=>a+(b-a)*t;
  const clamp=v=>max(0,min(1,v));
  const noiseTable=Float32Array.from({length:2048},()=>random()*2-1);
  function noise(x,y=0){
    const i=floor(x),j=floor(y),a=i+257*j,u=x-i,v=y-j;
    return lerp(lerp(noiseTable[a&2047],noiseTable[(a+1)&2047],u),
                lerp(noiseTable[(a+257)&2047],noiseTable[(a+258)&2047],u),v);
  }
  function line(points,color,width=1){
    ctx.strokeStyle=color;ctx.lineWidth=width;ctx.beginPath();
    for(const [x,y] of points)ctx.lineTo(x,y);
    ctx.stroke();
  }
  function shape(points,color){
    ctx.fillStyle=color;ctx.beginPath();
    for(const [x,y] of points)ctx.lineTo(x,y);
    ctx.closePath();ctx.fill();
  }
  function paint(gradient,stops){
    for(const [pos,col] of stops)gradient.addColorStop(pos,col);
    return gradient;
  }
  // A cubic spline in screen space traces the river from the distant valley to the foreground.
  const bends=[[1140,320],[1150,324],[1110,329],[1183,337],[1064,354],[1248,386],[988,455],[1162,545],[855,664]];
  function point(t){
    const i=min(bends.length-2,floor(t)),u=t-i;
    const a=bends[max(0,i-1)],b=bends[i],c=bends[i+1],d=bends[min(i+2,bends.length-1)];
    return b.map((v,k)=>v+.5*u*(c[k]-a[k]+u*(2*a[k]-5*v+4*c[k]-d[k]+u*(3*(v-c[k])+d[k]-a[k]))));
  }
  const rows=Array.from({length:321},(_,i)=>{
    const [x,y]=point(i/40),s=clamp((y-horizon)/300);
    return {x,y,w:1.35+127*pow(s,1.03),s};
  });
  function stream(i,offset,size){
    const {x,y,w,s}=rows[i];
    const a=rows[max(0,i-2)],b=rows[min(320,i+2)];
    const dx=b.x-a.x,dy=b.y-a.y;
    const turn=dx/Math.hypot(dx,dy*2.5);
    const t=offset*size*w;
    return [x+t*(1-.14*abs(turn)),y-turn*t*(.12-.035*s)];
  }
  function banks(size){
    const p=[];
    for(const side of [-1,1])for(let j=0;j<rows.length;j++){
      const i=side>0?rows.length-1-j:j;
      p.push(stream(i,side*(1+.036*noise(i*.31,side*23)),size));
    }
    return p;
  }
  const flecks=Array.from({length:205},()=>({
    pos:random(), offset:random()*1.94-.97, speed:.75+.55*random(),
    alpha:.2+random()*.4,length:1+random()**2*6
  }));
  const widthFor=flow=>.5*sqrt(flow/1000);
  function riverbed(flow){
    const size=widthFor(flow);
    const strip=paint(ctx.createLinearGradient(0,horizon,0,H),[[0,'#fff5ad'],[.09,'#ffbf96'],[.2,'#83e6df'],[.42,'#13bec7'],[.82,'#0995a9'],[1,'#06597d']]);
    shape(banks(size*1.15),'#0c4858');
    ctx.shadowBlur=7;ctx.shadowColor='#3bf8ffae';shape(banks(size),strip);ctx.shadowBlur=0;
    for(let k=-12;k<=12;k++){
      const off=k/12;
      line(rows.map((r,i)=>stream(i,off+noise(i/19,k)*.042,size)),abs(k)===12?'#adfffaaa':k%3?'#b1fffd35':'#06446955',k%3?1:1.8);
    }
  }
  function highlights(flow,clock){
    const size=widthFor(flow);
    ctx.lineCap='round';
    for (const f of flecks) {
      const phase=(f.pos+clock*f.speed)%1;
      const end=phase*319;
      const pts=[];
      for(let sample=max(0,end-f.length);sample<=end+.5;sample+=.5){
        const i=floor(sample),d=sample-i;
        const off=f.offset+.039*noise(sample/10,f.pos*30);
        const a=stream(i,off,size),b=stream(i+1,off,size);
        pts.push([lerp(a[0],b[0],d),lerp(a[1],b[1],d)]);
      }
      ctx.globalAlpha=f.alpha*clamp((phase-.06)*2);
      line(pts,f.pos>.21?'#e0fffa':'#003958',.35+1.55*phase*phase);
    }
    ctx.globalAlpha=1;
  }
  // Cache the ribbons at a steady flow. Only highlights move between day changes.
  const cache=document.createElement('canvas');
  cache.width=canvas.width;
  cache.height=canvas.height;
  const bed=cache.getContext('2d');
  let cachedFlow;
  function draw(flow,clock){
    ctx.clearRect(760,300,680,320);
    if(cachedFlow!==flow){
      riverbed(flow);
      bed.clearRect(0,0,cache.width,cache.height);
      bed.drawImage(canvas,0,0);
      cachedFlow=flow;
    } else {
      ctx.drawImage(cache,760,300,680,320);
    }
    highlights(flow,clock);
  }
  draw(initialFlow,0);
  return draw;
}
