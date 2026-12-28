// Prints seed swaps (FIX) for any level the bot cannot solve. Paste into index.html.
const head=require('fs').readFileSync(__dirname+'/solve.js','utf8').split('const wins={}')[0].replace(/const FIX=JSON[^\n]*\n/,'const FIX={};');
eval(head+`;const ok=(s,n,x)=>[0,2,5].some(f=>[0,1].some(c=>[6,15].some(e=>{const L=G.makeLevel(s,n);if(x)L.storm=L.lock=true;return play(L,skilled(f,c),e).state==='won'})));
const out={};const chk=(k,s,n,x)=>{for(let i=0;i<25;i++)if(ok(s+i*100003,n,x)){if(i)out[k]=i*100003;return}console.error('NONE',k)};
for(let n=1;n<=48;n++)chk('c'+n,n,n);for(let i=0;i<8;i++)chk('x'+i,5000+i,i*6+4,true);
for(let i=0;i<60;i++){const d=+new Date(Date.UTC(2026,11,28)+i*864e5).toISOString().slice(0,10).replace(/-/g,'');chk('d'+d,d,d%24+1)}
for(let w=2973;w<2997;w++)chk('w'+w,w,6*(1+w%4));console.log(JSON.stringify(out))`);
