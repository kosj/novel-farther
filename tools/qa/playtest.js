// playtest.py 의 Node 판: Node Playwright 만 있는 곳에서 씁니다. 전략은 playtest.py 와 같고 rand(무작위)가 더 있습니다.
//   node tools/qa/playtest.js                      여섯 전략을 차례로
//   node tools/qa/playtest.js high low --lang=en   골라서, 다른 언어로 (둘씩 나눠 여러 개를 함께 돌리면 빠릅니다)
//   --picks 를 붙이면 고른 선택지를 모두 출력합니다
const {chromium} = require('playwright'); const path = require('path');
const ROOT = process.env.VN_ROOT || path.resolve(__dirname, '../..');
const PICK = {
 first:"0", second:"Math.min(1, c.length-1)", last:"c.length-1",
 high:"c.map(o=>o.d).indexOf(Math.max(...c.map(o=>o.d)))",
 low:"c.map(o=>o.d).indexOf(Math.min(...c.map(o=>o.d)))",
 B:"(()=>{const sc=o=>{const f=o.f||[];return -100*f.filter(x=>x[0]==='h').length+10*f.filter(x=>x[0]==='r'||x[0]==='cf').length+o.d};let b=0;c.forEach((o,i)=>{if(sc(o)>sc(c[b]))b=i});return b})()",
 C:"(()=>{const sc=o=>{const f=o.f||[];return 100*f.filter(x=>x[0]==='h').length-10*f.filter(x=>x[0]==='r'||x[0]==='cf').length-Math.abs(o.d)};let b=0;c.forEach((o,i)=>{if(sc(o)>sc(c[b]))b=i});return b})()",
 rand:"Math.floor(Math.random()*c.length)"};
(async()=>{
 const modes = process.argv.slice(2).filter(x=>!x.startsWith('--')); const lang=(process.argv.find(x=>x.startsWith('--lang='))||'').slice(7);
 const list = modes.length?modes:['first','second','low','high','B','C'];
 const br = await chromium.launch(); const res={};
 for(const [k,mode] of list.entries()){
  const ctx = await br.newContext({viewport:{width:390,height:844}, reducedMotion:'reduce'}); const pg = await ctx.newPage();
  const errs=[], bad=[];
  pg.on('pageerror',e=>errs.push(String(e)));
  pg.on('requestfailed',r=>{ if(!r.url().includes('fonts') && !(r.failure()||{errorText:''}).errorText.includes('ABORTED')) bad.push(r.url().split('/').pop()); });
  if(lang) await pg.addInitScript(l=>localStorage.setItem('uri-appa-conf', JSON.stringify({lang:l})), lang);
  else await pg.addInitScript(()=>localStorage.setItem('uri-appa-conf', JSON.stringify({lang:'ko'})));
  await pg.goto('file://'+ROOT+'/index.html'); await pg.click('#mNew'); await pg.waitForTimeout(300);
  // 페이지 안에서 통째로 돌립니다(왕복이 없어 빠름)
  const r = await pg.evaluate(async pick=>{
    const f = new Function('c','return '+pick); let n=0, ch=0; const faces=new Set(), bgs=new Set(); const picks=[]; const lines=[];
    while(n<9000){
      if(!$('ending').hidden) break;
      const nd = cur();
      if(!$('choices').hidden && $('choices').children.length){ const i=f(nd.c); picks.push([nd.q,nd.c[i].t]); $('choices').querySelectorAll('button')[i].click(); ch++; await new Promise(r=>setTimeout(r,5)); }
      else { if(!$('face').hidden) faces.add(faceSrc.split('/').pop().replace(/_[a-z]+\.\w+$/,'')); bgs.add(curBg); if(Array.isArray(nd)) lines.push(nd); advance(); }
      n++; if(n%50===0) await new Promise(r=>setTimeout(r,0));
    }
    return {steps:n, choices:ch, end:$('eTag').textContent, flags:st.f, heart:heart(), faces:faces.size, scenes:bgs.size, ending:!$('ending').hidden, picks};
  }, PICK[mode]);
  if(k===0) r.broken = await pg.evaluate(()=>Promise.all(Object.values(BG).map(b=>b.img).map(s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i.naturalWidth>0||s);i.onerror=()=>r(s);i.src=s}))).then(a=>a.filter(x=>x!==true)));
  r.errors=errs.slice(0,3); r.missing=[...new Set(bad)].slice(0,8); if(!process.argv.includes('--picks')) delete r.picks; res[mode]=r;
  await ctx.close();
 }
 for(const m in res) console.log(m, JSON.stringify(res[m]));
 await br.close();
})();
