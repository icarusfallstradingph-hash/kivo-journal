import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'kvFundOnly' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# Objectives: funded-only controls and the Payout card show only on funded accounts
R('h("label",null,"Funded since",','/*kvFundOnly*/i.phase!=="Funded"?null:h("label",null,"Funded since",')
R('h("label",null,"First payout after",','i.phase!=="Funded"?null:h("label",null,"First payout after",')
R('ocard("Payout",f(share80),','i.phase!=="Funded"?null:ocard("Payout",f(share80),')
R('if(w>0&&base){let op=Ct(base,w)','if(w>0&&base&&e&&e.phase==="Funded"){let op=Ct(base,w)')
open(p,'w',encoding='utf-8').write(s);print('ok')
