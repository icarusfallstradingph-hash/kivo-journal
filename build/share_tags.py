import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
assert 'kcover' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
css='''.panel{position:relative;overflow:hidden}
.kcover{position:absolute;left:0;right:0;top:0;height:150px;pointer-events:none;background:var(--cv,linear-gradient(120deg,#3b0b14,#160709 55%,#0e0e10));border-bottom:1px solid rgba(255,255,255,.06)}
.kcover:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.09) 1px,transparent 1.2px);background-size:18px 18px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);mask-image:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent)}
.kcover:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 40%,rgba(14,14,16,.92))}
.kcover svg{position:absolute;left:0;right:0;bottom:18px;width:100%;height:96px}
.kcover .kl{stroke-dasharray:1;stroke-dashoffset:1;animation:kdraw 2.2s cubic-bezier(.2,.7,.2,1) .2s forwards}@keyframes kdraw{to{stroke-dashoffset:0}}
.kcover .kd{position:absolute;width:9px;height:9px;margin:-4.5px 0 0 -4.5px;border-radius:50%;background:#ff5a68;box-shadow:0 0 0 5px rgba(255,90,104,.18),0 0 18px rgba(255,90,104,.8);opacity:0;animation:kfade .4s 2.2s forwards;bottom:calc(18px + var(--yb) * 96px)}@keyframes kfade{to{opacity:1}}
.head{position:relative;padding-top:150px}.who{align-items:flex-start!important}.av{margin-top:-58px}.who h1{margin-top:2px}
.av{position:relative;width:96px;height:96px;padding:3px;background:conic-gradient(from 200deg,#ff5a68,#f4f5f7,#8b1220,#ff5a68);border:0;box-shadow:0 10px 40px rgba(0,0,0,.6),0 0 0 6px rgba(14,14,16,.9)}
.av img,.av>i{width:100%;height:100%;border-radius:50%;object-fit:cover;display:grid;place-items:center;background:#16161a;font-style:normal}
.vbadge{background:linear-gradient(180deg,rgba(43,207,134,.18),rgba(43,207,134,.06));box-shadow:0 0 18px rgba(43,207,134,.18)}
.ktags{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.ktag{display:inline-flex;align-items:center;gap:7px;padding:6px 12px 6px 9px;border-radius:999px;font-size:13px;font-weight:600;letter-spacing:-.005em;color:#f4f5f7;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);cursor:default;position:relative;opacity:0;transform:translateY(6px);animation:ktagin .45s cubic-bezier(.2,.7,.2,1) forwards}
.ktag svg{width:15px;height:15px;flex:0 0 auto}
@keyframes ktagin{to{opacity:1;transform:none}}
.ktag.sym{background:linear-gradient(135deg,rgba(242,190,80,.22),rgba(242,190,80,.06));border-color:rgba(242,190,80,.45);color:#ffd98a}
.ktag.long{background:rgba(43,207,134,.1);border-color:rgba(43,207,134,.4);color:#7ff0bd}
.ktag.short,.ktag.setup{background:rgba(255,90,104,.1);border-color:rgba(255,90,104,.42);color:#ffb3bb}
.ktag.sniper{background:rgba(120,170,255,.1);border-color:rgba(120,170,255,.4);color:#b9d1ff}
.ktag.scalp{background:rgba(255,160,70,.1);border-color:rgba(255,160,70,.42);color:#ffcf9e}
.ktag.night{background:rgba(160,120,255,.12);border-color:rgba(160,120,255,.42);color:#d6c6ff}
.ktag.am{background:rgba(255,214,120,.1);border-color:rgba(255,214,120,.4);color:#ffe6a8}
.ktag.own{background:transparent;border-style:dashed;color:#dfe1e6}
.ktag[data-why]:hover:after{content:attr(data-why);position:absolute;left:50%;bottom:calc(100% + 8px);transform:translateX(-50%);white-space:nowrap;padding:6px 10px;border-radius:8px;background:#000;border:1px solid rgba(255,255,255,.14);font-size:12px;font-weight:500;color:#cfd2d8;z-index:5}
@media (max-width:640px){.head{padding-top:130px}.av{width:76px;height:76px;margin-top:-48px}.kcover{height:130px}.kcover svg{bottom:14px;height:80px}.kcover .kd{bottom:calc(14px + var(--yb) * 80px)}}
@media (prefers-reduced-motion:reduce){.kcover .kl{stroke-dashoffset:0;animation:none}.kcover .kd,.ktag{opacity:1;transform:none;animation:none}}
'''
k=s.index('</style>');s=s[:k]+css+s[k:]
# avatar inner wrapper
R("""<span class="av">'+(av?'<img src="'+av+'" alt="">':ini)+'</span>""","""<span class="av">'+(av?'<img src="'+av+'" alt="">':'<i>'+ini+'</i>')+'</span>""")
# cover + tags
R("""var h='<section class="panel"><div class="head">""","""var h='<section class="panel">'+kCover()+'<div class="head">""")
R("""h+=(d.bio?'<p class="bio">'+esc(d.bio)+'</p>':'')+socials(d.socials)+'</div></div>';""","""h+=(d.bio?'<p class="bio">'+esc(d.bio)+'</p>':'')+kTags()+socials(d.socials)+'</div></div>';""")
helpers=r''' var TIC={sym:'<path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z" fill="currentColor" stroke="none"/>',long:'<path d="M5 16l5-5 3 3 6-7"/><path d="M14 7h5v5"/>',short:'<path d="M5 8l5 5 3-3 6 7"/><path d="M14 17h5v-5"/>',sniper:'<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="2.2" fill="currentColor"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>',scalp:'<path d="M13 2L5 14h6l-1 8 8-12h-6z" fill="currentColor" stroke="none"/>',night:'<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',am:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',setup:'<path d="M12 3l9 9-9 9-9-9z"/><path d="M12 8v8M8 12h8"/>',own:'<path d="M4 12l8-8h7v7l-8 8z"/><circle cx="15" cy="9" r="1.4" fill="currentColor"/>'};
 function kTags(){var a=(Array.isArray(d.auto)?d.auto:[]).filter(function(x){return x&&TIC[x.k]&&typeof x.t==='string'}).slice(0,5),o=(Array.isArray(d.tags)?d.tags:[]).filter(function(x){return typeof x==='string'&&x.trim()}).slice(0,4);if(!a.length&&!o.length)return'';var i=0,chip=function(k,t,why){return'<span class="ktag '+k+'" style="animation-delay:'+(.25+i++*.08).toFixed(2)+'s"'+(why?' data-why="'+esc(String(why).slice(0,60))+'"':'')+'><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+TIC[k]+'</svg>'+esc(String(t).slice(0,24))+'</span>'};return'<div class="ktags">'+a.map(function(x){return chip(x.k,x.t,x.why)}).join('')+o.map(function(x){return chip('own',x,'')}).join('')+'</div>'}
 function kCover(){var CV={crimson:'linear-gradient(120deg,#4a0d18,#1a080b 55%,#0e0e10)',midnight:'linear-gradient(120deg,#0c1f4a,#0a0f1f 55%,#0e0e10)',emerald:'linear-gradient(120deg,#07422a,#081a12 55%,#0e0e10)',gold:'linear-gradient(120deg,#4a3508,#1c1407 55%,#0e0e10)',violet:'linear-gradient(120deg,#2e1352,#140a22 55%,#0e0e10)',graphite:'linear-gradient(120deg,#2b2c31,#141417 55%,#0e0e10)'};var bg=CV[d.calBg]||CV.crimson;if(d.calBg==='img'&&typeof d.calImg==='string'&&/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+\/=]+$/.test(d.calImg))bg='linear-gradient(90deg,rgba(14,14,16,.55),rgba(14,14,16,.2)),url('+d.calImg+') center/cover';
 var by={};funded.forEach(function(f){(f.chainCount?pathTo(f):[f]).forEach(function(x){(x.days||[]).forEach(function(q){by[q[0]]=(by[q[0]]||0)+q[1]})})});var ks=Object.keys(by).sort(),c=0,pts=[0].concat(ks.map(function(k){return c+=by[k]}));var svg='';
 if(pts.length>2){var mn=Math.min.apply(null,pts),mx=Math.max.apply(null,pts);if(mx===mn)mx+=1;var W=1000,H=96,xy=pts.map(function(v,i){return[(i/(pts.length-1)*W*.72+W*.25),H-8-(v-mn)/(mx-mn)*(H-16)]}),dd=xy.map(function(p,i){return(i?'L':'M')+p[0].toFixed(1)+','+p[1].toFixed(1)}).join(' '),L=xy[xy.length-1],col=c>=0?'#ff5a68':'#ff5a68';
 svg='<svg viewBox="0 0 1000 96" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="kcg" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="'+col+'"/></linearGradient></defs><path class="kl" pathLength="1" d="'+dd+'" fill="none" stroke="url(#kcg)" stroke-width="2.6"/></svg><i class="kd" style="left:'+(L[0]/10).toFixed(2)+'%;--yb:'+((96-L[1])/96).toFixed(3)+'"></i>'}
 return'<div class="kcover" aria-hidden="true" style="--cv:'+bg.replace(/"/g,'')+'">'+svg+'</div>'}
'''
R(" var av=typeof d.avatar==='string'"," "+helpers.strip('\n')+"\n var av=typeof d.avatar==='string'")
open(p,'w',encoding='utf-8').write(s);print('ok')
