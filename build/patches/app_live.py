import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'KvAlerts' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)

helpers=r'''
var kvNyOff=function(ms){try{var d=new Date(ms),p={};new Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",hourCycle:"h23",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit"}).formatToParts(d).forEach(function(x){p[x.type]=x.value});return(Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute)-Math.floor(ms/6e4)*6e4)/36e5}catch(e){return -5}};
var kvYmd=function(ms){var d=new Date(ms);return d.getUTCFullYear()+"-"+String(d.getUTCMonth()+1).padStart(2,"0")+"-"+String(d.getUTCDate()).padStart(2,"0")};
var kvInstant=function(str,tz){var m=String(str||"").match(/^(\d{4})-(\d{2})-(\d{2})(?:T(\d{2}):(\d{2}))?/);if(!m)return null;var u=Date.UTC(+m[1],+m[2]-1,+m[3],+(m[4]||12),+(m[5]||0));
if(tz==="utc")return u;if(tz==="broker"){var g=u-7*36e5;return g-kvNyOff(g)*36e5}return new Date(+m[1],+m[2]-1,+m[3],+(m[4]||12),+(m[5]||0)).getTime()};
var kvFirmDay=function(ms,reset){if(reset==="utc0")return kvYmd(ms);return kvYmd(ms+kvNyOff(ms)*36e5+7*36e5)};
function kvShiftDay(t,e){if(!e||!e.dayReset||!Array.isArray(t)||!t.length)return t;try{var now=Date.now(),lt=new Date(),loc=lt.getFullYear()+"-"+String(lt.getMonth()+1).padStart(2,"0")+"-"+String(lt.getDate()).padStart(2,"0"),
off=Math.round((Date.parse(loc+"T00:00:00Z")-Date.parse(kvFirmDay(now,e.dayReset)+"T00:00:00Z"))/864e5);
return t.map(function(q){var ms=kvInstant(q.date,e.tradeTz||"local");if(ms==null)return q;var fd=Date.parse(kvFirmDay(ms,e.dayReset)+"T00:00:00Z")+off*864e5,tm=String(q.date||"").slice(10);return Object.assign({},q,{date:kvYmd(fd)+(tm||"T12:00")})})}catch(x){return t}}
'''
R('function re(t,e,r=[]){let a=e&&Number(e.size)||0','function re(t,e,r=[]){t=kvShiftDay(t,e);let a=e&&Number(e.size)||0')
k=s.index('function re(t,e,r=[]){'); s=s[:k]+helpers+s[k:]

# Objectives settings: day reset + trade time zone
sel=('h("label",null,"Day resets at",h("select",{value:i.dayReset||"",onChange:function(e){setAcc({dayReset:e.target.value})},style:{height:34,padding:"0 8px",borderRadius:10,border:"1px solid rgba(255,255,255,.12)",background:"rgba(0,0,0,.3)",color:"#f4f5f7",font:"inherit",fontSize:13,colorScheme:"dark"}},'
 'h("option",{value:""},"Midnight, as logged"),h("option",{value:"ny17"},"5 PM New York"),h("option",{value:"utc0"},"Midnight UTC"))),'
 'i.dayReset?h("label",null,"Trade times are in",h("select",{value:i.tradeTz||"local",onChange:function(e){setAcc({tradeTz:e.target.value})},style:{height:34,padding:"0 8px",borderRadius:10,border:"1px solid rgba(255,255,255,.12)",background:"rgba(0,0,0,.3)",color:"#f4f5f7",font:"inherit",fontSize:13,colorScheme:"dark"}},'
 'h("option",{value:"local"},"My time zone"),h("option",{value:"broker"},"MT5 server time (NY close)"),h("option",{value:"utc"},"UTC"))):null,')
R('h("label",null,"Consistency rule",h("span",null,', sel+'h("label",null,"Consistency rule",h("span",null,')

comp=r'''function kvLimits(a,trades){var rules=a.rules||Rt,size=Number(a.size)||0,st=null;try{st=re(trades,a)}catch(e){}
var bal=st?Number(st.balance)||size:size,todayNet=st&&st.daily?Number(st.daily.todayNet)||0:0,dayStart=bal-todayNet,dlRaw=Number(rules.maxDailyLoss)||0,dlUsd=rules.unit==="%"?dayStart*dlRaw/100:dlRaw,dlLevel=dayStart-dlUsd;
var mlLevel=st&&st.dd&&st.dd.floor!=null?Number(st.dd.floor):size-(function(){try{return Zt(rules.maxDrawdown,rules,size)}catch(e){return 0}})(),mlUsd=Math.max(1,size-mlLevel);
var lastT=trades.reduce(function(x,t){var d=String(t.date||"").slice(0,10);return d>x?d:x},"");return{bal:bal,dlUsd:dlUsd,dlLevel:dlLevel,mlLevel:mlLevel,mlUsd:(function(){try{return Number(Zt(rules.maxDrawdown,rules,size))||mlUsd}catch(e){return mlUsd}})(),lastT:lastT}}
function KvAlerts(){var X=Bt(),R=Er.default,h=R.createElement,S=X.state,cl=X.cloud,cli=cl&&cl.client,uid=cl&&cl.userId,
_l=R.useState([]),links=_l[0],setLinks=_l[1],_t=R.useState(0),tick=_t[0],setTick=_t[1],_o=R.useState(!1),openPos=_o[0],setOpenPos=_o[1],
_n=R.useState(function(){try{return typeof Notification!=="undefined"?Notification.permission:"unsupported"}catch(e){return"unsupported"}}),perm=_n[0],setPerm=_n[1],
_d=R.useState(function(){try{return JSON.parse(localStorage.getItem("kv.alerts.hide")||"{}")}catch(e){return{}}}),hid=_d[0],setHid=_d[1];
R.useEffect(function(){if(!cli||!uid)return;var go=function(){cli.from("sync_links").select("account_id,live,live_at").then(function(q){if(!q.error)setLinks(q.data||[])})};go();var iv=setInterval(go,20000);return function(){clearInterval(iv)}},[uid]);
R.useEffect(function(){var iv=setInterval(function(){setTick(function(x){return x+1})},30000);return function(){clearInterval(iv)}},[]);
var today=(function(){var d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")})();
var money=function(v){try{return String(tt(v)).replace(/^\+/,"")}catch(e){return"$"+Math.round(v).toLocaleString()}};
var liveOf=function(id){var l=links.find(function(x){return x.account_id===id});if(!l||!l.live||!l.live_at)return null;var age=(Date.now()-new Date(l.live_at).getTime())/1000;return age<180?Object.assign({age:age},l.live):null};
var alerts=[],act=X.account,actLive=null,actLim=null;
(S.accounts||[]).forEach(function(a){var stt="";try{stt=fe(a,S.trades||[])}catch(e){stt=a.status||""}if(/breach|fail|clos|archiv/i.test(stt))return;
var tr=(S.trades||[]).filter(function(t){return t.accountId===a.id}),L=kvLimits(a,tr),lv=liveOf(a.id),eq=lv?Number(lv.equity):L.bal,nm=[a.firm,a.label].filter(Boolean).join(" ");
if(act&&a.id===act.id){actLive=lv;actLim=L}
if(L.dlUsd>0){var left=eq-L.dlLevel,pc=left/L.dlUsd;if(pc<=0.25)alerts.push({k:a.id+":dl",lvl:pc<=0.1?"bad":"warn",t:nm+": "+(left<=0?"daily loss limit reached":money(Math.max(0,left))+" of daily loss left"),d:(lv?"Measured on live equity. ":"")+"Limit level "+money(L.dlLevel)+"."})}
var ml=eq-L.mlLevel;if(L.mlUsd>0&&ml/L.mlUsd<=0.25)alerts.push({k:a.id+":ml",lvl:ml/L.mlUsd<=0.1?"bad":"warn",t:nm+": "+(ml<=0?"max loss level reached":money(Math.max(0,ml))+" above the max loss level"),d:"Max loss level "+money(L.mlLevel)+"."});
if(a.phase==="Funded"&&a.fundedAt){var w=a.payoutWait!=null&&a.payoutWait!==""?Number(a.payoutWait):14,pays=(S.payouts||[]).filter(function(x){return x.accountId===a.id}).map(function(x){return String(x.date).slice(0,10)}).sort(),base=pays.length?pays[pays.length-1]:a.fundedAt,op="";try{op=Ct(base,w)}catch(e){}
if(op&&op<=today&&L.bal>Number(a.size||0))alerts.push({k:a.id+":pay:"+op,lvl:"ok",t:nm+": payout window is open",d:"Opened "+op+". Check your firm's minimums before requesting."})}
var lim=Number(a.inactivityDays)||60;if(L.lastT){var idle=Math.round((Date.parse(today)-Date.parse(L.lastT))/864e5);if(idle>=lim-7)alerts.push({k:a.id+":idle",lvl:idle>=lim-2?"bad":"warn",t:nm+": "+Math.max(0,lim-idle)+(lim-idle===1?" day":" days")+" until the inactivity limit",d:"Last trade "+L.lastT+". Place a trade before the limit to keep the account."})}});
var shown=alerts.filter(function(x){return hid[x.k]!==today});
R.useEffect(function(){if(perm!=="granted")return;var sent={};try{sent=JSON.parse(localStorage.getItem("kv.alerts.sent")||"{}")}catch(e){}var ch=!1;alerts.forEach(function(x){if(x.lvl==="ok"&&sent[x.k])return;var key=x.k+"|"+today+"|"+x.lvl;if(sent[key])return;sent[key]=1;ch=!0;try{new Notification("Kivo",{body:x.t+". "+x.d,tag:x.k})}catch(e){}});if(ch)try{localStorage.setItem("kv.alerts.sent",JSON.stringify(sent))}catch(e){}},[alerts.map(function(x){return x.k+x.lvl}).join(","),perm]);
var hide=function(k){var nh=Object.assign({},hid);nh[k]=today;setHid(nh);try{localStorage.setItem("kv.alerts.hide",JSON.stringify(nh))}catch(e){}};
var askPerm=function(){try{Notification.requestPermission().then(function(r){setPerm(r)})}catch(e){}};
var col={bad:["rgba(244,63,94,.10)","rgba(244,63,94,.35)","#fda4af"],warn:["rgba(251,191,36,.08)","rgba(251,191,36,.32)","#fcd34d"],ok:["rgba(52,211,153,.08)","rgba(52,211,153,.3)","#6ee7b7"]};
var row=function(x){var c=col[x.lvl];return h("div",{key:x.k,role:x.lvl==="bad"?"alert":"status",style:{display:"flex",alignItems:"flex-start",gap:12,padding:"10px 14px",borderRadius:14,background:c[0],border:"1px solid "+c[1]}},
h("span",{"aria-hidden":"true",style:{width:8,height:8,borderRadius:99,background:c[2],marginTop:7,flex:"0 0 8px"}}),
h("div",{style:{flex:1,minWidth:0}},h("p",{style:{margin:0,fontSize:13.5,fontWeight:600,color:c[2]}},x.t),h("p",{style:{margin:"2px 0 0",fontSize:12.5,color:"#a1a1aa"}},x.d)),
h("button",{type:"button",onClick:function(){hide(x.k)},"aria-label":"Hide until tomorrow",style:{background:"transparent",border:0,color:"#71717a",fontSize:18,lineHeight:1,cursor:"pointer",padding:"0 2px"}},"\u00d7"))};
var live=null;if(act&&actLive&&actLim){var eqv=Number(actLive.equity),fl=Number(actLive.floating)||0,dl=actLim.dlUsd>0?eqv-actLim.dlLevel:null,pos=actLive.positions||[];
live=h("div",{style:{borderRadius:16,border:"1px solid rgba(255,255,255,.08)",background:"rgba(255,255,255,.025)",padding:"12px 14px"}},
h("div",{style:{display:"flex",flexWrap:"wrap",alignItems:"center",gap:"8px 22px"}},
h("span",{style:{display:"inline-flex",alignItems:"center",gap:7,fontSize:12.5,color:"#6ee7b7"}},h("span",{className:"kv-livedot","aria-hidden":"true"}),"Live from MT5"),
[["Equity",money(eqv)],["Floating",(fl>=0?"+":"")+money(fl)],["Open trades",String(actLive.open_count||0)],dl!=null?["Daily loss left on equity",money(Math.max(0,dl))]:null,["Max loss room",money(Math.max(0,eqv-actLim.mlLevel))]].filter(Boolean).map(function(v,ix){return h("span",{key:ix,style:{fontSize:12.5,color:"#a1a1aa"}},v[0]+" ",h("b",{style:{color:v[0]==="Floating"?(fl>=0?"#6ee7b7":"#fda4af"):"#f4f4f5",fontWeight:600}},v[1]))}),
pos.length?h("button",{type:"button",onClick:function(){setOpenPos(!openPos)},style:{marginLeft:"auto",background:"transparent",border:0,color:"#a1a1aa",fontSize:12.5,cursor:"pointer"}},openPos?"Hide open trades":"Show open trades"):null),
openPos&&pos.length?h("div",{style:{marginTop:10,display:"grid",gap:6}},pos.map(function(q,ix){var pr=Number(q.profit)||0;return h("div",{key:ix,style:{display:"flex",flexWrap:"wrap",gap:"4px 16px",fontSize:12.5,color:"#a1a1aa",padding:"6px 10px",borderRadius:10,background:"rgba(0,0,0,.25)"}},
h("b",{style:{color:"#f4f4f5"}},q.symbol),h("span",{style:{color:q.side==="buy"?"#6ee7b7":"#fda4af"}},q.side==="buy"?"Long":"Short"),h("span",null,q.volume+" lots"),h("span",null,q.open_price+" \u2192 "+q.price),q.sl&&Number(q.sl)?h("span",null,"SL "+q.sl):h("span",{style:{color:"#fcd34d"}},"No stop loss"),h("b",{style:{marginLeft:"auto",color:pr>=0?"#6ee7b7":"#fda4af"}},(pr>=0?"+":"")+money(pr)))})):null)}
if(!shown.length&&!live&&perm!=="default")return null;
return h("div",{style:{display:"grid",gap:8,marginBottom:16}},live,shown.map(row),
perm==="default"&&(shown.length||alerts.length||(S.accounts||[]).length)?h("div",{style:{display:"flex",alignItems:"center",gap:10,fontSize:12.5,color:"#71717a"}},"Get a notification on this computer when a limit gets close.",h("button",{type:"button",onClick:askPerm,style:{padding:"5px 12px",borderRadius:99,border:"1px solid rgba(255,255,255,.14)",background:"transparent",color:"#e4e4e7",font:"inherit",fontSize:12.5,cursor:"pointer"}},"Turn on alerts")):null)}
'''
k=s.index('function KvSync(){'); s=s[:k]+comp+s[k:]
R('l==="overview"&&v.default.createElement(Ko,null),','v.default.createElement(KvAlerts,null),l==="overview"&&v.default.createElement(Ko,null),')
css='<style>.kv-livedot{width:8px;height:8px;border-radius:99px;background:#34d399;box-shadow:0 0 0 0 rgba(52,211,153,.6);animation:kvlive 1.8s infinite}@keyframes kvlive{70%{box-shadow:0 0 0 7px rgba(52,211,153,0)}100%{box-shadow:0 0 0 0 rgba(52,211,153,0)}}@media (prefers-reduced-motion:reduce){.kv-livedot{animation:none}}</style>'
k=s.index('</head>'); s=s[:k]+css+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok')
