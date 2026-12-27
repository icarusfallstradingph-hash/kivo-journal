import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
assert 'payoutFeePct' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# defaults
R('payoutShare:"",payoutBuffer:""},mo=','payoutShare:"",payoutBuffer:"",payoutFeePct:"",payoutFee:""},mo=')
# payout maths: fee comes off what reaches you
R('N=p?Math.min(x,p):x,z=','N=p?Math.min(x,p):x,wfP=i(a.payoutFeePct),wfF=i(a.payoutFee),wfee=N>0?Math.min(N,N*wfP/100+wfF):0,z=')
R('receive:N,receiveRaw:x,','receive:Math.max(0,N-wfee),receiveGross:N,wfee:wfee,wfP:wfP,wfF:wfF,receiveRaw:x,')
FEE='${d.wfP?`${d.wfP}%`:""}${d.wfP&&d.wfF?" + ":""}${d.wfF?tt(d.wfF,{sign:!1,dec:0}):""}'
R('d.capped?`, capped at ${l(d.cap,{sign:!1,dec:0})}`:""',
  'd.capped?`, capped at ${l(d.cap,{sign:!1,dec:0})}`:"",d.wfee>0?`, minus ${l(d.wfee,{sign:!1})} withdrawal fee (%s)`:""'%FEE)
R('tt(Math.min(d.cap||1/0,Math.max(0,d.profit+d.need.amount-d.buffer)*(d.share/100)*(d.split/100)),{sign:!1,dec:0})',
  'tt((v=>Math.max(0,v-(v>0?Math.min(v,v*(d.wfP||0)/100+(d.wfF||0)):0)))(Math.min(d.cap||1/0,Math.max(0,d.profit+d.need.amount-d.buffer)*(d.share/100)*(d.split/100))),{sign:!1,dec:0})')
R('". Some firms measure the minimum on profit, others on your share, so check if you\'re close.")',
  '". Some firms measure the minimum on profit, others on your share, so check if you\'re close.",d.wfee>0?` The withdrawal fee (%s) comes off what reaches you; the amounts here already take it off.`:"")'%FEE)
# edit form
R('onChange:p=>l("payoutBuffer",p.target.value),suffix:"$",placeholder:"none"}))',
  'onChange:p=>l("payoutBuffer",p.target.value),suffix:"$",placeholder:"none"})),w.default.createElement(et,{label:"Withdrawal fee",hint:"% per payout"},w.default.createElement(ot,{inputMode:"decimal",value:n.rules.payoutFeePct??"",onChange:p=>l("payoutFeePct",p.target.value),suffix:"%",placeholder:"none"})),w.default.createElement(et,{label:"Flat withdrawal fee",hint:"per payout"},w.default.createElement(ot,{inputMode:"decimal",value:n.rules.payoutFee??"",onChange:p=>l("payoutFee",p.target.value),suffix:"$",placeholder:"none"}))')
# rules overview
R('["Max per request",Number(d.payoutShare)?`${d.payoutShare}% of profit`:"100%"]]',
  '["Max per request",Number(d.payoutShare)?`${d.payoutShare}% of profit`:"100%"],["Withdrawal fee",Number(d.payoutFeePct)||Number(d.payoutFee)?[Number(d.payoutFeePct)?`${d.payoutFeePct}%`:"",Number(d.payoutFeePct)&&Number(d.payoutFee)?" + ":"",Number(d.payoutFee)?tt(Number(d.payoutFee),{sign:!1,dec:0}):""].join(""):"None"]]')
open(p,'w',encoding='utf-8').write(s);print('ok')
