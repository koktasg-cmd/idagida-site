{// Balık sürüsü (WebGL). Bölümler data-s ile seçer: 0 halka, 1 çipura, 2 levrek, 3 granyöz, 4 kalkan, 5 serbest, 6 İDA

const $=i=>document.getElementById(i);
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,tes=$('tesis');
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
let state=0,depth=0;const secs=[...document.querySelectorAll('[data-s]')];
const onScroll=()=>{const H=innerHeight;depth=clamp(scrollY/(H*4),0,1);
 if(tes&&!calm){const r=tes.getBoundingClientRect(),p=clamp((H*.3-r.top)/(H*.88),0,1),e=p*p*(3-2*p);
 tes.style.setProperty('--p',e);tes.style.setProperty('--o',clamp((p-.72)/.28,0,1))}
 for(const s of secs){const b=s.getBoundingClientRect();if(b.top<H*.55&&b.bottom>H*.55)state=+s.dataset.s}};

addEventListener('scroll',onScroll,{passive:true});

// Tür seçici: tıklayınca sürü o balığa dönüşür, dokunulana kadar kendiliğinden ilerler
const ur=$('urunler');if(ur){const tur=[...ur.children];let otoTur=0;
const sec=k=>{tur.forEach((a,i)=>{a.classList.toggle('on',i===k);a.querySelector('button').setAttribute('aria-expanded',i===k)});ur.dataset.s=k+1;onScroll()};
tur.forEach((a,i)=>a.querySelector('button').addEventListener('click',()=>{clearInterval(otoTur);sec(i);if(calm)dispatchEvent(new Event('scroll'))}));
if(!calm)otoTur=setInterval(()=>{if(state===+ur.dataset.s&&!document.hidden)sec(state%4)},6000);}

// Balık şekilleri: 340x170 tuval, [yol, renk] ; renk yoksa siler
const P=(d,c)=>[new Path2D(d),c],C=(x,y,r,c)=>{const p=new Path2D;p.arc(x,y,r,0,7);return[p,c]},L=(d,w,c)=>[new Path2D(d),c,w];
const SH=[null,
[P('M92 42C125 6 200 14 240 66L225 74 100 52Z','#7fa9c9'),P('M185 130c18 22 34 20 42 14l4-28z','#7fa9c9'),P('M112 134c10 18 24 16 30 6v-12z','#7fa9c9'),P('M255 82 318 34c-14 34-14 66 0 100Z','#8db6d4'),P('M18 94C42 44 110 22 176 36c44 9 74 34 94 48-22 20-52 42-104 50C100 144 46 130 18 94Z',['#9fc3de','#f2f8ff','#ffffff']),P('M50 62c8-9 18-15 30-20 5 11 5 21 0 32-12 2-22-2-30-12Z','#ffc42e'),L('M106 40c-15 28-15 64 2 96',5),P('M106 60c10 1 15 11 10 21-9 0-15-9-10-21Z','#1b2c6b'),L('M118 66c50-16 100-4 144 17',2.5),P('M118 94c26-6 42 4 50 18-20 4-40 0-50-18Z','#8db6d4'),C(66,86,12),C(66,86,5.5,'#ffffff'),L('M16 97c14 6 26 6 38 2',4)],
[P('M108 58c14-34 40-34 66 2ZM184 60c14-26 34-22 50 10Z','#7fa9c9'),P('M188 114c10 20 24 20 34 12l2-20zM112 118c8 18 22 18 30 12v-14z','#7fa9c9'),P('M262 86 322 48c-12 26-12 50 0 78Z','#8db6d4'),P('M14 92C50 60 110 48 168 54c50 5 82 20 108 32-26 14-58 28-108 32C108 124 50 120 14 92Z',['#7fa9c9','#e9f3fd','#ffffff']),L('M94 56c-11 20-11 44 2 64',5),L('M102 76c60-10 112-4 166 10',2.5),P('M104 90c24-4 38 4 44 14-18 4-36 0-44-14Z','#8db6d4'),C(60,80,11),C(60,80,5,'#ffffff'),L('M13 95c14 6 28 6 42 0',4)],
[P('M96 52c14-34 36-32 52 0ZM150 52c30-24 72-14 100 24l-20 6Z','#c9a878'),P('M190 122c8 18 18 20 28 10l2-16zM104 128c8 20 22 20 30 10v-12z','#ffb93b'),P('M262 88 310 58c16 18 16 44 0 62Z','#c9a878'),P('M12 92C34 56 96 42 160 46c56 4 90 26 116 42-26 16-62 34-116 38C96 132 36 124 12 92Z',['#b9ab98','#f7efe2','#ffffff']),L('M96 48c-13 24-13 54 4 82',5),L('M106 70c54-10 110-2 164 18',3),P('M106 92c26-6 40 4 46 16-20 4-38 0-46-16Z','#ffb93b'),C(56,78,11),C(56,78,5,'#ffffff'),L('M12 96c16 8 34 8 48 0',5,'#ffb93b')],
[P('M40 78C80 8 150-8 254 72l-8 26C150 182 80 164 40 98Z','#a98b5e'),P('M250 74c24-4 44-14 60-12 8 14 8 34 0 48-18 2-40-8-60-14Z','#b99a6b'),P('M24 88C60 36 110 18 160 22c50 6 82 40 100 66-18 28-50 60-100 64C110 154 60 140 24 88Z',['#e0c593','#cfae78','#b08c57']),...[[118,52,6],[150,40,5],[186,58,7],[218,82,5],[196,112,7],[156,130,6],[120,120,5],[164,74,5],[140,96,6]].map(a=>C(...a,'#fff6df')),...[[136,68,6],[174,94,7],[132,108,5],[206,66,5],[180,132,5],[220,104,5]].map(a=>C(...a)),L('M98 50c12 22 12 54 0 76',4),L('M108 86c50-4 96-2 146 0',2.5),C(68,64,12),C(68,64,6,'#ffffff'),C(64,102,12),C(64,102,6,'#ffffff')]];
const K=3,oc=document.createElement('canvas');oc.width=340*K;oc.height=170*K;const ox=oc.getContext('2d',{willReadFrequently:true});
const N=innerWidth<800?3600:8000,rnd=Math.random;
// Şekli N noktaya örnekler: x,y (-.5..5), r,g,b
const sample=paint=>{ox.setTransform(1,0,0,1,0,0);ox.clearRect(0,0,oc.width,oc.height);ox.setTransform(K,0,0,K,0,0);paint();ox.globalCompositeOperation='source-over';
 const d=ox.getImageData(0,0,oc.width,oc.height).data,hit=[];for(let i=3,j=0;i<d.length;i+=4,j++)if(d[i]>140)hit.push(j);
 const o=new Float32Array(N*5),w=oc.width;for(let i=0;i<N;i++){const j=hit[Math.min(hit.length-1,(i+rnd())*hit.length/N|0)]||0;o.set([(j%w+rnd())/w-.5,((j/w|0)+rnd()-oc.height/2)/w,d[j*4]/255,d[j*4+1]/255,d[j*4+2]/255],i*5)}
 // karıştır
 for(let i=N-1;i;i--){const k=(rnd()*(i+1)|0)*5,a=o.slice(i*5,i*5+5);o.copyWithin(i*5,k,k+5);o.set(a,k)}return o};
const fishPts=s=>sample(()=>{for(const[p,c,w]of s){ox.globalCompositeOperation=c?'source-over':'destination-out';let f=c||'#000';if(Array.isArray(c)){f=ox.createLinearGradient(0,30,0,140);c.forEach((k,i)=>f.addColorStop(i/2,k))}
 if(w){ox.lineWidth=w;ox.lineCap='round';ox.strokeStyle=f;ox.stroke(p)}else{ox.fillStyle=f;ox.fill(p)}}});
const pts=SH.map(s=>s&&fishPts(s));
const word=()=>{pts[6]=sample(()=>{ox.fillStyle='#ffffff';ox.textAlign='center';ox.textBaseline='middle';ox.font='900 128px Archivo,Arial,sans-serif';try{ox.fontStretch='expanded'}catch{}ox.fillText('İDA',170,96,320)})};word();
document.fonts?.load('900 128px Archivo','İDA').then(word).catch(()=>{});

// WebGL
const cv=$('sea'),gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'high-performance'});
if(gl){
const mk=(v,f)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(p,h)}gl.linkProgram(p);return p};
const bg=mk('attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0.,1.);}',
`precision highp float;varying vec2 v;uniform float t,d,r;
void main(){vec3 top=mix(vec3(.10,.52,.84),vec3(.07,.12,.42),d),mid=mix(vec3(.04,.23,.52),vec3(.055,.05,.26),d),low=mix(vec3(.04,.08,.30),vec3(.045,.035,.19),d);
vec3 c=v.y>.5?mix(mid,top,pow((v.y-.5)*2.,1.5)):mix(low,mid,v.y*2.);
vec2 q=vec2((v.x-.62)*r,v.y-1.35);float a=atan(q.x,-q.y),l=length(q);
float s=.5+.5*sin(a*17.+t*.23+sin(a*7.-t*.17)*1.6);s*=.55+.45*sin(a*41.-t*.31);s=max(s,0.);
c+=vec3(.35,.62,.8)*s*s*smoothstep(1.35,.3,l)*mix(.42,.12,d);
float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5);gl_FragColor=vec4(c+(n-.5)/160.,1.);}`);
const fp=mk('attribute vec4 a;attribute vec4 b;uniform vec2 s;uniform float k;varying vec4 c;varying float g,ph;void main(){c=vec4(b.rgb,1.);g=a.z;ph=b.a;gl_Position=vec4(a.x/s.x*2.-1.,1.-a.y/s.y*2.,0.,1.);gl_PointSize=a.w*k;}',
`precision mediump float;varying vec4 c;varying float g,ph;uniform float t;
void main(){vec2 p=(gl_PointCoord-.5)*2.;float a=cos(g),b=sin(g);p=vec2(a*p.x+b*p.y,-b*p.x+a*p.y);
p.y+=sin(t*9.+ph*40.-p.x*2.5)*.07*(1.-p.x);
float w=.27*sqrt(max(0.,1.-pow((p.x-.22)/.72,2.)));float body=smoothstep(.07,-.03,abs(p.y)-w)*step(-.5,p.x);
float tail=step(p.x,-.38)*step(-.95,p.x)*smoothstep(.07,-.03,abs(p.y)-(-p.x-.36)*.55);
float m=max(body,tail);if(m<.05)discard;
vec3 col=c.rgb*(p.y<-.02?.78:1.05);gl_FragColor=vec4(col,m);}`);
const quad=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,quad);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
const vb=gl.createBuffer(),V=new Float32Array(N*8);gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,V.byteLength,gl.DYNAMIC_DRAW);
const u=(p,n)=>gl.getUniformLocation(p,n),U={bt:u(bg,'t'),bd:u(bg,'d'),br:u(bg,'r'),fs:u(fp,'s'),fk:u(fp,'k'),ft:u(fp,'t')};
let W=1,H=1,D=1;const size=()=>{D=Math.min(devicePixelRatio||1,1.75);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*D;cv.height=H*D;gl.viewport(0,0,cv.width,cv.height)};
// Sürü
const vx=new Float32Array(N),vy=new Float32Array(N),S=new Float32Array(N*4),sw=new Float32Array(N),st=new Uint8Array(N);
for(let i=0;i<N;i++){S[i*4]=rnd();S[i*4+1]=rnd();S[i*4+2]=rnd();S[i*4+3]=(rnd()+rnd()+rnd())/1.5-1;V[i*8+7]=rnd()}
const con=$('iletisim');let conY=0,cur=0,mx=-1e4,my=-1e4;
addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY},{passive:true});document.addEventListener('pointerleave',()=>{mx=my=-1e4});addEventListener('touchend',()=>{mx=my=-1e4});
const T=new Float32Array(6);
const goal=(i,s,t)=>{const a=S[i*4],b=S[i*4+1],c=S[i*4+2],n=S[i*4+3],mob=W<800;
 if(s===0){// dönen sürü halkası
  const R=mob?W*.40:Math.min(W*.24,H*.46),cx=mob?W*.5:W*.70,cy=mob?H*.31:H*.40,an=a*6.283-t*(.32+.10*b),rr=R*(1+n*.34),z=Math.sin(an);
  T[0]=cx+Math.cos(an)*rr;T[1]=cy+z*rr*.42+(c-.5)*R*.38*(1-Math.abs(n)*.5)+Math.cos(an*2+t*.3)*R*.07-Math.cos(an)*R*.16;
  const l=.52+.48*(z*.5+.5);const f=(z+1)/2;T[2]=.20+.72*f;T[3]=.46+.50*f;T[4]=.80+.20*f;T[5]=1+z*.35;return}
 if(s===5){// serbest akış
  const sp=W*(.05+.06*b);T[0]=W*1.1-((a*W*1.3+t*sp)%(W*1.25));T[1]=H*(.08+.84*c)+Math.sin(T[0]/W*7+b*3+t*.3)*H*.07;const l=.45+.5*b;T[2]=l*.75;T[3]=l*.9;T[4]=l;T[5]=.7+b*.6;return}
 const p=pts[s],k=i*5,right=true;let w,cx,cy;
 if(s===6){w=Math.min(W*1.02,H*.95);cx=W*.5;cy=conY+H*.34}
 else{w=mob?Math.min(W*1.0,H*.72):Math.min(W*.62,H*1.35);cx=mob?W*.5:right?W*.695:W*.31;cy=mob?H*.27:H*.5}
 const X=p[k],Y=p[k+1],beat=Math.sin(t*1.7+X*5)*Math.max(0,X+.35)*.035;
 T[0]=cx+X*w+Math.sin(t*1.3+a*6.3)*2.2;T[1]=cy+(Y+(s===6?0:beat))*w+Math.sin(t*1.1+b*6.3)*2.2+Math.sin(t*.6)*6;
 T[2]=p[k+2];T[3]=p[k+3];T[4]=p[k+4];T[5]=.94+c*.12};
const step=(t,dt,snap)=>{if(con)conY=con.getBoundingClientRect().top;if(state!==cur){cur=state;for(let i=0;i<N;i++)sw[i]=t+rnd()*.55}
 const f=dt*60,base=W<800?8.5:clamp(W/118,10,15),rad=W<800?70:120;
 for(let i=0;i<N;i++){const j=i*8;if(st[i]!==cur&&t>=sw[i])st[i]=cur;goal(i,st[i],t);
  if(snap){V[j]=T[0];V[j+1]=T[1];vx[i]=-1;vy[i]=0}
  let dx=T[0]-V[j],dy=T[1]-V[j+1];
  if(st[i]===5&&Math.abs(dx)>W*.9){V[j]=T[0];V[j+1]=T[1];dx=dy=0}
  const d=Math.hypot(dx,dy)||1,m=Math.min(d*.085,W*.013+6)*(.8+S[i*4+1]*.5);
  let tx=dx/d*m,ty=dy/d*m;if(d>60){const q=Math.sin(t*2+S[i*4]*6.3)*.45;const z=tx;tx-=ty*q;ty+=z*q}
  const px=V[j]-mx,py=V[j+1]-my,pd=px*px+py*py;if(pd<rad*rad){const q=Math.sqrt(pd)||1,z=(1-q/rad)*9;tx+=px/q*z;ty+=py/q*z}
  const e=1-Math.pow(.86,f);vx[i]+=(tx-vx[i])*e;vy[i]+=(ty-vy[i])*e;V[j]+=vx[i]*f;V[j+1]+=vy[i]*f;
  const sp=Math.hypot(vx[i],vy[i]),still=cur===6?0:1;let ga=sp>.55?Math.atan2(vy[i],vx[i]):Math.PI+Math.sin(t+S[i*4]*6)*.16;
  let da=ga-V[j+2];da-=Math.round(da/6.28318)*6.28318;V[j+2]+=da*(snap?1:Math.min(1,.12*f));
  V[j+3]=base*T[5]*1.25;const cc=snap?1:.07*f;V[j+4]+=(T[2]-V[j+4])*cc;V[j+5]+=(T[3]-V[j+5])*cc;V[j+6]+=(T[4]-V[j+6])*cc}};
const draw=t=>{gl.disable(gl.BLEND);gl.useProgram(bg);gl.uniform1f(U.bt,t);gl.uniform1f(U.bd,depth);gl.uniform1f(U.br,W/H);gl.bindBuffer(gl.ARRAY_BUFFER,quad);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.disableVertexAttribArray(1);gl.drawArrays(gl.TRIANGLES,0,3);
 gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.useProgram(fp);gl.uniform2f(U.fs,W,H);gl.uniform1f(U.fk,D);gl.uniform1f(U.ft,t);
 gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferSubData(gl.ARRAY_BUFFER,0,V);gl.enableVertexAttribArray(A);gl.vertexAttribPointer(A,4,gl.FLOAT,false,32,0);gl.enableVertexAttribArray(B);gl.vertexAttribPointer(B,4,gl.FLOAT,false,32,16);gl.drawArrays(gl.POINTS,0,N)};
const A=gl.getAttribLocation(fp,'a'),B=gl.getAttribLocation(fp,'b');
const seen=new Set;let last=0,run=false,T0=0;
const loop=n=>{if(!seen.size||document.hidden){run=false;return}const dt=Math.min(.04,(n-last)/1000||.016);last=n;T0+=dt;step(T0,dt);draw(T0);requestAnimationFrame(loop)};
const go=()=>{if(!run&&!calm){run=true;last=performance.now();requestAnimationFrame(loop)}};
const still=()=>{st.fill(state);cur=state;step(3,.016,true);draw(3)};
const io=new IntersectionObserver(es=>{for(const e of es)e.isIntersecting?seen.add(e.target):seen.delete(e.target);go()});secs.forEach(s=>io.observe(s));
document.addEventListener('visibilitychange',go);
const ro=new ResizeObserver(()=>{size();onScroll();if(calm)still()});ro.observe(cv);
size();onScroll();still();if(calm)addEventListener('scroll',()=>{still()},{passive:true});
}else onScroll();
}
