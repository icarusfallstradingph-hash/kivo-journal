import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'KvChains' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)

# ---------- Profile page: calendar background + socials ----------
R('var _s=R.useState(""),msg=_s[0],setMsg=_s[1],_w=R.useState(!1)',
  'var _cb=R.useState(cfg.calBg||"crimson"),calBg=_cb[0],setCalBg=_cb[1],_ci=R.useState(cfg.calImg||""),calImg=_ci[0],setCalImg=_ci[1],_so=R.useState(cfg.socials||{}),soc=_so[0],setSoc=_so[1];'
  'var pickBg=function(e){var f=e.target.files&&e.target.files[0];e.target.value="";if(!f)return;if(!/^image\\//.test(f.type)){setMsg("Choose an image file.");return}var img=new Image(),u=URL.createObjectURL(f);img.onload=function(){var W=1200,H=Math.round(W*img.height/img.width);if(H>1200){H=1200;W=Math.round(H*img.width/img.height)}var c=document.createElement("canvas");c.width=W;c.height=H;c.getContext("2d").drawImage(img,0,0,W,H);URL.revokeObjectURL(u);setCalImg(c.toDataURL("image/jpeg",.78));setCalBg("img");setMsg("Background added. Press Update profile to put it on your page.")};img.onerror=function(){URL.revokeObjectURL(u);setMsg("Couldn\'t read that image. Try a JPG or PNG.")};img.src=u};'
  'var cleanSoc=function(o){var r={};["ig","tt","x","yt","tg"].forEach(function(k){var v=String(o[k]||"").trim().replace(/^https?:\\/\\/[^\\/]+\\//i,"").replace(/^@/,"").replace(/\\/.*$/,"");if(/^[A-Za-z0-9._-]{1,30}$/.test(v))r[k]=v});var d=String(o.dc||"").trim().replace(/^https?:\\/\\/(www\\.)?(discord\\.gg|discord\\.com\\/invite)\\//i,"");if(/^[A-Za-z0-9-]{2,32}$/.test(d))r.dc=d;var w=String(o.web||"").trim();if(w&&!/^https?:\\/\\//i.test(w))w="https://"+w;try{var U=new URL(w);if(U.protocol==="https:"&&w.length<=120)r.web=U.href}catch(e){}return r};'
  'var _s=R.useState(""),msg=_s[0],setMsg=_s[1],_w=R.useState(!1)')
R('out.push({id:a.id,firm:a.firm||"",','out.push({id:a.id,prevId:a.prevId||null,firm:a.firm||"",')
R('avatar:avatar||"",dollars:dollars,accounts:out,','avatar:avatar||"",calBg:/^(crimson|midnight|emerald|gold|violet|graphite|img)$/.test(calBg)?calBg:"crimson",calImg:calBg==="img"&&calImg?calImg:"",socials:cleanSoc(soc),dollars:dollars,accounts:out,')
R('title:title,bio:bio,avatar:avatar,publishedAt:','title:title,bio:bio,avatar:avatar,calBg:calBg,calImg:calImg,socials:soc,publishedAt:')
ui=r'''h("div",{className:"kvs-grid kvs-grid2"},
h("div",{className:"kvs-card"},h("label",null,"Calendar background"),h("p",{className:"kvs-hint"},"The PnL calendar visitors open on your page."),
h("div",{className:"kvs-sw"},[["crimson","Crimson"],["midnight","Midnight"],["emerald","Emerald"],["gold","Gold"],["violet","Violet"],["graphite","Graphite"]].map(function(o){return h("button",{key:o[0],type:"button",title:o[1],"aria-label":o[1],"aria-pressed":calBg===o[0],className:"kvs-swb kvs-bg-"+o[0]+(calBg===o[0]?" on":""),onClick:function(){setCalBg(o[0])}},h("span",null,o[1]))}),
calImg?h("button",{type:"button","aria-label":"Your picture","aria-pressed":calBg==="img",className:"kvs-swb"+(calBg==="img"?" on":""),style:{backgroundImage:"url("+calImg+")"},onClick:function(){setCalBg("img")}},h("span",null,"Your picture")):null),
h("div",{className:"kvs-av",style:{marginTop:10}},h("label",{className:"kvs-b kvs-up"},calImg?"Change picture":"Upload your own picture",h("input",{type:"file",accept:"image/png,image/jpeg,image/webp",onChange:pickBg,style:{display:"none"}})),calImg?h("button",{type:"button",className:"kvs-b",onClick:function(){setCalImg("");if(calBg==="img")setCalBg("crimson")}},"Remove picture"):null)),
h("div",{className:"kvs-card"},h("label",null,"Social links (optional)"),h("p",{className:"kvs-hint"},"Handles only. They show as icons on your page."),
h("div",{className:"kvs-soc"},[["ig","Instagram","@handle"],["tt","TikTok","@handle"],["x","X","@handle"],["yt","YouTube","@channel"],["tg","Telegram","@handle"],["dc","Discord","invite code"],["web","Website","yoursite.com"]].map(function(o){return h("label",{key:o[0],className:"kvs-sf"},h("span",null,o[1]),h("input",{className:"kvs-in",value:soc[o[0]]||"",placeholder:o[2],maxLength:o[0]==="web"?120:40,onChange:function(e){var v=e.target.value;setSoc(function(p){var n=Object.assign({},p);n[o[0]]=v;return n})}}))})))),
h("div",{className:"kvs-act"},'''
R('h("div",{className:"kvs-act"},h("button",{type:"button",className:"kvs-pub"',ui+'h("button",{type:"button",className:"kvs-pub"')

# ---------- Accounts & rules: phase chains ----------
comp=r'''function KvChains(){var X=Bt(),h=Er.default.createElement,st=X.state||{},accs=st.accounts||[],_o=Er.default.useState(!1),open=_o[0],setOpen=_o[1];
if(accs.length<2)return null;
var byId={};accs.forEach(function(a){byId[a.id]=a});
var stat=function(a){try{return typeof fe==="function"?fe(a,st.trades||[]):(a.status||"")}catch(e){return a.status||""}};
var kids=function(id){return accs.filter(function(a){return a.prevId===id})};
var desc=function(id,seen){seen=seen||{};kids(id).forEach(function(k){if(!seen[k.id]){seen[k.id]=1;desc(k.id,seen)}});return seen};
var setPrev=function(id,pid){X.set(function(S){return Object.assign({},S,{accounts:S.accounts.map(function(a){return a.id===id?Object.assign({},a,{prevId:pid||null}):a})})})};
var chains=[];accs.forEach(function(a){if(a.prevId&&byId[a.prevId])return;if(!kids(a.id).length)return;var walk=function(node,path){var ks=kids(node.id);if(!ks.length){chains.push(path);return}ks.forEach(function(k){if(path.indexOf(k)<0)walk(k,path.concat([k]))})};walk(a,[a])});
var tone=function(a){var s=stat(a);return a.phase==="Funded"?{color:"#2bcf86",borderColor:"rgba(43,207,134,.45)",background:"rgba(43,207,134,.08)"}:s==="Passed"?{color:"#2bcf86",borderColor:"rgba(43,207,134,.3)"}:/Fail|Breach/.test(s)?{color:"#ff5a68",borderColor:"rgba(255,90,104,.4)"}:{color:"#d4d4d8",borderColor:"rgba(255,255,255,.12)"}};
var arrow=h("span",{className:"text-zinc-600 text-sm","aria-hidden":"true"},"\u2192");
return h("section",{className:"rounded-[22px] border border-white/[0.07] bg-[#0c0e12]/80 p-4 sm:p-5"},
h("div",{className:"flex items-center justify-between gap-3"},h("div",null,h("h3",{className:"text-[15px] font-semibold text-zinc-100"},"Phase chains"),h("p",{className:"text-[12.5px] text-zinc-500"},"Link each account to the one before it, like Phase 1 \u2192 Phase 2 \u2192 Funded, so you always know which funded account an eval leads to.")),
h("button",{type:"button",onClick:function(){setOpen(!open)},className:"shrink-0 h-9 px-4 rounded-full border border-white/[0.12] text-[13px] text-zinc-200 hover:border-white/[0.3]"},open?"Done":"Link accounts")),
chains.length?h("div",{className:"mt-4 space-y-2"},chains.map(function(c,ix){return h("div",{key:ix,className:"flex flex-wrap items-center gap-2"},c.map(function(a,j){return[j?h(Er.default.Fragment,{key:"a"+j},arrow):null,h("span",{key:a.id,className:"inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full border text-[12.5px]",style:tone(a)},h("b",{className:"font-semibold"},a.phase||"Account"),h("span",{className:"text-zinc-500"},(a.firm||"")+" "+(a.label||"")),h("span",{className:"text-[11px] opacity-80"},"\u00b7 "+stat(a)))]}))})):h("p",{className:"mt-3 text-[12.5px] text-zinc-500"},"No chains yet. Press Link accounts to connect a phase to the one before it."),
open?h("div",{className:"mt-4 grid gap-2",style:{gridTemplateColumns:"repeat(auto-fit,minmax(300px,1fr))"}},accs.map(function(a){var bad=desc(a.id);bad[a.id]=1;return h("label",{key:a.id,className:"flex flex-col gap-1.5 rounded-xl border border-white/[0.07] bg-white/[0.02] p-3"},h("span",{className:"text-[13px] text-zinc-100 font-medium"},(a.firm||"")+" "+(a.label||""),h("span",{className:"ml-2 text-[11.5px] text-zinc-500"},a.phase||"")),
h("span",{className:"text-[11.5px] text-zinc-500"},"Comes after"),
h("select",{value:a.prevId||"",onChange:function(e){setPrev(a.id,e.target.value)},className:"h-9 rounded-lg bg-[#0b0c10] border border-white/[0.1] px-2 text-[13px] text-zinc-200"},h("option",{value:""},"Nothing (start of a chain)"),accs.filter(function(o){return!bad[o.id]}).map(function(o){return h("option",{key:o.id,value:o.id},(o.firm||"")+" "+(o.label||"")+" \u00b7 "+(o.phase||""))})))})):null)}
'''
k=s.index('function dn(){'); s=s[:k]+comp+s[k:]
R('return w.default.createElement("div",{className:"space-y-5"},or(t.accounts,t.trades).map(','return w.default.createElement("div",{className:"space-y-5"},w.default.createElement(KvChains,null),or(t.accounts,t.trades).map(')

css='''.kvs-grid2{grid-template-columns:repeat(auto-fit,minmax(320px,1fr))!important}.kvs-hint{margin:2px 0 10px;font-size:12px;color:#7d838e}
.kvs-sw{display:flex;flex-wrap:wrap;gap:8px}.kvs-swb{position:relative;width:86px;height:56px;border-radius:12px;border:2px solid transparent;cursor:pointer;background-size:cover;background-position:center;display:flex;align-items:flex-end;padding:5px 7px;overflow:hidden}.kvs-swb span{font-size:10.5px;font-weight:600;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.7)}.kvs-swb.on{border-color:#f4f5f7;box-shadow:0 0 0 2px rgba(255,255,255,.15)}
.kvs-bg-crimson{background:linear-gradient(160deg,#5c0a16,#1a0307)}.kvs-bg-midnight{background:linear-gradient(160deg,#0f2147,#050a17)}.kvs-bg-emerald{background:linear-gradient(160deg,#0b4a35,#03150f)}.kvs-bg-gold{background:linear-gradient(160deg,#5a4110,#171005)}.kvs-bg-violet{background:linear-gradient(160deg,#3b1663,#0f0519)}.kvs-bg-graphite{background:linear-gradient(160deg,#2c2e33,#0b0b0d)}
.kvs-soc{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px}.kvs-sf{display:flex!important;flex-direction:column;gap:4px;margin:0!important}.kvs-sf span{font-size:12px;color:#8b919c}
'''
i=s.index('</style>'); s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s); print('ok')
