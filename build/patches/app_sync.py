import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'KvSync' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# 4th card in "Add your trades"
R('{t:"Type it in",d:"Quick add takes',
  '{t:"Auto sync",d:"Connect MetaTrader 5 once. Every closed trade lands in this account by itself.",b:"Set up sync",on:function(){window.dispatchEvent(new CustomEvent("kv-sync-open"))},i:ic([h("path",{key:1,d:"M20 11a8 8 0 0 0-14.3-4.9L4 8"}),h("path",{key:2,d:"M4 4v4h4"}),h("path",{key:3,d:"M4 13a8 8 0 0 0 14.3 4.9L20 16"}),h("path",{key:4,d:"M20 20v-4h-4"})])},{t:"Type it in",d:"Quick add takes')
comp=r'''function kvSyncTrade(r,acc){var t=r.trade||{},n=function(v){v=Number(v);return isFinite(v)?v:0},d=function(x){x=String(x||"");var m=x.match(/^(\d{4})\.(\d{2})\.(\d{2}) (\d{2}):(\d{2})/);return m?m[1]+"-"+m[2]+"-"+m[3]+"T"+m[4]+":"+m[5]:new Date().toISOString().slice(0,16)};
var c=n(t.commission)+n(t.swap)+n(t.fee),g=n(t.profit),f=0;if(c<0)f=-c;else g=g+c;
return{id:Nt(),accountId:acc,date:d(t.open_time),symbol:String(t.symbol||"").slice(0,24),direction:t.side==="sell"?"Short":"Long",entry:n(t.open_price)||"",exit:n(t.close_price)||"",sl:n(t.sl)||"",tp:n(t.tp)||"",size:String(n(t.volume)),pointValue:"",gross:Math.round(g*100)/100,fees:Math.round(f*100)/100,risk:"",leverage:"",margin:"",roe:"",session:"",setup:"",emotion:"",mistakes:[],screenshot:"",screenshotAfter:"",notes:"Synced from MT5"+(t.close_time?" \u00b7 closed "+String(t.close_time):""),rating:0,rulesFollowed:[],imported:!0,synced:!0,extId:"mt5:"+String(r.ticket||t.ticket)}}
function KvSync(){var X=Bt(),R=Er.default,h=R.createElement,st=X.state,cl=X.cloud,cli=cl&&cl.client,uid=cl&&cl.userId,
_o=R.useState(!1),open=_o[0],setOpen=_o[1],_a=R.useState(""),accId=_a[0],setAcc=_a[1],_l=R.useState([]),links=_l[0],setLinks=_l[1],_b=R.useState(!1),busy=_b[0],setBusy=_b[1],_m=R.useState(""),msg=_m[0],setMsg=_m[1],
ref=R.useRef(st);ref.current=st;
var host="https://vaxamufrewnsujgyrpwn.supabase.co";
var loadLinks=function(){if(!cli)return;cli.from("sync_links").select("token,account_id,last_seen").then(function(q){if(!q.error)setLinks(q.data||[])})};
var pull=function(){if(!cli||!uid)return;cli.from("mt5_inbox").select("id,account_id,ticket,trade").order("id").limit(500).then(function(q){var rows=q.data||[];if(q.error||!rows.length)return;
var S=ref.current,accs={},have={};(S.accounts||[]).forEach(function(a){accs[a.id]=1});(S.trades||[]).forEach(function(t){t.extId&&(have[t.extId]=1)});
var add=[];rows.forEach(function(r){if(!accs[r.account_id])return;var t=kvSyncTrade(r,r.account_id);if(have[t.extId])return;have[t.extId]=1;add.push(t)});
if(add.length){X.set(function(S2){var ex={};(S2.trades||[]).forEach(function(t){t.extId&&(ex[t.extId]=1)});var fresh=add.filter(function(t){return!ex[t.extId]});return fresh.length?Object.assign({},S2,{trades:fresh.concat(S2.trades||[])}):S2});try{ut(add.length+(add.length===1?" trade":" trades")+" synced from MT5")}catch(e){}}
setTimeout(function(){cli.from("mt5_inbox").delete().in("id",rows.map(function(r){return r.id})).then(function(){})},1500)})};
R.useEffect(function(){if(!uid)return;pull();var iv=setInterval(pull,45000),fo=function(){pull()};window.addEventListener("focus",fo);return function(){clearInterval(iv);window.removeEventListener("focus",fo)}},[uid]);
R.useEffect(function(){var f=function(){setMsg("");setAcc(st.activeId||(st.accounts&&st.accounts[0]&&st.accounts[0].id)||"");setOpen(!0);loadLinks()};window.addEventListener("kv-sync-open",f);return function(){window.removeEventListener("kv-sync-open",f)}},[st.activeId,cli]);
if(!open)return null;
var close=function(){setOpen(!1)},link=links.find(function(l){return l.account_id===accId}),accs=(st.accounts||[]);
var create=function(){if(!cli||!accId)return;setBusy(!0);setMsg("");cli.from("sync_links").insert({account_id:accId}).select("token,account_id,last_seen").then(function(q){setBusy(!1);if(q.error){setMsg("Could not create a key: "+q.error.message)}else loadLinks()})};
var off=function(){if(!cli||!link)return;setBusy(!0);cli.from("sync_links").delete().eq("token",link.token).then(function(){setBusy(!1);loadLinks();setMsg("Sync turned off for this account. The old key no longer works.")})};
var copy=function(v,lab){try{navigator.clipboard.writeText(v);setMsg(lab+" copied")}catch(e){setMsg("Copy failed, select it by hand")}};
var ago=function(x){if(!x)return"Waiting for MT5 to connect";var m=Math.round((Date.now()-new Date(x).getTime())/60000);return"Connected \u00b7 last seen "+(m<1?"just now":m<60?m+" min ago":m<1440?Math.round(m/60)+" h ago":Math.round(m/1440)+" d ago")};
var step=function(nb,title,body){return h("li",{style:{display:"flex",gap:12}},h("span",{style:{flex:"0 0 24px",width:24,height:24,borderRadius:99,display:"flex",alignItems:"center",justifyContent:"center",fontSize:11.5,fontWeight:600,background:"rgba(255,255,255,.07)",color:"#e4e4e7"}},nb),h("div",{style:{minWidth:0,flex:1}},h("p",{className:"text-[13px] font-medium text-zinc-100"},title),h("div",{className:"text-[12.5px] leading-relaxed text-zinc-400 mt-0.5"},body)))};
var code=function(v,lab){return h("div",{style:{marginTop:6,display:"flex",alignItems:"center",gap:8}},h("code",{style:{flex:1,minWidth:0,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap",fontSize:12,padding:"6px 10px",borderRadius:8,background:"rgba(0,0,0,.4)",border:"1px solid rgba(255,255,255,.08)",color:"#e4e4e7"}},v),h("button",{type:"button",onClick:function(){copy(v,lab)},style:{fontSize:12,padding:"6px 10px",borderRadius:8,border:"1px solid rgba(255,255,255,.12)",color:"#e4e4e7",background:"transparent"}},"Copy"))};
var body;
if(!uid)body=h("p",{className:"text-[13px] text-zinc-400 leading-relaxed"},"Auto sync sends trades through your Kivo account, so sign in first. Your journal stays the same after you sign in.");
else body=h("div",{style:{display:"flex",flexDirection:"column",gap:16}},
h("label",{className:"block"},h("span",{className:"text-[12px] text-zinc-500"},"Kivo account to fill"),h("select",{value:accId,onChange:function(e){setAcc(e.target.value);setMsg("")},style:{marginTop:4,width:"100%",padding:"8px 12px",borderRadius:12,background:"rgba(0,0,0,.4)",border:"1px solid rgba(255,255,255,.1)",fontSize:13.5,color:"#f4f4f5"}},accs.map(function(a){return h("option",{key:a.id,value:a.id},[a.firm,a.label||a.name].filter(Boolean).join(" \u00b7 ")||"Account")}))),
link?h("div",{style:{borderRadius:16,border:"1px solid rgba(52,211,153,.2)",background:"rgba(52,211,153,.05)",padding:12}},h("div",{className:"flex items-center gap-2 text-[12.5px] "+(link.last_seen?"text-emerald-300":"text-amber-300")},h("span",{style:{width:8,height:8,borderRadius:99,background:link.last_seen?"#34d399":"#fbbf24"}}),ago(link.last_seen)),h("p",{className:"text-[12px] text-zinc-500 mt-2"},"Sync key for this account"),code(link.token,"Sync key"),h("button",{type:"button",disabled:busy,onClick:off,className:"mt-2 text-[12px] text-zinc-500 hover:text-rose-300"},"Turn off sync for this account")):
h("button",{type:"button",disabled:busy||!accId,onClick:create,style:{width:"100%",padding:"10px 0",borderRadius:12,background:"#fff",color:"#000",fontSize:13.5,fontWeight:600,opacity:busy?.6:1}},busy?"Creating\u2026":"Create a sync key for this account"),
h("ol",{style:{display:"flex",flexDirection:"column",gap:14,margin:0,padding:0,listStyle:"none"}},
step(1,"Download Kivo Sync",h("span",null,h("a",{href:"/KivoSync.mq5",download:"KivoSync.mq5",className:"text-zinc-100 underline underline-offset-2"},"KivoSync.mq5")," is a small reader for MT5. It never opens, closes or changes trades.")),
step(2,"Add it to MT5","In MT5 open File \u2192 Open Data Folder \u2192 MQL5 \u2192 Experts and put the file there. Open it in MetaEditor (Tools \u2192 MetaQuotes Language Editor) and press Compile."),
step(3,"Allow Kivo to receive trades",h("span",null,"Tools \u2192 Options \u2192 Expert Advisors: tick \u201cAllow WebRequest for listed URL\u201d and add this address.",code(host,"Address"))),
step(4,"Attach it to one chart","Drag Kivo Sync from the Navigator onto any chart, paste your sync key, and turn on Algo Trading. The chart shows \u201cconnected\u201d when it works.")),
h("p",{className:"text-[11.5px] text-zinc-500 leading-relaxed"},"Only trades closed after you attach it are sent, unless you set HistoryDays. New trades appear here within about a minute while Kivo is open. Some prop firms limit EAs on their accounts; Kivo Sync only reads history, but check your firm's rules. Your MT5 login and password never leave MT5."));
return (0,Ao.createPortal)(h("div",{style:{position:"fixed",inset:0,zIndex:9999,display:"flex",alignItems:"center",justifyContent:"center",padding:16,background:"rgba(0,0,0,.72)",backdropFilter:"blur(4px)"},onClick:function(e){e.target===e.currentTarget&&close()}},
h("div",{role:"dialog","aria-modal":"true","aria-label":"Auto sync",style:{width:"100%",maxWidth:520,maxHeight:"90vh",overflowY:"auto",borderRadius:24,border:"1px solid rgba(255,255,255,.09)",background:"#0d0f13",padding:24,boxShadow:"0 30px 80px rgba(0,0,0,.6)"}},
h("div",{style:{display:"flex",alignItems:"flex-start",justifyContent:"space-between",gap:12,marginBottom:16}},h("div",null,h("h3",{className:"text-[17px] font-semibold text-zinc-100"},"Auto sync from MetaTrader 5"),h("p",{className:"text-[12.5px] text-zinc-500 mt-0.5"},"One sync key per Kivo account. Closed trades land in it by themselves.")),h("button",{type:"button",onClick:close,"aria-label":"Close",className:"text-zinc-500 hover:text-zinc-200 text-[20px] leading-none px-1"},"\u00d7")),
body,msg?h("p",{className:"mt-3 text-[12.5px] text-zinc-300"},msg):null)),document.body);}
'''
k=s.index('function KvAddWays(){'); s=s[:k]+comp+s[k:]
R('l==="analytics"&&v.default.createElement(KvAnalytics,null),','l==="analytics"&&v.default.createElement(KvAnalytics,null),v.default.createElement(KvSync,null),')
open(p,'w',encoding='utf-8').write(s);print('ok')
