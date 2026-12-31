import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
R('_=b.filter(q=>q.net>0).reduce((q,nt)=>q+nt.net,0),O=_>0?P/_*100:0,',
  'kc=U.length?U[U.length-1].day:null,kb=kc?b.filter(q=>q.key>kc):b,_=kb.filter(q=>q.net>0).reduce((q,nt)=>q+nt.net,0),kP=kb.reduce((q,nt)=>Math.max(q,nt.net),0),O=_>0?kP/_*100:0,')
R('consistencyPct:O,bestDay:P,','consistencyPct:O,consistencySince:kc,bestDay:P,')
R('state:r.consistencyPct>B?"bad":r.net>0?"ok":"idle",sub:"Best day \\xF7 total profit"}','state:r.consistencyPct>B?"bad":r.net>0?"ok":"idle",sub:r.consistencySince?"Best day \\xF7 profit since payout "+St(r.consistencySince):"Best day \\xF7 total profit"}')
open(p,'w',encoding='utf-8').write(s);print('ok')
