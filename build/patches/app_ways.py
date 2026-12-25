import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'KvAddWays' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# openImport takes a mode
R('openImport:()=>G(!0)','openImport:(md)=>{window.__kvImpMode=md==="scan"?"scan":"file";G(!0)}')
# import modal starts on that mode
R('(0,Q.useEffect)(()=>{if(!t||n)return;let O=W=>','(0,Q.useEffect)(()=>{t&&N(window.__kvImpMode||"file")},[t]);(0,Q.useEffect)(()=>{if(!t||n)return;let O=W=>')
comp=r'''function KvAddWays(){var X=Bt(),h=Er.default.createElement,st=X.state,tog=function(v){X.set(function(S){return Object.assign({},S,{kvHideWays:v})})};
var ic=function(d){return h("svg",{viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:1.8,strokeLinecap:"round",strokeLinejoin:"round",className:"w-5 h-5","aria-hidden":"true"},d)};
var cards=[
{t:"Upload a file",d:"MT5 report, or CSV / Excel from Tradovate, NinjaTrader, Rithmic, cTrader, TradeLocker.",b:"Choose file",on:function(){X.openImport("file")},i:ic([h("path",{key:1,d:"M12 15V4M7.5 8.5 12 4l4.5 4.5"}),h("path",{key:2,d:"M5 14v4.5A1.5 1.5 0 0 0 6.5 20h11a1.5 1.5 0 0 0 1.5-1.5V14"})])},
{t:"Snap a screenshot",d:"Drop or paste screenshots of your history. AI reads every closed trade.",b:"Add screenshots",on:function(){X.openImport("scan")},i:ic([h("rect",{key:1,x:3.5,y:6,width:17,height:13,rx:2.5}),h("circle",{key:2,cx:12,cy:12.5,r:3.2}),h("path",{key:3,d:"M9 6l1.2-2h3.6L15 6"})])},
{t:"Type it in",d:"Quick add takes a few seconds per trade. Rules and limits still update.",b:"Quick add",k:"N",on:function(){X.openTrade()},i:ic([h("path",{key:1,d:"M12 5v14M5 12h14"})])}];
if(st.kvHideWays)return h("div",{className:"flex flex-wrap items-center gap-2 text-[12.5px]"},h("span",{className:"text-zinc-500 mr-1"},"Add trades:"),cards.map(function(c,ix){return h("button",{key:ix,type:"button",onClick:c.on,className:"px-3 py-1.5 rounded-full border border-white/[0.08] text-zinc-300 hover:text-white hover:border-white/[0.2]"},c.t)}),h("button",{type:"button",onClick:function(){tog(!1)},className:"ml-auto text-zinc-500 hover:text-zinc-300 px-2 py-1"},"Show details"));
return h("div",{className:"rounded-[22px] border border-white/[0.07] bg-[#0c0e12]/80 p-4 sm:p-5 anim-fade"},
h("div",{className:"flex items-center justify-between gap-3 mb-3"},h("div",null,h("h3",{className:"text-[15px] font-semibold text-zinc-100"},"Add your trades"),h("p",{className:"text-[12.5px] text-zinc-500"},"Each account keeps its own journal. Pick whatever suits you after each session.")),
h("button",{type:"button",onClick:function(){tog(!0)},className:"text-[12px] text-zinc-500 hover:text-zinc-300 px-2 py-1 rounded-lg"},"Collapse")),
h("div",{className:"grid gap-3",style:{gridTemplateColumns:"repeat(auto-fit,minmax(220px,1fr))"}},cards.map(function(c,ix){return h("button",{key:ix,type:"button",onClick:c.on,className:"group text-left rounded-2xl border border-white/[0.07] bg-white/[0.02] hover:bg-white/[0.045] hover:border-white/[0.16] transition p-4 flex flex-col gap-2"},
h("span",{className:"w-9 h-9 rounded-xl grid place-items-center bg-accent/15 text-accent"},c.i),
h("span",{className:"text-[14px] font-semibold text-zinc-100"},c.t),
h("span",{className:"text-[12.5px] leading-relaxed text-zinc-500"},c.d),
h("span",{className:"mt-1 inline-flex items-center gap-1.5 text-[12.5px] font-medium text-zinc-200 group-hover:text-white"},c.b,c.k?h("kbd",{className:"text-[10.5px] px-1.5 py-0.5 rounded-md bg-white/[0.08] font-sans"},c.k):null," \u2192"))})));}
'''
k=s.index('function Eo(){'); s=s[:k]+comp+s[k:]
R('return m.default.createElement("div",{className:"space-y-4"},h.length>0&&m.default.createElement(ht,{className:"p-4 border-amber-400/20 anim-fade"}',
  'return m.default.createElement("div",{className:"space-y-4"},m.default.createElement(KvAddWays,null),h.length>0&&m.default.createElement(ht,{className:"p-4 border-amber-400/20 anim-fade"}')
open(p,'w',encoding='utf-8').write(s);print('ok')
