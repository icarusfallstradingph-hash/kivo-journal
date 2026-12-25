import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'kvPay' not in s
# 1) sidebar groups
for nid,g in [("dashboard","Journal"),("trades","Journal"),("daily","Journal"),("calendar","Journal"),("insights","Performance"),("consistency","Performance"),("cards","Performance")]:
    s,n=re.subn(r'(\{id:"'+nid+r'",[^{}]*?group:)"This account"',r'\1"'+g+'"',s,count=1); assert n==1,nid
old='Z?.group==="This account"'; assert old in s
s=s.replace(old,'(Z?.group==="Journal"||Z?.group==="Performance")',1)
# order: Performance group items should follow Journal (already in that order)
# 2) overview: evaluation profits excluded
old='Ht=_.reduce((D,J)=>D+J.st.net,0)'; assert old in s
s=s.replace(old,'Ht=_.filter(D=>D.a.phase==="Funded").reduce((D,J)=>D+J.st.net,0)',1)
old='let qt=t.accounts.find(Yt=>Yt.id===Mt.accountId);return J+(Number(Mt.gross)||0)-(Number(Mt.fees)||0)}'; assert old in s
s=s.replace(old,'let qt=t.accounts.find(Yt=>Yt.id===Mt.accountId);return qt&&qt.phase==="Funded"?J+(Number(Mt.gross)||0)-(Number(Mt.fees)||0):J}',1)
old='["Trading PnL (all)",A(Ht,{dec:0}),`${t.accounts.length} accounts`'; assert old in s
s=s.replace(old,'["Funded PnL",A(Ht,{dec:0}),`${H.length} funded \\xB7 evaluations excluded`',1)
s=s.replace('M.default.createElement("div",{className:"text-zinc-500"},"PnL ",M.default.createElement("span",{className:yt(Ir[J])}','M.default.createElement("div",{className:"text-zinc-500"},"Funded PnL ",M.default.createElement("span",{className:yt(Ir[J])}',1)
# 3) calendar payout day
old='c=(0,y.useMemo)(()=>re(t,e),[t,e]),[f,g]=d.split("-").map(Number)'; assert old in s
s=s.replace(old,'c=(0,y.useMemo)(()=>re(t,e),[t,e]),kvPay=e&&e.fundedAt?Ct(e.fundedAt,e.payoutWait!=null&&e.payoutWait!==""?Number(e.payoutWait):14):null,kvPaid=(i.payouts||[]).filter(S=>S.accountId===e.id).reduce((S,U)=>(S[String(U.date).slice(0,10)]=(S[String(U.date).slice(0,10)]||0)+(Number(U.amount)||0),S),{}),[f,g]=d.split("-").map(Number)',1)
old='G.has(k)&&y.default.createElement("span",{className:"w-1.5 h-1.5 rounded-full bg-accent"})),'; assert old in s
s=s.replace(old,old+'(k===kvPay||kvPaid[k])&&y.default.createElement("span",{className:"kvpay"+(kvPaid[k]?" paid":""),title:kvPaid[k]?"Payout received":"First payout available"},y.default.createElement("i",null),kvPaid[k]?"Paid "+tt(kvPaid[k],{hide:r,dec:0}):"Payout day"),',1)
# header hint
old='x=c.days.filter(S=>S.key.startsWith(d))'; assert old in s
css='''.kvpay{display:inline-flex;align-items:center;gap:5px;margin-top:4px;align-self:flex-start;padding:2px 7px;border-radius:999px;font-size:10.5px;font-weight:600;line-height:1.4;color:#f5b53d;background:rgba(245,181,61,.12);border:1px solid rgba(245,181,61,.45);white-space:nowrap}
.kvpay i{width:6px;height:6px;border-radius:50%;background:currentColor;box-shadow:0 0 8px currentColor}
.kvpay.paid{color:#2bcf86;background:rgba(43,207,134,.12);border-color:rgba(43,207,134,.45)}
html.light .kvpay{color:#b7791f;background:#fff7e6}html.light .kvpay.paid{color:#15803d;background:#ecfdf3}
@media (max-width:640px){.kvpay{font-size:0;padding:0;border:0;background:none}.kvpay i{width:7px;height:7px}}
'''
x=s.index('</style>'); s=s[:x]+css+s[x:]
open(p,'w',encoding='utf-8').write(s); print('ok')
