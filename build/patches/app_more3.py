import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'kvCnt' not in s and 'function KvChains' in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)

helper=r'''function kvCnt(accs){var ids={},by={};(accs||[]).forEach(function(a){by[a.id]=a});(accs||[]).forEach(function(f){if(f.phase!=="Funded"||!f.chainCount)return;var c=f,seen={};seen[f.id]=1;while(c.prevId&&by[c.prevId]&&!seen[c.prevId]){c=by[c.prevId];seen[c.id]=1;ids[c.id]=f.id}});return ids}
'''
k=s.index('function KvChains(){'); s=s[:k]+helper+s[k:]

# Overview funded PnL + quarter bars count linked phases when switched on
R('Ht=_.filter(D=>D.a.phase==="Funded").reduce(','Ht=_.filter(D=>D.a.phase==="Funded"||kvCnt(t.accounts)[D.a.id]).reduce(')
R('return qt&&qt.phase==="Funded"?J+','return qt&&(qt.phase==="Funded"||kvCnt(t.accounts)[qt.id])?J+')

# KvChains: account numbers, count toggle, journey totals
R('var setPrev=function(id,pid){','var setAcc=function(id,patch){X.set(function(S){return Object.assign({},S,{accounts:S.accounts.map(function(a){return a.id===id?Object.assign({},a,patch):a})})})};var netOf=function(a){try{return re((st.trades||[]).filter(function(t){return t.accountId===a.id}),a).net}catch(e){return 0}};var fmt=function(v){try{return tt(v,{hide:X.hide})}catch(e){return(v<0?"-$":"+$")+Math.abs(Math.round(v)).toLocaleString()}};var setPrev=function(id,pid){')
# pill shows account number
R('h("span",{className:"text-zinc-500"},(a.firm||"")+" "+(a.label||"")),h("span",{className:"text-[11px] opacity-80"},"\\u00b7 "+stat(a)))]}))})',
  'h("span",{className:"text-zinc-500"},(a.firm||"")+" "+(a.label||"")),a.accNo?h("span",{className:"text-[11px] text-zinc-400 tabular-nums"},"#"+a.accNo):null,h("span",{className:"text-[11px] opacity-80"},"\\u00b7 "+stat(a)))]}),'
  '(function(){var end=c[c.length-1];if(end.phase!=="Funded")return null;var tot=c.reduce(function(x,a){return x+netOf(a)},0);return h(Er.default.Fragment,null,h("span",{className:"ml-auto text-[12px] text-zinc-500 tabular-nums"},"Journey ",h("b",{style:{color:tot>=0?"#2bcf86":"#ff5a68"}},fmt(tot))),'
  'h("button",{type:"button","aria-pressed":!!end.chainCount,onClick:function(){setAcc(end.id,{chainCount:!end.chainCount})},title:"Count Phase 1 and 2 results in this funded account\'s P&L",className:"inline-flex items-center gap-2 h-8 pl-2 pr-3 rounded-full border text-[12px] "+(end.chainCount?"border-white/[0.25] text-white":"border-white/[0.1] text-zinc-400")},h("span",{className:"relative w-7 h-4 rounded-full transition",style:{background:end.chainCount?"#2bcf86":"rgba(255,255,255,.15)"}},h("span",{className:"absolute top-0.5 w-3 h-3 rounded-full bg-white transition-all",style:{left:end.chainCount?14:2}})),"Count together"))})())})')
# editor: account number input
R('h("span",{className:"text-[11.5px] text-zinc-500"},"Comes after"),',
  'h("span",{className:"text-[11.5px] text-zinc-500"},"Account number (optional)"),h("input",{value:a.accNo||"",maxLength:24,placeholder:"e.g. 25041417",onChange:function(e){setAcc(a.id,{accNo:e.target.value.replace(/[^A-Za-z0-9-]/g,"")})},className:"h-9 rounded-lg bg-[#0b0c10] border border-white/[0.1] px-2 text-[13px] text-zinc-200 tabular-nums"}),h("span",{className:"text-[11.5px] text-zinc-500"},"Comes after"),')
# select options show number
R('return h("option",{key:o.id,value:o.id},(o.firm||"")+" "+(o.label||"")+" \\u00b7 "+(o.phase||""))',
  'return h("option",{key:o.id,value:o.id},(o.firm||"")+" "+(o.label||"")+" \\u00b7 "+(o.phase||"")+(o.accNo?" #"+o.accNo:""))')
# intro text
R('so you always know which funded account an eval leads to.")','so you always know which funded account an eval leads to. Turn on Count together to add Phase 1 and 2 results to that funded account\'s P&L.")')

# Public profile snapshot: link, counting flag, masked number
R('out.push({id:a.id,prevId:a.prevId||null,','out.push({id:a.id,prevId:a.prevId||null,chainCount:!!a.chainCount,acc4:a.accNo?String(a.accNo).slice(-4):"",')
open(p,'w',encoding='utf-8').write(s); print('ok')
s=open(p,encoding='utf-8').read()
a='`${H.length} funded \\xB7 evaluations excluded`'
assert s.count(a)==1
s=s.replace(a,'`${H.length} funded \\xB7 ${Object.keys(kvCnt(t.accounts)).length?"linked phases counted":"evaluations excluded"}`')
open(p,'w',encoding='utf-8').write(s);print('ok2')
