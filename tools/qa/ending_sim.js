// 브라우저 없이 대본 데이터(S.gen.js)만으로 갈래를 셉니다: 전략마다 닿는 엔딩, 무작위 4000판의 엔딩 분포,
// 첫 선택지가 늘 고득점인지, 기록만 하고 뒤에서 쓰지 않는 플래그가 있는지. 선택지나 엔딩 문턱을 고친 뒤 돌려 보세요.
//   node tools/qa/ending_sim.js
const fs=require('fs');const S=new Function(fs.readFileSync(process.argv[2]||require('path').resolve(__dirname,'../build/S.gen.js'),'utf8')+';return S')();
const ok=(cond,f)=>cond.every(c=>{let m=/^(!?)(\w+)(?:(>=|<=|==|>|<)(\d+))?$/.exec(c);let v=f[m[2]]||0,r;if(m[3]){const n=+m[4];r=m[3]=='>='?v>=n:m[3]=='<='?v<=n:m[3]=='=='?v==n:m[3]=='>'?v>n:v<n}else r=!!v;return m[1]?!r:r});
function run(pick){const f={};let sc=0,i=0,n=0,lines=0;const lab={};S.forEach((x,k)=>{if(x&&x.lb)lab[x.lb]=k});
while(i<S.length){const x=S[i++];if(Array.isArray(x)){lines++;continue}
if(x.set)x.set.forEach(([k,o,v])=>f[k]=o=='='?v:(f[k]||0)+(o=='+'?v:-v));
if(x.go&&(!x.if||ok(x.if,f)))i=lab[x.go];
if(x.c){const o=x.c[pick(x,n++)];sc+=o.d;(o.f||[]).forEach(([k,op,v])=>f[k]=op=='='?v:(f[k]||0)+(op=='+'?v:-v));lines+=o.r.length}
if(x.end)return {end:x.end,h:f.h||0,r:f.r||0,sc,n,lines,love:f.love||0}}}
const val=(o,k)=>(o.f||[]).filter(q=>q[0]==k).reduce((a,q)=>a+q[2],0);
const arg=(x,g)=>{let b=0;x.c.forEach((o,i)=>{if(g(o)>g(x.c[b]))b=i});return b};
const st={first:()=>0,second:()=>1,last:x=>x.c.length-1,score:x=>arg(x,o=>o.d),low:x=>arg(x,o=>-o.d),hr:x=>arg(x,o=>val(o,'h')*10+val(o,'r')*10+o.d),
h:x=>arg(x,o=>val(o,'h')*10-val(o,'r')*5+val(o,'cf')),r:x=>arg(x,o=>val(o,'r')*10-val(o,'h')*5)};
for(const k in st)console.log(k,JSON.stringify(run(st[k])));
const t={};for(let i=0;i<4000;i++){const e=run(x=>Math.floor(Math.random()*x.c.length)).end;t[e]=(t[e]||0)+1}console.log('random',t);
let hi=0,tot=0,fl=0,dil=0;const C=S.filter(x=>x&&x.c);C.forEach(x=>{tot++;const m=Math.max(...x.c.map(o=>o.d));if(x.c.some(o=>o.d<m)&&x.c[0].d==m)hi++;if(x.c.some(o=>o.f))fl++});
const uneq=C.filter(x=>new Set(x.c.map(o=>o.d)).size>1).length;console.log({tot,uneq,firstHigh:hi,flagged:fl,hAvail:C.filter(x=>x.c.some(o=>val(o,'h'))).length,rAvail:C.filter(x=>x.c.some(o=>val(o,'r'))).length});
const flags={};C.forEach(x=>x.c.forEach(o=>(o.f||[]).forEach(q=>flags[q[0]]=1)));const used=JSON.stringify(S);console.log('unused flags',Object.keys(flags).filter(k=>!new RegExp('"(cnd|if)":\\["[^\\]]*\\b!?'+k+'\\b').test(used)));
