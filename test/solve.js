const FIX=JSON.parse(require('fs').readFileSync(__dirname+'/../index.html','utf8').match(/const FIX=(\{.*?\});/)[1]);
const src=require('fs').readFileSync(__dirname+'/../index.html','utf8').split('/*LOGIC*/')[1].split('/*END*/')[0];
const G=new Function(src+';return{makeLevel,block,safe,step,stars,chill,build,encode,decode}')();
function play(L,bot,every){let k=0,dt=1/60;while(L.state==='play'){if(k++%every===0)bot(L);G.step(L,dt)}return L}
// skilled: looks ahead and picks the angle that stays safe longest
const skilled=(flowers,useChill)=>L=>{let best=-1e9,p=L.a;for(let a=.26;a<=2.88;a+=.04){let s=0;for(let d=0;d<=12;d+=1.5){if(!G.safe(L,L.x+d,a))break;s+=d?2:8}
 for(const f of L.flowers)if(f.g<1&&!G.block(L,f.x,a))s+=flowers;s-=Math.abs(a-L.a)*3;if(s>best){best=s;p=a}}L.target=p-(L.wi===5&&L.t%(L.boss?4:6)>(L.boss?2.6:4.8)?.3:0);if(useChill&&L.wait<=0&&((!G.safe(L,L.x)&&L.hp<.7)||L.vents.some(z=>L.x<z[0]&&z[0]-L.x<1&&L.t%5>2)))G.chill(L)};
const naive={idle:()=>{},overhead:L=>L.target=1.57,sweep:L=>L.target=1.57+Math.sin(L.t*1.5),nearest:L=>{const o=[...L.obs].sort((a,b)=>Math.abs(a.x-L.x)-Math.abs(b.x-L.x))[0];L.target=Math.atan2(119-o.y,o.x+o.o-L.x)}};
naive.nearestWhite=L=>{const o=L.obs.filter(o=>!o.rain&&(o.life===null||o.life>0)).sort((a,b)=>Math.abs(a.x-L.x)-Math.abs(b.x-L.x))[0];if(o)L.target=Math.atan2(119-o.y,o.x+o.o-L.x)};
const FIXC=new Proxy({},{get:(_,n)=>FIX['c'+n]});const wins={};let solved=0,three=0;
for(let n=1;n<=48;n++){let best=0;for(const f of[0,2,5])for(const c of[0,1])for(const e of[6,15])best=Math.max(best,G.stars(play(G.makeLevel(n+(FIXC[n]||0),n),skilled(f,c),e)));
 if(best)solved++;else console.log('UNSOLVED day',n);if(best===3)three++;
 for(const[k,b]of Object.entries(naive))if(G.stars(play(G.makeLevel(n+(FIXC[n]||0),n),b,6)))wins[k]=(wins[k]||0)+1}
console.log('skilled bot solves',solved,'/48, three-stars',three);console.log('naive bot wins out of 24',{idle:0,overhead:0,sweep:0,nearest:0,nearestWhite:0,...wins});
// every upcoming daily, weekly and eight-swing level must be winnable
const any=make=>[0,2,5].some(f=>[0,1].some(c=>[6,15].some(e=>play(make(),skilled(f,c),e).state==='won')));
const lazy=(every,ahead)=>L=>{let ok=true;for(let d=0;d<=ahead;d+=1)if(!G.safe(L,L.x+d,L.target))ok=false;if(ok)return;const old=L.target;skilled(0,0)(L);if(Math.abs(old-L.target)>.05)L.swings++;};
const bad={daily:0,weekly:0,swing:0};
for(let i=0;i<60;i++){const day=+new Date(Date.UTC(2026,11,27)+i*864e5).toISOString().slice(0,10).replace(/-/g,'');
 if(!any(()=>G.makeLevel(day+(FIX['d'+day]||0),day%24+1)))bad.daily++;
 if(![1,3,6,9].some(a=>[6,15,30].some(e=>{const L=G.makeLevel(day+5,2);L.melt=6;play(L,lazy(e,a),e);return L.state==='won'&&L.swings<=8})))bad.swing++}
for(let w=2973;w<2997;w++)if(!any(()=>G.makeLevel(w+(FIX['w'+w]||0),6*(1+w%4))))bad.weekly++;
console.log('unsolved out of 60 daily, 24 weekly, 60 eight-swing:',bad.daily,bad.weekly,bad.swing);
const dash=[[9,L=>L.chill=0],[3,L=>L.hp=.5],[15,L=>L.ice=[0,100]]].map(([n,f])=>any(()=>{const L=G.makeLevel(n+(FIXC[n]||0),n);f(L);return L}));console.log('dashes winnable',dash);
console.log('secret days winnable',[0,1,2,3,4,5,6,7].filter(i=>any(()=>{const L=G.makeLevel(5000+i+(FIX['x'+i]||0),i*6+4);L.storm=L.lock=true;return L})).length,'/ 8');
const d={w:0,s:0,o:[[0,25,55],[0,50,60],[0,75,55]],f:[30,50,70],m:null,i:null,v:null};
console.log('code round trip',JSON.stringify(G.decode(G.encode(d)))===JSON.stringify(d),'bad codes rejected',['','PIP1.x','PIP1.'+btoa('{"w":99}'),G.encode({...d,o:[[9,1,1]]})].every(c=>G.decode(c)===null),'starter winnable',any(()=>G.build(d)));
