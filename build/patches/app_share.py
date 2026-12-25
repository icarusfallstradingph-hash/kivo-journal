import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'KvShare' not in s
comp=r'''var KvShareIcon=function(p){var h=Er.default.createElement;return h("svg",{viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:1.8,strokeLinecap:"round",strokeLinejoin:"round",className:p.className,style:p.style},h("path",{d:"M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1 1M14 10a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1-1"}))};
var kvSb=null;var kvClient=async function(){if(kvSb)return kvSb;var r=await fetch("/api/config",{cache:"no-store"});var c=await r.json();if(!c.supabaseUrl||!c.supabaseAnonKey||!window.supabase)throw new Error("Cloud sync isn't set up here.");kvSb=window.supabase.createClient(c.supabaseUrl,c.supabaseAnonKey,{auth:{persistSession:!0,autoRefreshToken:!0}});return kvSb};
function KvShare(){var R=Er.default,h=R.createElement,X=Bt(),S=X.state||{},accs=S.accounts||[];
var cfg=S.publicShare||{};
var _a=R.useState(cfg.accounts||accs.map(function(a){return a.id})),sel=_a[0],setSel=_a[1];
var _d=R.useState(cfg.dollars!=null?cfg.dollars:!1),dollars=_d[0],setDollars=_d[1];
var _t=R.useState(cfg.trades!=null?cfg.trades:!0),showT=_t[0],setShowT=_t[1];
var _n=R.useState(cfg.title||(S.profile&&S.profile.name)||""),title=_n[0],setTitle=_n[1];
var _b=R.useState(cfg.bio||""),bio=_b[0],setBio=_b[1];
var _s=R.useState(""),msg=_s[0],setMsg=_s[1],_w=R.useState(!1),busy=_w[0],setBusy=_w[1],_c=R.useState(!1),copied=_c[0],setCopied=_c[1];
var link=cfg.slug?location.origin+"/share.html?u="+cfg.slug:"";
var save=function(patch){X.set(function(st){return Object.assign({},st,{publicShare:Object.assign({},st.publicShare||{},patch)})})};
var build=function(){var out=[],tr=[];accs.filter(function(a){return sel.indexOf(a.id)>=0}).forEach(function(a){var ts=(S.trades||[]).filter(function(t){return t.accountId===a.id});var st;try{st=re(ts,a)}catch(e){st=null}if(!st)return;var size=Number(a.size)||0;
out.push({id:a.id,firm:a.firm||"",label:a.label||"",phase:a.phase||"",status:a.status||"",size:size,net:Math.round(st.net*100)/100,count:st.count,wins:st.wins,winRate:Math.round(st.winRate*10)/10,pf:isFinite(st.profitFactor)?Math.round(st.profitFactor*100)/100:null,days:(st.days||[]).map(function(d){return[d.key,Math.round(d.net*100)/100]})});
if(showT)(st.rows||[]).forEach(function(r){tr.push({d:String(r.t.date||"").slice(0,16),s:r.t.symbol||"",side:r.t.side||r.t.direction||"",net:Math.round((r.net||0)*100)/100,r:r.r!=null&&isFinite(r.r)?Math.round(r.r*100)/100:null,a:a.id,size:size})})});
tr.sort(function(x,y){return x.d<y.d?1:-1});return{v:1,title:title.trim().slice(0,60),bio:bio.trim().slice(0,240),dollars:dollars,accounts:out,trades:tr.slice(0,300),at:new Date().toISOString()}};
var publish=async function(){setBusy(!0);setMsg("");try{var sb=await kvClient();var u=(await sb.auth.getUser()).data.user;if(!u)throw new Error("Sign in to cloud sync first (bottom of the sidebar).");var slug=cfg.slug||Array.from(crypto.getRandomValues(new Uint8Array(10))).map(function(b){return"abcdefghijkmnpqrstuvwxyz23456789"[b%32]}).join("");
var res=await sb.from("public_shares").upsert({slug:slug,user_id:u.id,data:build(),updated_at:new Date().toISOString()},{onConflict:"user_id"});if(res.error)throw res.error;
save({slug:slug,accounts:sel,dollars:dollars,trades:showT,title:title,bio:bio,publishedAt:new Date().toISOString()});setMsg(cfg.slug?"Public page updated.":"Your public link is live.")}catch(e){setMsg(e.message||"Couldn't publish.")}setBusy(!1)};
var stop=async function(){if(!window.confirm("Stop sharing? The link will stop working."))return;setBusy(!0);try{var sb=await kvClient();var res=await sb.from("public_shares").delete().eq("slug",cfg.slug);if(res.error)throw res.error;save({slug:null,publishedAt:null});setMsg("Sharing stopped. The old link no longer works.")}catch(e){setMsg(e.message||"Couldn't stop sharing.")}setBusy(!1)};
var copy=function(){try{navigator.clipboard.writeText(link)}catch(e){}setCopied(!0);setTimeout(function(){setCopied(!1)},1500)};
var tog=function(id){setSel(sel.indexOf(id)>=0?sel.filter(function(x){return x!==id}):sel.concat([id]))};
return h("div",{className:"kvs"},
h("div",{className:"kvs-link"+(link?" on":"")},h("div",null,h("h3",null,link?"Your journal is public":"Share your journal"),h("p",null,link?"Anyone with this link can see a read-only snapshot. Last updated "+(cfg.publishedAt?new Date(cfg.publishedAt).toLocaleString():"")+".":"Publish a read-only page with your stats, calendar and trades. Notes, screenshots and account logins are never shared.")),
link?h("div",{className:"kvs-url"},h("input",{readOnly:!0,value:link,onFocus:function(e){e.target.select()}}),h("button",{type:"button",className:"kvs-b",onClick:copy},copied?"Copied":"Copy link"),h("a",{className:"kvs-b",href:link,target:"_blank",rel:"noopener"},"Open")):null),
h("div",{className:"kvs-grid"},
h("div",{className:"kvs-card"},h("label",null,"Name on the page"),h("input",{className:"kvs-in",value:title,placeholder:"e.g. ANCM",maxLength:60,onChange:function(e){setTitle(e.target.value)}}),h("label",null,"Short bio (optional)"),h("textarea",{className:"kvs-in",rows:2,maxLength:240,value:bio,placeholder:"Gold trader · The5ers funded",onChange:function(e){setBio(e.target.value)}})),
h("div",{className:"kvs-card"},h("label",null,"What to show"),
h("button",{type:"button",className:"kvs-opt"+(dollars?" on":""),onClick:function(){setDollars(!dollars)}},h("i",null),h("span",null,h("b",null,"Show dollar amounts"),h("em",null,dollars?"Visitors see $ P&L":"Visitors see % of account size only"))),
h("button",{type:"button",className:"kvs-opt"+(showT?" on":""),onClick:function(){setShowT(!showT)}},h("i",null),h("span",null,h("b",null,"Show trade list"),h("em",null,"Date, symbol, side and result")))),
h("div",{className:"kvs-card kvs-acc"},h("label",null,"Accounts to include"),accs.map(function(a){return h("button",{key:a.id,type:"button",className:"kvs-opt"+(sel.indexOf(a.id)>=0?" on":""),onClick:function(){tog(a.id)}},h("i",null),h("span",null,h("b",null,(a.firm||"")+" "+(a.label||"")),h("em",null,(a.phase||"")+" · "+(a.status||""))))}))),
h("div",{className:"kvs-act"},h("button",{type:"button",className:"kvs-pub",disabled:busy||!sel.length,onClick:publish},busy?"Working…":link?"Update public page":"Create public link"),link?h("button",{type:"button",className:"kvs-stop",disabled:busy,onClick:stop},"Stop sharing"):null,msg?h("span",{className:"kvs-msg"},msg):null),
h("p",{className:"kvs-note"},"The page is a snapshot. Press Update after new trades to refresh it."))}
'''
k=s.index('var Je=['); s=s[:k]+comp+s[k:]
old='{id:"accounts",hue:"#14b8a6",label:"Accounts & rules"'
assert old in s
s=s.replace(old,'{id:"share",hue:"#f43f5e",label:"Public link",short:"Share",icon:KvShareIcon,group:"Setup"},'+old,1)
old2='cards:"Shareable PnL cards",'; assert old2 in s
s=s.replace(old2,old2+'share:"Share a read-only page of your journal",',1)
old3='l==="accounts"&&v.default.createElement(dn,null),'; assert old3 in s
s=s.replace(old3,old3+'l==="share"&&v.default.createElement(KvShare,null),',1)
css='''.kvs{display:flex;flex-direction:column;gap:14px;max-width:1100px}
.kvs-link,.kvs-card{border-radius:16px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.025);padding:18px}
.kvs-link{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between}
.kvs-link.on{border-color:rgba(43,207,134,.35);background:linear-gradient(90deg,rgba(43,207,134,.07),transparent)}
.kvs-link h3{margin:0;font-size:18px;font-weight:600;color:#f4f5f7}.kvs-link p{margin:4px 0 0;font-size:13px;color:#8b919c;max-width:560px;line-height:1.5}
.kvs-url{display:flex;gap:8px;flex:1 1 380px;max-width:560px}
.kvs-url input{flex:1;min-width:0;height:38px;padding:0 12px;border-radius:10px;border:1px solid rgba(255,255,255,.12);background:rgba(0,0,0,.3);color:#f4f5f7;font-family:'Geist Mono',monospace;font-size:12.5px}
.kvs-b{display:inline-flex;align-items:center;height:38px;padding:0 14px;border-radius:10px;border:1px solid rgba(255,255,255,.14);background:transparent;color:#e6e7ea;font:inherit;font-size:13px;cursor:pointer;text-decoration:none;white-space:nowrap}
.kvs-b:hover{border-color:rgba(255,255,255,.35)}
.kvs-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.kvs-card label{display:block;margin:0 0 8px;font-size:12px;color:#8b919c}.kvs-card label:not(:first-child){margin-top:14px}
.kvs-in{width:100%;box-sizing:border-box;padding:10px 12px;border-radius:10px;border:1px solid rgba(255,255,255,.12);background:rgba(0,0,0,.3);color:#f4f5f7;font:inherit;font-size:13.5px;resize:vertical}
.kvs-opt{display:flex;gap:10px;align-items:flex-start;width:100%;text-align:left;padding:10px;margin-bottom:6px;border-radius:10px;border:1px solid rgba(255,255,255,.08);background:transparent;color:inherit;font:inherit;cursor:pointer}
.kvs-opt i{flex:0 0 auto;width:18px;height:18px;margin-top:1px;border-radius:5px;border:1.5px solid rgba(255,255,255,.3)}
.kvs-opt.on{border-color:rgba(43,207,134,.4);background:rgba(43,207,134,.06)}.kvs-opt.on i{background:#2bcf86 url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'><path d='M5 10.5l3 3 7-7' fill='none' stroke='%23062b19' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/></svg>") center/14px no-repeat;border-color:#2bcf86}
.kvs-opt b{display:block;font-size:13.5px;font-weight:600;color:#ececec}.kvs-opt em{display:block;margin-top:2px;font-style:normal;font-size:12px;color:#7d838e}
.kvs-acc{max-height:320px;overflow:auto}
.kvs-act{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.kvs-pub{height:42px;padding:0 20px;border-radius:999px;border:0;background:linear-gradient(180deg,#f4f5f7,#c4c7cd);color:#0a0a0a;font:inherit;font-weight:600;font-size:14px;cursor:pointer}.kvs-pub:disabled{opacity:.5;cursor:default}
.kvs-stop{height:42px;padding:0 16px;border-radius:999px;border:1px solid rgba(255,77,94,.45);background:transparent;color:#ff6b78;font:inherit;font-size:13.5px;cursor:pointer}
.kvs-msg{font-size:13px;color:#9aa0aa}.kvs-note{margin:0;font-size:12px;color:#6b717c}
html.light .kvs-link,html.light .kvs-card{background:#fff;border-color:rgba(0,0,0,.08)}html.light .kvs-link h3,html.light .kvs-opt b{color:#0c0d10}html.light .kvs-in,html.light .kvs-url input{background:#fff;color:#0c0d10;border-color:rgba(0,0,0,.12)}html.light .kvs-b{color:#0c0d10;border-color:rgba(0,0,0,.14)}html.light .kvs-opt{border-color:rgba(0,0,0,.08)}html.light .kvs-pub{background:#0c0d10;color:#fff}
@media (max-width:900px){.kvs-grid{grid-template-columns:1fr}}
'''
x=s.index('</style>'); s=s[:x]+css+s[x:]
open(p,'w',encoding='utf-8').write(s); print('ok')
