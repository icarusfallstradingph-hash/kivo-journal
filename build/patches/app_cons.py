import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'KvCons' not in s
comp=r'''var KvConsIcon=function(p){var h=Er.default.createElement;return h("svg",{viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:1.8,strokeLinecap:"round",strokeLinejoin:"round",className:p.className,style:p.style},h("path",{d:"M4 20V10M10 20V4M16 20v-7M21 8H2.5"}))};
function KvCons(){var R=Er.default,h=R.createElement,X=Bt(),i=X.account,n=X.trades||[];
var rules=i?i.rules:Rt,size=i&&Number(i.size)||0;
var st=R.useMemo(function(){try{return i?re(n,i):null}catch(e){return null}},[n,i]);
var _p=R.useState(Number(rules.consistency)||50),pct=_p[0],setPct=_p[1];
var _m=R.useState("journal"),mode=_m[0],setMode=_m[1];
var _t=R.useState(""),txt=_t[0],setTxt=_t[1];
var _g=R.useState(""),tgt=_g[0],setTgt=_g[1];var _pr=R.useState("all"),per=_pr[0],setPer=_pr[1];
R.useEffect(function(){setPct(Number(rules.consistency)||50)},[i&&i.id]);
var target=tgt!==""?Number(tgt)||0:(function(){try{return Zt(rules.profitTarget,rules,size)}catch(e){return 0}})();
var days=[];
var MN=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],mLabel=function(m){return MN[Number(m.slice(5,7))-1]+" "+m.slice(0,4)},dLabel=function(k){return /^\d{4}-\d{2}-\d{2}$/.test(k)?MN[Number(k.slice(5,7))-1]+" "+Number(k.slice(8,10))+", "+k.slice(0,4):k};
var allKeys=st&&st.byDay?Object.keys(st.byDay).sort():[],months=allKeys.reduce(function(a,k){var m=k.slice(0,7);if(a.indexOf(m)<0)a.push(m);return a},[]).reverse(),fAt=i&&i.fundedAt||"";
var perLabel=per==="all"?"All time":per==="funded"?"Since "+dLabel(fAt):mLabel(per);
if(mode==="journal"&&st&&st.byDay){days=allKeys.filter(function(k){return per==="all"?true:per==="funded"?(!fAt||k>=fAt):k.slice(0,7)===per}).map(function(k){return{k:dLabel(k),v:st.byDay[k].net||0}})}
else{days=txt.split(/[\s,;]+/).filter(Boolean).map(function(x,j){return{k:"Day "+(j+1),v:Number(String(x).replace(/[^0-9.\-]/g,""))||0}})}
var total=days.reduce(function(a,d){return a+d.v},0),best=days.reduce(function(a,d){return d.v>a?d.v:a},0),bestDay=days.reduce(function(a,d){return !a||d.v>a.v?d:a},null);
var pos=days.reduce(function(a,d){return d.v>0?a+d.v:a},0);var p=Math.min(99,Math.max(1,Number(pct)||50))/100,share=pos>0?best/pos:0,ok=pos>0&&share<=p+1e-9;
var need=best>0?best/p:0,remain=Math.max(0,need-pos),toTarget=Math.max(0,target-total),cap=pos>0?p*pos/(1-p):0,dayCap=pos>0?p*pos:0;
var winDays=days.filter(function(d){return d.v>0}),avgWin=winDays.length?winDays.reduce(function(a,d){return a+d.v},0)/winDays.length:0;
var stillNeed=Math.max(remain,toTarget),estDays=stillNeed>0&&avgWin>0?Math.ceil(stillNeed/Math.min(avgWin,Math.max(cap,1))):0;
var f=function(x){return(x<0?"-$":"$")+Math.abs(Math.round(x)).toLocaleString("en-US")};
var card=function(lbl,val,sub,col){return h("div",{className:"kvc-stat"},h("span",null,lbl),h("b",{style:col?{color:col}:null},val),sub?h("em",null,sub):null)};
var setAcc=function(patch){if(!i||!X.set)return;X.set(function(S){return Object.assign({},S,{accounts:S.accounts.map(function(a){return a.id===i.id?Object.assign({},a,patch):a})})})};
var today=new Date(),ymd=function(d){return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")},dayDiff=function(a,b){return Math.round((new Date(b+"T00:00:00")-new Date(a+"T00:00:00"))/864e5)};
var bal=st?Number(st.balance)||size:size,todayNet=st&&st.daily?Number(st.daily.todayNet)||0:0,dayStart=bal-todayNet;
var dlRaw=Number(rules.maxDailyLoss)||0,dlUsd=rules.unit==="%"?dayStart*dlRaw/100:dlRaw,dlLevel=dayStart-dlUsd,dlLeft=bal-dlLevel;
var mlLevel=st&&st.dd&&st.dd.floor!=null?Number(st.dd.floor):size-(function(){try{return Zt(rules.maxDrawdown,rules,size)}catch(e){return 0}})(),mlLeft=bal-mlLevel;
var lastT=n.reduce(function(a,t){var d=String(t.date||"").slice(0,10);return d>a?d:a},""),inactLim=Number(i&&i.inactivityDays)||60,idle=lastT?Math.max(0,dayDiff(lastT,ymd(today))):0;
var funded=i&&i.fundedAt||"",wait=i&&i.payoutWait!=null&&i.payoutWait!==""?Number(i.payoutWait):14,since=funded?dayDiff(funded,ymd(today)):null,payLeft=since==null?null:Math.max(0,wait-since);
var profit=bal-size,split=Number(rules.split)||80,share80=Math.max(0,profit)*split/100;
var ocard=function(lbl,big,sub,tag,tone,extra){return h("div",{className:"kvo-card"},h("div",{className:"kvo-h"},h("span",null,lbl),tag?h("em",{className:"kvo-tag "+(tone||"")},tag):null),h("b",null,big),h("p",null,sub),extra||null)};
var pctUsed=function(a,b){return b>0?Math.min(1,Math.max(0,a/b)):0};
var objectives=i?h("div",{className:"kvo"},
h("div",{className:"kvo-top"},h("div",null,h("h3",null,"Trading objectives"),h("p",null,(i.firm||"")+" "+(i.label||"")+" · balance "+f(bal)+" · today "+(todayNet>=0?"+":"")+f(todayNet))),
h("div",{className:"kvo-set"},
h("label",null,"Funded since",h("input",{type:"date",value:funded,max:ymd(today),onChange:function(e){setAcc({fundedAt:e.target.value})}})),
h("label",null,"First payout after",h("span",null,h("input",{type:"number",min:0,value:wait,onChange:function(e){setAcc({payoutWait:e.target.value})}}),"days")),
h("label",null,"Inactivity limit",h("span",null,h("input",{type:"number",min:1,value:inactLim,onChange:function(e){setAcc({inactivityDays:e.target.value})}}),"days")))),
h("div",{className:"kvo-grid"},
ocard("Inactivity",idle+" / "+inactLim,lastT?"Last trade "+lastT+". Trade within "+inactLim+" days.":"No trades yet",idle<inactLim*0.75?"On track":idle<inactLim?"Trade soon":"Breached",idle<inactLim*0.75?"ok":idle<inactLim?"warn":"bad",h("div",{className:"kvo-bar"},h("i",{style:{width:pctUsed(idle,inactLim)*100+"%"}}))),
ocard("Max daily loss",dlUsd?f(dlLeft)+" left":"No limit set",dlUsd?"Level: "+f(dlLevel)+(rules.unit==="%"?" ("+dlRaw+"%)":""):"Add it in Accounts & rules",dlUsd?(dlLeft>dlUsd*0.4?"Safe":dlLeft>0?"Careful":"Breached"):null,dlLeft>dlUsd*0.4?"ok":dlLeft>0?"warn":"bad",dlUsd?h("div",{className:"kvo-bar"},h("i",{className:"red",style:{width:pctUsed(dlUsd-dlLeft,dlUsd)*100+"%"}})):null),
ocard("Max loss",f(mlLeft)+" left","Level: "+f(mlLevel)+(rules.unit==="%"&&rules.maxDrawdown?" ("+rules.maxDrawdown+"%)":""),mlLeft>0?"Safe":"Breached",mlLeft>0?"ok":"bad"),
ocard("Payout",f(share80),split+"/"+(100-split)+" split on "+f(Math.max(0,profit))+" profit",funded?(payLeft>0?"In "+payLeft+(payLeft===1?" day":" days"):"Eligible"):"Set funded date",funded?(payLeft>0?"info":"ok"):"warn",h("p",{className:"kvo-note"},funded?"Funded "+since+(since===1?" day":" days")+" ago · payouts open "+wait+" days after activation.":"Pick the date your funded account was activated above.")),
ocard("Consistency rule",pos>0?(share*100).toFixed(2)+"%":"–","Max "+Math.round(p*100)+"% profit in one day · "+perLabel,pos<=0?"No profit yet":ok?"Within range":"Over limit",pos<=0?"info":ok?"ok":"bad"),
ocard("Profit goal",(profit>=0?"+":"")+f(profit),"Goal: "+f(target),target>0&&profit>=target?"Reached":"In progress",target>0&&profit>=target?"ok":"info",h("div",{className:"kvo-bar"},h("i",{className:"green",style:{width:pctUsed(profit,target)*100+"%"}}))))):null;
var maxAbs=days.reduce(function(a,d){return Math.max(a,Math.abs(d.v))},1),capLine=Math.max(dayCap,0);
return h("div",{className:"kvc"},objectives,
h("div",{className:"kvc-sub"},h("h3",null,"Consistency calculator"),h("p",null,"Test your next days against the rule.")),
h("div",{className:"kvc-top"},
h("div",{className:"kvc-ctrl"},h("label",null,"Consistency rule"),h("div",{className:"kvc-chips"},[20,30,40,50].map(function(v){return h("button",{key:v,type:"button",className:"kvc-chip"+(Number(pct)===v?" on":""),onClick:function(){setPct(v)}},v+"%")}),h("div",{className:"kvc-num"},h("input",{type:"number",min:1,max:99,value:pct,onChange:function(e){setPct(e.target.value)}}),h("span",null,"%"))),h("p",null,"No single day can be more than this share of the profit from your winning days.")),
h("div",{className:"kvc-ctrl"},h("label",null,"Profit target"),h("div",{className:"kvc-num kvc-wide"},h("span",null,"$"),h("input",{type:"number",placeholder:String(Math.round(target)||""),value:tgt,onChange:function(e){setTgt(e.target.value)}})),h("p",null,i?"From "+(i.firm||"")+" "+(i.label||"")+" rules. Type to override.":"Set a target.")),
h("div",{className:"kvc-ctrl"},h("label",null,"Daily P&L from"),h("div",{className:"kvc-chips"},h("button",{type:"button",className:"kvc-chip"+(mode==="journal"?" on":""),onClick:function(){setMode("journal")}},"My journal"),h("button",{type:"button",className:"kvc-chip"+(mode==="manual"?" on":""),onClick:function(){setMode("manual")}},"Type it in")),
mode==="manual"?h("textarea",{className:"kvc-ta",rows:2,placeholder:"e.g. 420, -150, 900, 310",value:txt,onChange:function(e){setTxt(e.target.value)}}):h("div",null,h("select",{className:"kvc-sel",value:per,onChange:function(e){setPer(e.target.value)}},h("option",{value:"all"},"All time"),fAt?h("option",{value:"funded"},"Since funded ("+dLabel(fAt)+")"):null,months.map(function(m){return h("option",{key:m,value:m},mLabel(m))})),h("p",null,days.length+" trading days in "+perLabel+".")))),
h("div",{className:"kvc-verdict "+(pos<=0?"idle":ok?"ok":"bad")},
h("div",{className:"kvc-ring",style:{"--v":Math.min(1,share/p)}},h("b",null,pos>0?(share*100).toFixed(1)+"%":"–"),h("span",null,"of "+Math.round(p*100)+"% max")),
h("div",null,h("h3",null,pos<=0?"No profit yet":ok?"You're within the rule":"Your best day is too big"),
h("p",null,pos<=0?"Consistency is measured once your total profit is above zero.":ok?"Your biggest day is "+f(best)+(bestDay?" ("+bestDay.k+")":"")+", "+(share*100).toFixed(2)+"% of "+f(pos)+" made on winning days"+(mode==="journal"?" ("+perLabel+")":"")+".":"Your biggest day is "+f(best)+(bestDay?" ("+bestDay.k+")":"")+". To pass you need "+f(need)+" total profit, so "+f(remain)+" more without another day that size."))),
h("div",{className:"kvc-stats"},
card("Total profit",f(total),days.length+" days",total>=0?"#2bcf86":"#ff4d5e"),
card("Biggest day",f(best),bestDay?bestDay.k:"",null),
card("Profit needed for the rule",f(remain),"Winning days must reach "+f(need),remain>0?"#ff8a95":"#2bcf86"),
card("Trading days",(function(){var md=Number(rules.minDays)||0,wd=days.length;return md?wd+" / "+md:String(wd)})(),(function(){var md=Number(rules.minDays)||0;return md?(days.length>=md?"Minimum days met":(md-days.length)+" more needed"):"No minimum set"})(),(Number(rules.minDays)||0)&&days.length>=(Number(rules.minDays)||0)?"#2bcf86":null),
card("Biggest day you can make today",total>0?f(cap):"–","Without breaking the rule",null),
card("Left to target",f(toTarget),estDays?"About "+estDays+" more winning days":"",toTarget>0?null:"#2bcf86")),
days.length?h("div",{className:"kvc-chart"},h("div",{className:"kvc-ch"},h("span",null,"Daily P&L vs the limit"),h("span",{className:"kvc-dim"},"Red line = most you can make in one day ("+f(dayCap)+")")),
h("div",{className:"kvc-bars"},capLine>0?h("i",{className:"kvc-cap",style:{bottom:"calc(50% + "+Math.min(48,capLine/maxAbs*48)+"%)"}}):null,
days.slice(-40).map(function(d){var up=d.v>=0,hh=Math.abs(d.v)/maxAbs*48,over=d.v>dayCap&&total>0;return h("div",{key:d.k,className:"kvc-bar",title:d.k+": "+f(d.v)},h("u",{style:{height:hh+"%",[up?"bottom":"top"]:"50%",background:over?"#ff4d5e":up?"#2bcf86":"rgba(255,77,94,.45)"}}))}))):null)}
'''
k=s.index('var Je=['); s=s[:k]+comp+s[k:]
old='{id:"cards",hue:"#ec4899",label:"PnL cards & certificates"'
assert old in s
s=s.replace(old,'{id:"consistency",hue:"#22c55e",label:"Objectives & consistency",short:"Objectives",icon:KvConsIcon,group:"This account"},'+old,1)
old2='insights:"Your pass odds, your edges, and an AI review",'
assert old2 in s
s=s.replace(old2,old2+'consistency:"Your firm\'s rules, payout date and consistency in one place",',1)
old3='l==="insights"&&v.default.createElement(On,null),'
assert old3 in s
s=s.replace(old3,old3+'l==="consistency"&&v.default.createElement(KvCons,null),',1)
css='''.kvc{display:flex;flex-direction:column;gap:14px}
.kvc-top{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.kvc-ctrl,.kvc-verdict,.kvc-stat,.kvc-chart{border-radius:16px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.025);padding:16px}
.kvc-ctrl label{display:block;font-size:12px;color:#8b919c;margin-bottom:10px}.kvc-ctrl p{margin:10px 0 0;font-size:12px;color:#6b717c;line-height:1.5}
.kvc-chips{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.kvc-chip{padding:7px 12px;border-radius:999px;border:1px solid rgba(255,255,255,.1);background:transparent;color:#c9ccd2;font-size:13px;cursor:pointer}
.kvc-chip.on{background:linear-gradient(180deg,#f4f5f7,#c4c7cd);color:#0a0a0a;border-color:transparent;font-weight:600}
.kvc-num{display:inline-flex;align-items:center;gap:4px;padding:0 10px;height:34px;border-radius:10px;border:1px solid rgba(255,255,255,.1);background:rgba(0,0,0,.25);color:#8b919c;font-size:13px}
.kvc-num input{width:46px;background:transparent;border:0;outline:0;color:#f4f5f7;font:inherit;font-variant-numeric:tabular-nums}.kvc-wide{width:100%}.kvc-wide input{width:100%}
.kvc-ta{margin-top:10px;width:100%;box-sizing:border-box;padding:10px;border-radius:10px;border:1px solid rgba(255,255,255,.1);background:rgba(0,0,0,.25);color:#f4f5f7;font:inherit;font-size:13px;resize:vertical}
.kvc-verdict{display:flex;align-items:center;gap:22px;padding:20px}
.kvc-verdict h3{margin:0;font-size:20px;font-weight:600;letter-spacing:-.02em;color:#f4f5f7}.kvc-verdict p{margin:6px 0 0;font-size:14px;line-height:1.55;color:#9aa0aa;max-width:620px}
.kvc-verdict.ok{border-color:rgba(43,207,134,.35);background:linear-gradient(90deg,rgba(43,207,134,.08),transparent)}
.kvc-verdict.bad{border-color:rgba(255,77,94,.4);background:linear-gradient(90deg,rgba(255,77,94,.09),transparent)}
.kvc-ring{--c:#8b919c;flex:0 0 auto;width:104px;height:104px;border-radius:50%;display:grid;place-content:center;text-align:center;background:radial-gradient(closest-side,#0c0c0e 78%,transparent 79%),conic-gradient(var(--c) calc(var(--v)*360deg),rgba(255,255,255,.08) 0)}
.ok .kvc-ring{--c:#2bcf86}.bad .kvc-ring{--c:#ff4d5e}
.kvc-ring b{font-size:24px;font-weight:700;color:#f4f5f7;font-variant-numeric:tabular-nums}.kvc-ring span{font-size:10.5px;color:#8b919c}
.kvc-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.kvc-stat span{display:block;font-size:12px;color:#8b919c}.kvc-stat b{display:block;margin-top:6px;font-size:22px;font-weight:600;color:#f4f5f7;font-variant-numeric:tabular-nums}.kvc-stat em{display:block;margin-top:4px;font-style:normal;font-size:12px;color:#6b717c}
.kvc-ch{display:flex;justify-content:space-between;font-size:13px;color:#d4d7dd}.kvc-dim{color:#6b717c}
.kvc-bars{position:relative;margin-top:14px;height:180px;display:flex;gap:3px;align-items:stretch}
.kvc-bars::before{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:rgba(255,255,255,.1)}
.kvc-bar{position:relative;flex:1}.kvc-bar u{position:absolute;left:0;right:0;border-radius:3px;min-height:1px}
.kvc-cap{position:absolute;left:0;right:0;border-top:1px dashed #ff4d5e;opacity:.8;z-index:1}
html.light .kvc-ctrl,html.light .kvc-stat,html.light .kvc-chart,html.light .kvc-verdict{background:#fff;border-color:rgba(0,0,0,.08)}
html.light .kvc-stat b,html.light .kvc-verdict h3,html.light .kvc-ring b{color:#0c0d10}html.light .kvc-ring{background:radial-gradient(closest-side,#fff 78%,transparent 79%),conic-gradient(var(--c) calc(var(--v)*360deg),rgba(0,0,0,.08) 0)}
html.light .kvc-num input,html.light .kvc-ta{color:#0c0d10}
@media (max-width:900px){.kvc-top,.kvc-stats{grid-template-columns:1fr}.kvc-verdict{flex-direction:column;align-items:flex-start}}
'''
css+='.kvo{border-radius:18px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.02);padding:18px}\n.kvo-top{display:flex;flex-wrap:wrap;justify-content:space-between;gap:14px;align-items:flex-end}\n.kvo-top h3,.kvc-sub h3{margin:0;font-size:18px;font-weight:600;letter-spacing:-.02em;color:#f4f5f7}.kvo-top p,.kvc-sub p{margin:4px 0 0;font-size:13px;color:#8b919c}\n.kvc-sub{margin-top:10px}\n.kvo-set{display:flex;flex-wrap:wrap;gap:10px}\n.kvo-set label{display:flex;flex-direction:column;gap:5px;font-size:11.5px;color:#8b919c}\n.kvo-set input{height:34px;padding:0 10px;border-radius:10px;border:1px solid rgba(255,255,255,.12);background:rgba(0,0,0,.3);color:#f4f5f7;font:inherit;font-size:13px;color-scheme:dark}\n.kvo-set span{display:flex;align-items:center;gap:6px;font-size:12px;color:#8b919c}.kvo-set span input{width:64px}\n.kvo-grid{margin-top:16px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}\n.kvo-card{position:relative;border-radius:16px;border:1px solid rgba(255,255,255,.09);background:#0c0c0e;padding:16px 18px}\n.kvo-h{display:flex;justify-content:space-between;align-items:center;gap:8px}.kvo-h span{font-size:13px;color:#9aa0aa}\n.kvo-card b{display:block;margin-top:14px;font-size:24px;font-weight:600;letter-spacing:-.02em;color:#f4f5f7;font-variant-numeric:tabular-nums}\n.kvo-card>p{margin:4px 0 0;font-size:12.5px;color:#8b919c}.kvo-card .kvo-note{margin-top:10px;font-size:11.5px;color:#6b717c;line-height:1.45}\n.kvo-tag{font-style:normal;font-size:11.5px;font-weight:600;padding:4px 9px;border-radius:7px;border:1px solid}\n.kvo-tag.ok{color:#2bcf86;border-color:rgba(43,207,134,.45);background:rgba(43,207,134,.08)}.kvo-tag.bad{color:#ff6b78;border-color:rgba(255,77,94,.5);background:rgba(255,77,94,.08)}\n.kvo-tag.warn{color:#f5b53d;border-color:rgba(245,181,61,.45);background:rgba(245,181,61,.08)}.kvo-tag.info{color:#9fb4ff;border-color:rgba(130,150,255,.45);background:rgba(110,130,255,.08)}\n.kvo-bar{margin-top:12px;height:5px;border-radius:3px;background:rgba(255,255,255,.08);overflow:hidden}.kvo-bar i{display:block;height:100%;background:#8b919c;border-radius:3px}.kvo-bar i.red{background:#ff4d5e}.kvo-bar i.green{background:#2bcf86}\nhtml.light .kvo,html.light .kvo-card{background:#fff;border-color:rgba(0,0,0,.08)}html.light .kvo-card b,html.light .kvo-top h3,html.light .kvc-sub h3{color:#0c0d10}html.light .kvo-set input{background:#fff;color:#0c0d10;color-scheme:light}\n@media (max-width:900px){.kvo-grid{grid-template-columns:1fr}}\n'
css+='.kvc-sel{margin-top:10px!important;width:100%!important;height:36px!important;padding:0 10px!important;border-radius:10px!important;border:1px solid rgba(255,255,255,.12)!important;background:rgba(0,0,0,.3)!important;color:#f4f5f7!important;font-size:13px!important;display:block}html.light .kvc-sel{background:#fff!important;color:#0c0d10!important;border-color:rgba(0,0,0,.12)!important}html.light .kvc-chip{color:#3a3d44;border-color:rgba(0,0,0,.12)}html.light .kvc-chip.on{background:#0c0d10;color:#fff}html.light .kvc-num{background:#fff;border-color:rgba(0,0,0,.12)}'
x=s.index('</style>'); s=s[:x]+css+s[x:]
open(p,'w',encoding='utf-8').write(s); print('ok')
