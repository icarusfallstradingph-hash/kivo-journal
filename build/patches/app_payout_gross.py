import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
R('U=(r||[]).map(q=>({day:q.date,gross:q.amount/S}))',
  'U=(r||[]).map(q=>({day:q.date,gross:q.withdrawn!=null&&q.withdrawn!==""&&!isNaN(Number(q.withdrawn))?Number(q.withdrawn):(q.gross?Number(q.gross):((Number(q.amount)||0)+(Number(i.payoutFee)||0))/(1-Math.min(.5,(Number(i.payoutFeePct)||0)/100)))/S}))')
R('onClick:()=>o({accountId:t.id,amount:d.receive})','onClick:()=>o({accountId:t.id,amount:d.receive,withdrawn:Math.round(d.receiveGross/(d.split/100)*100)/100})')
open(p,'w',encoding='utf-8').write(s);print('ok')
