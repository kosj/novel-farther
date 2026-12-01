function buildDocs(){
  $("cast").innerHTML = CAST.map(c=>'<div class="card"><b>'+esc(c[0])+'</b><span>'+esc(c[1])+'</span><p>'+esc(c[2])+'</p></div>').join("");
  $("chlist").innerHTML = CHAPTERS.map(c=>'<li><b>'+esc(c[0])+'</b> '+esc(c[1])+'</li>').join("");
  const line = n => '<div class="ln'+(n[0]===""?" n":"")+'">'+(n[0]?'<b>'+esc(n[0]==="책"?"<우리 아빠>":n[0])+'</b>':"")+esc(n[1])+'</div>';
  $("script").innerHTML = S.map(n=>{
    if(Array.isArray(n)) return line(n);
    if(n.ch) return '<h3>'+esc(n.t)+'</h3>';
    if(n.bg) return '<div class="bg">장면 · '+esc(BG[n.bg].name)+'</div>';
    if(n.iff) return '<div class="ch-box"><span class="opt">자존감 8 이상</span><div class="rep">'+line(n.iff[0])+'</div><span class="opt">자존감 7 이하</span><div class="rep">'+line(n.iff[1])+'</div></div>';
    if(n.c) return '<div class="ch-box">'+n.c.map(o=>'<div><span class="opt">▶ '+esc(o.t)+'<em>자존감 '+(o.d>0?"+":"")+o.d+'</em></span><div class="rep">'+o.r.map(line).join("")+'</div></div>').join("")+'</div>';
    return "";
  }).join("");
  $("plan").innerHTML = PLAN.map(r=>'<div class="row"><span class="pill '+r[2]+'">'+({done:"완료",need:"확인 필요",wait:"대기"}[r[2]])+'</span><b>'+r[0]+'. '+esc(r[1])+'</b><p>'+esc(r[3])+'</p></div>').join("");
  const acard = (o,k,pre) => '<div class="pcard"><header><b>'+esc(o.name)+'</b><span>'+esc(o.use)+' · '+k+'</span></header><div class="prompt" id="'+pre+k+'">'+esc(o.p)+'</div><div><button type="button" class="copy" data-copy="'+pre+k+'">복사</button></div></div>';
  $("bgmlist").innerHTML = Object.keys(BGM).map(k=>acard(BGM[k],k,"bgm_")).join("");
  $("sfxlist").innerHTML = Object.keys(SFX).map(k=>acard(SFX[k],k,"sfx_")).join("");
  $("spstyle").textContent = SP_STYLE;
  $("splist").innerHTML = SP.map((c,k)=>'<div class="pcard"><b>'+esc(c[0])+'</b><div class="prompt" id="sp'+k+'">'+esc(c[1])+'</div><div><button type="button" class="copy" data-copy="sp'+k+'">복사</button></div></div>').join("");
  $("jump").innerHTML = S.filter(n=>n.ch).map(n=>'<option value="'+n.ch+'">'+esc(n.t.replace(/\s+/," · "))+'</option>').join("");
  $("style").textContent = STYLE;
  $("charp").innerHTML = CHARS.map((c,k)=>'<div class="pcard"><b>'+esc(c[0])+'</b><div class="prompt" id="cp'+k+'">'+esc(c[1])+'</div><div><button type="button" class="copy" data-copy="cp'+k+'">복사</button></div></div>').join("");
  const firstCh = {}; let ch=0; S.forEach((n,k)=>{ if(n.ch) ch=n.ch; if(n.bg && !firstCh[n.bg]) firstCh[n.bg]=(S[k+1]&&S[k+1].ch)||ch||1; });
  $("plist").innerHTML = Object.keys(BG).map(k=>'<div class="pcard"><header><b>'+esc(BG[k].name)+'</b><span>'+firstCh[k]+'장 · '+k+'</span></header><div class="prompt" id="pp_'+k+'">'+esc(BG[k].p)+'</div><div><button type="button" class="copy" data-copy="pp_'+k+'">복사</button></div></div>').join("");
}
function copyFrom(el, btn){
  const t = el.textContent, done = ()=>{ const o=btn.textContent; btn.textContent="복사했어요"; setTimeout(()=>btn.textContent=o,1400); };
  const fallback = ()=>{ const r=document.createRange(); r.selectNodeContents(el); const s=getSelection(); s.removeAllRanges(); s.addRange(r); btn.textContent="선택했어요. 길게 눌러 복사하세요"; };
  try{ navigator.clipboard.writeText(t).then(done, fallback); }catch(e){ fallback(); }
}


