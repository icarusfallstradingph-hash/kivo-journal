import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'KvAnalytics' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)

comp=r'''var KvAnaIcon=function(p){var h=Er.default.createElement;return h("svg",{viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:1.8,strokeLinecap:"round",strokeLinejoin:"round",className:p.className,style:p.style},h("path",{d:"M4 19.5h16"}),h("path",{d:"M5 15.5l4-4.5 3.5 3 6.5-7.5"}),h("path",{d:"M15.5 6.5H19v3.5"}))};
function KvAnalytics(){var X=Bt(),h=Er.default.createElement,acc=X.account,tr=X.trades||[],st=null;try{st=re(tr,acc)}catch(e){}
var card=function(title,sub,body,wide){return h("section",{className:"kva-card"+(wide?" kva-wide":"")},h("div",{className:"kva-h"},h("h3",null,title),sub?h("span",null,sub):null),body)};
if(!acc||!st||!st.rows||st.rows.length<2)return h("div",{className:"kva"},card("Performance analytics","",h("p",{className:"kva-empty"},"Add at least 2 trades to this account to see drawdown, risk and consistency."),!0));
var rows=st.rows,size=Number(acc.size)||0,hide=X.hide,M=function(v,o){try{return tt(v,Object.assign({hide:hide,dec:0},o||{}))}catch(e){return String(Math.round(v))}},pc=function(v){return(v<0?"\u2212":"")+Math.abs(v).toFixed(2)+"%"},col=function(v){return v>0?"#2bcf86":v<0?"#ff5a68":"#d4d4d8"};
var kv=function(k,v,c,sub){return h("div",{className:"kva-kv"},h("span",null,k),h("b",{style:c?{color:c}:null},v),sub?h("em",null,sub):null)};
// equity & drawdown
var cum=0,peak=0,pk=0,eq=[0],dd=[0],mdd=0,mi=0,mpk=0;rows.forEach(function(r,i){cum+=r.net;eq.push(cum);if(cum>peak){peak=cum;pk=i+1}var d=cum-peak;dd.push(d);if(d<mdd){mdd=d;mi=i+1;mpk=pk}});
var curDD=cum-peak,dayOf=function(i){return i>0&&rows[i-1]?String(rows[i-1].t.date||"").slice(0,10):"start"};
var rec=-1;for(var j=mi;j<eq.length;j++){if(eq[j]>=eq[mpk]){rec=j;break}}
// stability: R^2 of equity vs trade number
var n=eq.length,mx=(n-1)/2,my=eq.reduce(function(a,b){return a+b},0)/n,sxy=0,sxx=0,syy=0;eq.forEach(function(y,i){sxy+=(i-mx)*(y-my);sxx+=(i-mx)*(i-mx);syy+=(y-my)*(y-my)});var slope=sxx?sxy/sxx:0,r2=syy?sxy*sxy/(sxx*syy):0,score=Math.round(r2*100);
var stabL=slope<=0?"Falling":score>=80?"Very smooth":score>=60?"Steady":score>=40?"Uneven":"Choppy";
// chart
var W=640,H=170,mn=Math.min.apply(null,eq),mxv=Math.max.apply(null,eq);if(mxv===mn){mxv+=1;mn-=1}var X1=function(i){return(i/(n-1)*W).toFixed(1)},Y1=function(v){return(H-8-(v-mn)/(mxv-mn)*(H-16)).toFixed(1)};
var eqP=eq.map(function(v,i){return(i?"L":"M")+X1(i)+","+Y1(v)}).join(" "),fitP="M0,"+Y1(my-slope*mx)+" L"+W+","+Y1(my+slope*(n-1-mx));
var dmn=Math.min.apply(null,dd)||-1,DH=70,Y2=function(v){return(v/dmn*(DH-6)).toFixed(1)},ddP="M0,0 "+dd.map(function(v,i){return"L"+X1(i)+","+Y2(v)}).join(" ")+" L"+W+",0 Z";
// risk
var rk=rows.filter(function(r){return r.r!=null&&isFinite(r.r)&&Math.abs(r.r)>.01}).map(function(r){return Math.abs(r.net/r.r)});var avgRisk=rk.length?rk.reduce(function(a,b){return a+b},0)/rk.length:0,maxRisk=rk.length?Math.max.apply(null,rk):0,over1=size?rk.filter(function(v){return v>size*.01}).length:0;
var rules=acc.rules||Rt,dl=0;try{dl=Zt(rules.maxDailyLoss,rules,size)}catch(e){}var days=st.days||[],worst=days.length?Math.min.apply(null,days.map(function(d){return d.net})):0,best=days.length?Math.max.apply(null,days.map(function(d){return d.net})):0;
var tpd=days.length?rows.length/days.length:0,bigShare=st.net>0&&best>0?best/st.net*100:0;
// win/loss
var wins=rows.filter(function(r){return r.net>0}),loss=rows.filter(function(r){return r.net<0}),gw=wins.reduce(function(a,r){return a+r.net},0),gl=loss.reduce(function(a,r){return a+r.net},0);
var aw=wins.length?gw/wins.length:0,al=loss.length?gl/loss.length:0,payoff=al?aw/Math.abs(al):0,exp=rows.length?(gw+gl)/rows.length:0,pf=gl?gw/Math.abs(gl):0,lw=wins.length?Math.max.apply(null,wins.map(function(r){return r.net})):0,ll=loss.length?Math.min.apply(null,loss.map(function(r){return r.net})):0;
var cw=0,cl=0,bw=0,bl=0;rows.forEach(function(r){if(r.net>0){cw++;cl=0}else if(r.net<0){cl++;cw=0}bw=Math.max(bw,cw);bl=Math.max(bl,cl)});var rr=rows.filter(function(r){return r.r!=null&&isFinite(r.r)}),avgR=rr.length?rr.reduce(function(a,r){return a+r.r},0)/rr.length:null,wr=wins.length/rows.length*100;
// distribution
var nets=rows.map(function(r){return r.net}),lo=Math.min.apply(null,nets),hi=Math.max.apply(null,nets);if(hi===lo){hi+=1;lo-=1}var B=10,bins=new Array(B).fill(0);nets.forEach(function(v){var k=Math.min(B-1,Math.floor((v-lo)/(hi-lo)*B));bins[k]++});var bmax=Math.max.apply(null,bins)||1;
var WD=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],wd=WD.map(function(){return{n:0,v:0}});rows.forEach(function(r){var d=new Date(String(r.t.date||"").slice(0,10)+"T00:00:00");if(!isNaN(d)){var k=(d.getDay()+6)%7;wd[k].n++;wd[k].v+=r.net}});var wdShow=wd.map(function(o,i){return{l:WD[i],n:o.n,v:o.v}}).filter(function(o,i){return i<5||o.n});var wmax=Math.max.apply(null,wdShow.map(function(o){return Math.abs(o.v)}))||1;
var hr={};rows.forEach(function(r){var m=String(r.t.date||"").match(/[T ](\d{2}):/);if(m){var k=m[1];hr[k]=hr[k]||{n:0,v:0};hr[k].n++;hr[k].v+=r.net}});var hrs=Object.keys(hr).sort();var hmax=Math.max.apply(null,hrs.map(function(k){return Math.abs(hr[k].v)}))||1;
var sy={};rows.forEach(function(r){var k=r.t.symbol||"\u2014";sy[k]=sy[k]||{n:0,v:0,w:0};sy[k].n++;sy[k].v+=r.net;r.net>0&&sy[k].w++});var syms=Object.keys(sy).sort(function(a,b){return sy[b].n-sy[a].n}).slice(0,6);
var bars=function(list,max){return h("div",{className:"kva-bars"},list.map(function(o){var w=Math.max(2,Math.abs(o.v)/max*100);return h("div",{key:o.l,className:"kva-bar"},h("span",{className:"kva-bl"},o.l),h("span",{className:"kva-bt"},h("i",{style:{width:w+"%",background:o.v>=0?"rgba(43,207,134,.75)":"rgba(255,90,104,.75)"}})),h("b",{style:{color:col(o.v)}},M(o.v)),h("em",null,o.n+" trades"))}))};
return h("div",{className:"kva"},
h("div",{className:"kva-top"},
[["Equity stability",score+" / 100",stabL,score>=60&&slope>0?"#2bcf86":score>=40&&slope>0?"#ffcf6b":"#ff5a68"],["Max drawdown",M(mdd),size?pc(mdd/size*100)+" of account":"",mdd<0?"#ff5a68":"#d4d4d8"],["Avg risk per trade",rk.length?M(avgRisk,{sign:!1}):"\u2014",rk.length&&size?pc(avgRisk/size*100)+" of account":"Add stop losses to see risk","#d4d4d8"],["Expectancy",M(exp),"per trade",col(exp)]].map(function(t,i){return h("div",{key:i,className:"kva-tile"},h("span",null,t[0]),h("b",{style:{color:t[3]}},t[1]),h("em",null,t[2]))})),
card("Equity curve stability","How closely your equity follows a straight line. Smoother means more consistent.",h("div",null,
h("svg",{viewBox:"0 0 "+W+" "+H,preserveAspectRatio:"none",className:"kva-chart","aria-label":"Equity curve with trend line",role:"img"},h("path",{d:eqP+" L"+W+","+H+" L0,"+H+" Z",fill:"rgba(43,207,134,.10)"}),h("path",{d:fitP,stroke:"rgba(255,255,255,.35)",strokeDasharray:"5 6",fill:"none",vectorEffect:"non-scaling-stroke"}),h("path",{d:eqP,stroke:slope>=0?"#2bcf86":"#ff5a68",strokeWidth:2,fill:"none",vectorEffect:"non-scaling-stroke"})),
h("div",{className:"kva-row"},kv("Stability score",score+" / 100",null,stabL),kv("Trend per trade",M(slope),col(slope)),kv("Net P&L",M(st.net),col(st.net)))),!0),
card("Maximum drawdown","Largest drop from a high point, trade by trade.",h("div",null,
h("svg",{viewBox:"0 0 "+W+" "+DH,preserveAspectRatio:"none",className:"kva-chart kva-under","aria-label":"Drawdown chart",role:"img"},h("path",{d:ddP,fill:"rgba(255,90,104,.22)",stroke:"#ff5a68",strokeWidth:1.5,vectorEffect:"non-scaling-stroke"})),
h("div",{className:"kva-row"},kv("Max drawdown",M(mdd),"#ff5a68",size?pc(mdd/size*100)+" of account":null),kv("From \u2192 to",dayOf(mpk)+" \u2192 "+dayOf(mi)),kv("Recovered",rec>0?"Yes, by "+dayOf(rec):mdd<0?"Not yet":"No drawdown",rec>0?"#2bcf86":null),kv("Current drawdown",M(curDD),curDD<0?"#ff5a68":"#2bcf86")))),
card("Risk exposure","From your stop losses and the firm's daily loss limit.",h("div",{className:"kva-list"},
kv("Avg risk per trade",rk.length?M(avgRisk,{sign:!1}):"\u2014",null,rk.length&&size?pc(avgRisk/size*100)+" of account":"Trades need a stop loss"),
kv("Largest risk on one trade",rk.length?M(maxRisk,{sign:!1}):"\u2014",null,rk.length&&size?pc(maxRisk/size*100)+" of account":null),
kv("Trades risking over 1%",rk.length?over1+" of "+rk.length:"\u2014",over1?"#ffcf6b":null),
kv("Worst day",M(worst),col(worst),dl?Math.round(Math.abs(Math.min(0,worst))/dl*100)+"% of daily loss limit":null),
kv("Best day share of profit",bigShare?Math.round(bigShare)+"%":"\u2014",bigShare>40?"#ffcf6b":null,"Lower is more consistent"),
kv("Trades per day",tpd.toFixed(1)))),
card("Win / loss structure","",h("div",{className:"kva-list"},
h("div",{className:"kva-split"},h("i",{style:{width:wr+"%"}}),h("span",null,wins.length+" wins \u00b7 "+loss.length+" losses")),
kv("Win rate",Math.round(wr)+"%"),kv("Avg win / Avg loss",M(aw)+" / "+M(al)),kv("Payoff ratio",payoff?payoff.toFixed(2):"\u2014",payoff>=1?"#2bcf86":"#ffcf6b"),kv("Profit factor",pf?pf.toFixed(2):"\u2014",pf>=1?"#2bcf86":"#ff5a68"),
kv("Largest win / loss",M(lw)+" / "+M(ll)),kv("Longest streak",bw+" wins \u00b7 "+bl+" losses"),avgR!=null?kv("Average R",(avgR>0?"+":"")+avgR.toFixed(2)+"R",col(avgR)):null)),
card("By symbol","",h("div",{className:"kva-sym"},h("div",{className:"kva-sh"},h("span",null,"Symbol"),h("span",null,"Trades"),h("span",null,"Win %"),h("span",null,"Net")),syms.map(function(k){var o=sy[k];return h("div",{key:k,className:"kva-sr"},h("b",null,k),h("span",null,o.n),h("span",null,Math.round(o.w/o.n*100)+"%"),h("b",{style:{color:col(o.v)}},M(o.v)))}))),card("Trade distribution","Spread of results per trade.",h("div",null,
h("div",{className:"kva-hist",role:"img","aria-label":"Histogram of trade results"},bins.map(function(c,i){var mid=lo+(i+.5)*(hi-lo)/B;return h("div",{key:i,className:"kva-hb",title:c+" trades around "+M(mid)},h("i",{style:{height:Math.max(c?6:0,c/bmax*100)+"%",background:mid>=0?"rgba(43,207,134,.7)":"rgba(255,90,104,.7)"}}))})),
h("div",{className:"kva-hx",style:{position:"relative"}},h("span",null,M(lo)),lo<0&&hi>0?h("span",{style:{position:"absolute",left:((0-lo)/(hi-lo)*100)+"%",transform:"translateX(-50%)"}},"0"):null,h("span",null,M(hi)))),!0),
card("By weekday","",bars(wdShow,wmax)),
hrs.length?card("By hour","",bars(hrs.map(function(k){return{l:k+":00",n:hr[k].n,v:hr[k].v}}),hmax)):null,)}
'''
k=s.index('function KvAddWays(){'); s=s[:k]+comp+s[k:]
R('{id:"insights",hue:"#a855f7",label:"Insights & coach",short:"Insights",icon:KvCoachIcon,group:"Performance"},',
  '{id:"insights",hue:"#a855f7",label:"Insights & coach",short:"Insights",icon:KvCoachIcon,group:"Performance"},{id:"analytics",hue:"#0ea5e9",label:"Performance analytics",short:"Analytics",icon:KvAnaIcon,group:"Performance"},')
R('l==="insights"&&v.default.createElement(On,null),','l==="insights"&&v.default.createElement(On,null),l==="analytics"&&v.default.createElement(KvAnalytics,null),')
R('insights:"Your pass odds','analytics:"Drawdown, risk and consistency, worked out from your trades",insights:"Your pass odds')
css='''.kva{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.kva-wide,.kva-top{grid-column:1/-1}
.kva-top{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.kva-tile,.kva-card{border-radius:22px;border:1px solid rgba(255,255,255,.07);background:rgba(12,14,18,.8);padding:18px 20px}
.kva-tile span{display:block;font-size:12.5px;color:#8b919c}.kva-tile b{display:block;margin-top:6px;font-size:26px;font-weight:650;letter-spacing:-.02em;font-variant-numeric:tabular-nums}.kva-tile em{display:block;margin-top:2px;font-style:normal;font-size:12px;color:#7d838e}
.kva-h{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:4px 12px;margin-bottom:12px}.kva-h h3{margin:0;font-size:15px;font-weight:600;color:#f4f5f7}.kva-h span{font-size:12.5px;color:#7d838e}
.kva-chart{display:block;width:100%;height:170px}.kva-under{height:70px;margin-bottom:4px}
.kva-row{margin-top:12px;display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.kva-kv{display:flex;flex-direction:column;gap:2px;padding:10px 12px;border-radius:14px;background:rgba(255,255,255,.025)}.kva-kv span{font-size:12px;color:#8b919c}.kva-kv b{font-size:15px;font-weight:600;color:#ececec;font-variant-numeric:tabular-nums}.kva-kv em{font-style:normal;font-size:11.5px;color:#7d838e}
.kva-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.kva-split{grid-column:1/-1;position:relative;height:26px;border-radius:999px;background:rgba(255,90,104,.55);overflow:hidden}.kva-split i{position:absolute;left:0;top:0;bottom:0;background:rgba(43,207,134,.8)}.kva-split span{position:relative;display:block;text-align:center;line-height:26px;font-size:12px;font-weight:600;color:#fff}
.kva-hist{display:flex;align-items:flex-end;gap:5px;height:140px;padding:0 2px}.kva-hb{flex:1;height:100%;display:flex;align-items:flex-end}.kva-hb i{display:block;width:100%;border-radius:6px 6px 2px 2px}
.kva-hx{display:flex;justify-content:space-between;margin-top:6px;font-size:11.5px;color:#7d838e;font-variant-numeric:tabular-nums}
.kva-bars{display:flex;flex-direction:column;gap:8px}.kva-bar{display:grid;grid-template-columns:52px 1fr 84px 64px;align-items:center;gap:10px;font-size:12.5px}.kva-bl{color:#a1a1aa}.kva-bt{height:10px;border-radius:999px;background:rgba(255,255,255,.04);overflow:hidden}.kva-bt i{display:block;height:100%;border-radius:999px}.kva-bar b{text-align:right;font-variant-numeric:tabular-nums}.kva-bar em{font-style:normal;color:#7d838e;font-size:11.5px;text-align:right}
.kva-sym{display:flex;flex-direction:column}.kva-sh,.kva-sr{display:grid;grid-template-columns:1.4fr .7fr .7fr 1fr;gap:8px;padding:8px 4px;font-size:13px}.kva-sh{font-size:11.5px;color:#7d838e;border-bottom:1px solid rgba(255,255,255,.06)}.kva-sr{border-bottom:1px solid rgba(255,255,255,.04);color:#c3c6cc}.kva-sr b:last-child,.kva-sh span:last-child{text-align:right}
.kva-empty{margin:0;font-size:13.5px;color:#8b919c}
html.light .kva-tile,html.light .kva-card{background:#fff;border-color:rgba(0,0,0,.08)}html.light .kva-h h3,html.light .kva-kv b{color:#0c0d10}html.light .kva-kv{background:rgba(0,0,0,.03)}
@media (max-width:900px){.kva{grid-template-columns:1fr}.kva-top{grid-template-columns:repeat(2,minmax(0,1fr))}.kva-list{grid-template-columns:1fr}}
'''
i=s.index('</style>'); s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s); print('ok')
