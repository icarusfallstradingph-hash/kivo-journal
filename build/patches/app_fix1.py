import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
a='phase:a.phase||"",status:a.status||"",size:size,'
assert s.count(a)==1
s=s.replace(a,'phase:a.phase||"",status:(function(){try{return fe(a,S.trades||[])||a.status||""}catch(e){return a.status||""}})(),size:size,')
b='h("em",null,(a.phase||"")+" \\xB7 "+(a.status||""))'
if s.count(b)!=1:
    b='h("em",null,(a.phase||"")+" · "+(a.status||""))'
assert s.count(b)==1,b
s=s.replace(b,'h("em",null,(a.phase||"")+" · "+(function(){try{return fe(a,S.trades||[])||a.status||""}catch(e){return a.status||""}})())')
open(p,'w',encoding='utf-8').write(s);print('ok')
