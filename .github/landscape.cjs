// Build the fixed artwork once so the browser only draws the flowing river.
// Run from the repository root with Node and @napi-rs/canvas installed.
const { createCanvas } = require('@napi-rs/canvas');
const fs = require('node:fs');
const canvas = createCanvas(2400,930);
canvas.getContext('2d').scale(1.5,1.5);
function landscape(canvas) {
  const W=1600,H=620, skyX=1150, horizon=321;
  const ctx=canvas.getContext('2d');
  const {min,max,floor,pow,cos,sin,sqrt,abs,PI}=Math;
  let seed=375;
  function random(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
  const lerp=(a,b,t)=>a+(b-a)*t;
  const clamp=v=>max(0,min(1,v));
  const noiseTable=Float32Array.from({length:65536},()=>random()*2-1);
  function noise(x,y=0){
    const i=floor(x),j=floor(y),a=i+257*j,u=x-i,v=y-j;
    return lerp(lerp(noiseTable[a&65535],noiseTable[(a+1)&65535],u),
                lerp(noiseTable[(a+257)&65535],noiseTable[(a+258)&65535],u),v);
  }
  function colorAt(stops,t) {
    const v=clamp(t)*(stops.length-1),i=min(stops.length-2,floor(v));
    return stops[i].map((k,j)=>Math.round(lerp(k,stops[i+1][j],v-i)));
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
  function circle(x,y,r,color){
    ctx.fillStyle=color;ctx.beginPath();ctx.arc(x,y,r,0,2*PI);ctx.fill();
  }
  function paint(gradient,stops){
    for(const [pos,col] of stops)gradient.addColorStop(pos,col);
    return gradient;
  }
  function glow(x,y,r,c){
    const g=ctx.createRadialGradient(x,y,0,x,y,r);
    g.addColorStop(0,c);g.addColorStop(1,c.slice(0,7)+'00');circle(x,y,r,g);
  }
  function sky(){
    ctx.fillStyle=paint(ctx.createLinearGradient(0,0,0,310),[
      [0,'#061325'],[.22,'#112d49'],[.42,'#375473'],[.6,'#a27a8a'],
      [.71,'#ed9682'],[.84,'#ffbf83'],[1,'#ffdfac']]);
    ctx.fillRect(0,0,W,H);
    for(let i=0;i<850;i++){
      const x=random()*W,y=random()*186;
      ctx.globalAlpha=(1-y/186)*(.25+random()*.7);
      const r=.15+random()**4*1.1;
      circle(x,y,r,'#efffff');
      if(r>1.11)glow(x,y,6,'#abe5ff55');
    }
    ctx.globalAlpha=1;
    glow(skyX,210,260,'#ffa25aa0');
    glow(skyX,196,165,'#ffb968cf');
    glow(skyX,188,79,'#ffecafbd');
    circle(skyX,188,49,paint(ctx.createLinearGradient(0,139,0,237),[[0,'#fffce4'],[1,'#ffcd86']]));
    for(let i=0;i<48;i++){
      const x=random()*W,y=90+random()*150,w=25+random()*155;
      const p=[[x-w,y]];
      for(let j=-9;j<=10;j++)p.push([x+w*j/10,y-(1-abs(j)/10)*(random()*4+3)]);
      p.push([x+w*.38,y+random()*4]);
      ctx.globalAlpha=(.03+random()*.19)*clamp((y-87)/100);
      shape(p,'#ffe3b3');
    }
    ctx.globalAlpha=1;
    for(let i=0;i<8;i++){
      const x=1020+random()*96,y=116+random()*34,r=1.4+random()*2.35;
      line([[x-r,y-r*.5],[x-r*.36,y-r*.39],[x,y],[x+r*.41,y-r*.48],[x+r,y-r*.63]],'#1c3046',.83);
    }
  }

  function level(points,x){
    let i=1;
    while (i<points.length-1&&x>points[i][0]) i++;
    const [a,b]=points[i-1], [c,d]=points[i];
    return lerp(b,d,clamp((x-a)/(c-a)));
  }
  // Draw successive folded rock faces from the snowy ridge down to the tree line.
  function massif(points,peak,snow,scale,phase){
    const lo=points[0][0], hi=points.at(-1)[0], dir=peak<skyX?1:-1;
    const colors=[[16,32,55],[42,65,95],[86,101,128],[179,115,121],[250,151,110]];
    const ice=[[71,102,138],[118,151,178],[179,200,211],[255,191,152],[255,236,197]];
    const ridge=[];
    for(let i=lo;i<=hi;i++)ridge.push(level(points,i));
    const facets=Array.from({length:2},(_,j)=>Array.from({length:48},(_,k)=>'rgb('+colorAt(j?ice:colors,k/47)+')'));
    const prev=new Float32Array(hi-lo+1).fill(H);
    for(let z=0;z<238;z+=1.25){
      const row=[];
      for(let x=lo;x<=hi;x++){
        const m=x-peak;
        const u=(m/(1+.0038*z)+peak+z*.19*dir);
        const k=max(0,min(hi-lo,floor(u)-lo));
        let y=ridge[k]+z*1.06+scale*(
          noise(u/42,phase+z/75)*15+noise(u/13,phase+z/31)*11+
          noise(u/5,phase+z/11)*5+noise(u/2,phase+z/6)*2.7+noise(x,phase+z)*1.8);
        row.push(y);
      }
      for(let x=lo;x<hi;x+=2){
        const i=x-lo,y=row[i],b=row[i+2];
        if(y>370||b>370)continue;
        const slope=(row[min(i+5,hi-lo)]-row[max(0,i-5)])/10;
        const large=(row[min(i+24,hi-lo)]-row[max(0,i-24)])/48;
        const face=dir*(slope*.7+large*.73+(b-y)*.22);
        const lit=clamp(.21+face*.27+.19*noise(x*.04,phase+z*.025));
        const cap=snow-y+noise(x/40,phase+z/32)*24+noise(x/6,phase+z/10)*13;
        const snowy=cap>abs(slope)*10+max(0,(y-prev[i]-2))*5;
        const intensity=clamp((lit+(snowy?.16:0))*clamp((335-y)/150));
        const color=facets[+snowy][Math.round(intensity*47)];
        ctx.fillStyle=color;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+2.25,b);
        ctx.lineTo(x+2.25,b+55);ctx.lineTo(x,y+55);ctx.fill();
        prev[i]=y;
      }
    }
  }
  function pine(x,y,h,c){
    const w=h*(.086+random()*.087);
    if(h<9){shape([[x-w,y],[x,y-h],[x+w,y]],c);return}
    ctx.fillStyle=c;ctx.fillRect(x-h*.012,y-h*.76,h*.024,h*.82);
    ctx.beginPath();
    for(const side of [-1,1]){
      ctx.moveTo(x,y-h);
      for(let j=1;j<=17;j++){
        const t=j/19,a=x+side*w*(.2+t)*(.54+random()*.53),b=y-h*(1-t);
        ctx.lineTo(a,b);ctx.lineTo(lerp(x,a,.49),b-h*.018);
      }
      ctx.lineTo(x,y-h*.23);
    }
    ctx.fill();
  }
  function range(knots,color,rough,trees=0){
    const phase=random()*144;
    const heights=[];
    for(let x=0;x<=W;x++){
      const h=level(knots,x)+rough*(noise(x/58,phase)*.6+noise(x/17,phase)*.35+
        noise(x/6,phase)*.22+noise(x/2,phase)*.12+random()*.06);
      heights.push([x,h]);
    }
    shape([...heights,[W,H],[0,H]],color);
    if(trees){
      for(let x=0;x<W;x+=max(.75,random()*trees*.14)){
        const y=heights[floor(x)][1];
        const span=trees*(.14+clamp(abs(x-skyX)/405));
        pine(x,y+span*.1,span*(.28+random()*.72),color);
      }
    }
  }
  function background(){
    sky();
    range([[0,190],[750,199],[961,143],[1090,216],[1128,204],[1172,217],[1290,180],[1600,197]],'#bc8283',17);
    range([[0,230],[960,210],[1060,182],[1120,242],[1167,226],[1219,193],[1340,196],[1600,230]],'#906d80',12);
    massif([[300,277],[558,193],[666,107],[697,141],[774,157],[810,114],[835,122],[916,55],[932,85],[949,90],[1014,176],[1031,163],[1100,225],[1182,274]],914,171,1,11);
    massif([[1030,295],[1155,239],[1201,226],[1273,155],[1305,165],[1389,89],[1408,108],[1423,101],[1491,174],[1540,151],[1600,172]],1389,187,.95,42);
    ctx.fillStyle=paint(ctx.createLinearGradient(0,188,0,328),[[0,'#e69b9b00'],[.78,'#fcb49399'],[1,'#f5a489ef']]);
    ctx.fillRect(0,188,W,160);
    range([[0,197],[649,160],[830,222],[880,219],[962,251],[1145,299],[1268,239],[1362,227],[1600,166]],'#475372',12,7);
    glow(1140,298,183,'#ffad8288');
    range([[0,250],[650,200],[755,247],[902,279],[1096,309],[1180,302],[1348,258],[1506,189],[1600,159]],'#234560',9,12);
    glow(1138,309,154,'#f89a7381');
    range([[0,247],[720,243],[850,298],[1034,315],[1166,325],[1280,312],[1433,260],[1600,215]],'#15364b',8,20);
    glow(1147,328,180,'#fdb7907c');
    range([[0,259],[555,165],[800,286],[960,324],[1067,333],[1144,327],[1220,331],[1387,302],[1600,271]],'#0c253b',5,27);
    const ground=paint(ctx.createLinearGradient(0,320,0,H),[[0,'#945d63'],[.09,'#4b5164'],[.24,'#183c50'],[.7,'#0b2437'],[1,'#081829']]);
    shape([[825,384],[913,351],[1011,339],[1070,335],[1132,320],[1156,320],[1200,331],[1287,338],[1345,353],[1610,407],[1610,620],[300,620]],ground);
    for(let i=0;i<2100;i++){
      const y=horizon+random()*300,x=1150+(random()-.5)*(y-horizon)*5.2;
      line([[x,y],[x+random()*28,y+random()]],random()>.5?'#93c9b619':'#06132740',random()*2);
    }
    range([[0,200],[585,223],[781,307],[864,350],[888,393],[935,406],[984,544],[1006,679],[1600,730]],'#0b2034',7,36);
    range([[0,800],[1110,774],[1199,483],[1284,435],[1316,369],[1356,338],[1441,308],[1600,266]],'#0a1e30',6,40);
  }

  function near(){
    for(let i=0;i<180;i++){
      const x=random()*175+847;
      pine(x,381+(x-930)*.2,5+random()*22,'#092032');
    }
    for(let i=0;i<210;i++){
      const x=random()*156+1294;
      pine(x,412-(x-1294)*.24,8+random()*21,'#091c2d');
    }
    range([[0,262],[504,309],[662,368],[735,413],[767,496],[804,592],[836,703],[1600,800]],'#061626',13,65);
    range([[0,840],[1140,743],[1332,498],[1454,422],[1600,322]],'#041829',14,89);
    for(let j=0;j<92;j++){
      const x=random()*360+440;
      pine(x,585-145*(780-x)/340,32+random()*128,'#051423');
    }
    for(let j=0;j<44;j++){
      const x=random()*239+1358;
      pine(x,600-60*(x-1366)/234,45+random()*156,'#041421');
    }
    pine(1520,612,292,'#03111c');pine(698,630,284,'#04121f');
  }
  background();
  near();
}

landscape(canvas);
fs.writeFileSync('docs/art/valley.webp',canvas.toBuffer('image/webp',91));
