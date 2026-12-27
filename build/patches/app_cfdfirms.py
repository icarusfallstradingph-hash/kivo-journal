import sys,json
p=sys.argv[1];s=open(p,encoding='utf-8').read()
assert 'id:"goatfunded"' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
def prog(pid,name,sizes,phases,o):
    return '{id:"%s",name:"%s",sizes:[%s],phases:[%s],make:oe(%s)}'%(pid,name,",".join(str(int(x)) for x in sizes),",".join('"%s"'%x for x in phases),json.dumps(o,separators=(',',':')))
TWO=["Phase 1","Phase 2","Funded"];ONE=["Challenge","Funded"]
def firm(fid,name,badge,color,progs):
    return '{id:"%s",name:"%s",badge:"%s",color:"%s",market:"CFD",programs:[%s]}'%(fid,name,badge,color,",".join(progs))
def base(f,b,c,**k): d=dict(firm=f,badge=b,color=c); d.update(k); return d
S6=[5e3,1e4,25e3,5e4,1e5,2e5]
F=[]
F.append(firm("e8","E8 Markets","E8","#06b6d4",[
 prog("classic1","E8 Classic 1-Step",[5e3,1e4,25e3,5e4,1e5],ONE,base("E8 Markets","E8","#06b6d4",program="E8 Classic",t1=8,daily=2,max=4,days=0,split=80,note="Reintroduced as 1-step in Nov 2026. Daily loss 2% of initial balance (a no-daily-loss version is sold too). 4% static max loss, daily payouts, no consistency rule.")),
 prog("signature","E8 Signature",[25e3,5e4,1e5,15e4],ONE,base("E8 Markets","E8","#06b6d4",program="E8 Signature",t1=6,daily=0,max=4,dd="eod",days=0,split=80,note="Fixed 1-step. End-of-day trailing drawdown. Max drawdown can be 3% to 4% by size, so check your dashboard."))]))
F.append(firm("fxify","FXIFY","FX","#ec4899",[
 prog("2std","Two-Phase Standard",[1e4,25e3,5e4,1e5,2e5,4e5],TWO,base("FXIFY","FX","#ec4899",program="Two-Phase Standard",t1=10,t2=5,daily=4,max=10,dd="trailing",days=5,split=80,note="10% trailing max loss. Daily loss counts from the previous day's closing balance. First payout on demand.")),
 prog("2classic","Two-Phase Classic",[1e4,25e3,5e4,1e5,2e5,4e5],TWO,base("FXIFY","FX","#ec4899",program="Two-Phase Classic",t1=5,t2=10,daily=4,max=10,days=4,split=80,fundedCons=25,note="Phase 1 is 5%, Phase 2 is 10%. 25% consistency rule on the funded account only.")),
 prog("1phase","One-Phase",[1e4,25e3,5e4,1e5,2e5,4e5],ONE,base("FXIFY","FX","#ec4899",program="One-Phase",t1=10,daily=3,max=6,dd="trailing",days=5,split=80,note="6% trailing max loss that locks at the starting balance once the target is hit."))]))
F.append(firm("maven","Maven Trading","MV","#14b8a6",[
 prog("2step","2-Step",[2e3,5e3,1e4,25e3,5e4,1e5],TWO,base("Maven Trading","MV","#14b8a6",program="Maven 2-Step",t1=8,t2=5,daily=4,max=8,days=3,split=80,note="Min 3 profitable days. Daily loss uses the higher of balance or equity at end of day. Payouts every 10 business days.")),
 prog("omo","2-Step OMO",[2e3,5e3,1e4,25e3,5e4,1e5],TWO,base("Maven Trading","MV","#14b8a6",program="Maven 2-Step OMO",t1=6,t2=8,daily=4,max=8,days=4,split=80,note="4 profitable days of 0.5%+ required.")),
 prog("1step","1-Step",[2e3,5e3,1e4,25e3,5e4,1e5],ONE,base("Maven Trading","MV","#14b8a6",program="Maven 1-Step",t1=8,daily=3,max=5,dd="trailing",days=0,split=80,note="5% trailing max loss from your highest equity."))]))
F.append(firm("brightfunded","BrightFunded","BF","#eab308",[
 prog("bright","2-Step Bright",S6,TWO,base("BrightFunded","BF","#eab308",program="2-Step Bright",t1=8,t2=5,daily=4,max=8,days=5,split=80,note="Min 5 trading days per phase, no time limit, no consistency rule.")),
 prog("classic","2-Step Classic",S6,TWO,base("BrightFunded","BF","#eab308",program="2-Step Classic",t1=10,t2=5,daily=5,max=10,days=5,split=80,note="Min 5 trading days per phase.")),
 prog("1step","1-Step",S6,ONE,base("BrightFunded","BF","#eab308",program="1-Step",t1=10,daily=3,max=6,dd="trailing",days=5,split=80,note="6% intraday trailing max loss."))]))
F.append(firm("blueguardian","Blue Guardian","BG","#2563eb",[
 prog("2std","2-Step Standard",S6,TWO,base("Blue Guardian","BG","#2563eb",program="2-Step Standard",t1=8,t2=4,daily=4,max=8,days=3,split=85,news="Not allowed",note="Daily loss 4% of initial balance. News trading only on Instant accounts. Bi-weekly payouts.")),
 prog("2pro","2-Step Pro",S6,TWO,base("Blue Guardian","BG","#2563eb",program="2-Step Pro",t1=10,t2=4,daily=4,max=10,dd="trailing",days=4,split=85,fundedCons=25,news="Not allowed",note="25% consistency on funded. First payout after 14 days; payouts capped at $10,000 until two are paid. Guardian Shield closes trades at 2% floating loss."))]))
F.append(firm("goatfunded","Goat Funded Trader","GT","#84cc16",[
 prog("goat","2 Step GOAT",S6,TWO,base("Goat Funded Trader","GT","#84cc16",program="2 Step GOAT",t1=8,t2=6,daily=4,max=10,days=3,split=80,note="Min 3 profitable days per step. Funded: $3,000 daily profit cap, bi-weekly payouts.")),
 prog("std","2 Step Standard",S6,TWO,base("Goat Funded Trader","GT","#84cc16",program="2 Step Standard",t1=10,t2=5,daily=5,max=10,days=3,split=80,note="Funded: $3,000 daily profit cap.")),
 prog("pro","2 Step PRO",S6,TWO,base("Goat Funded Trader","GT","#84cc16",program="2 Step PRO",t1=8,t2=4,daily=4,max=8,days=3,split=80,note="Balance-based daily loss. Funded: $3,000 daily profit cap, 3 profitable days per payout."))]))
R('reach +6%."})}]}],kd=(t,e)=>','reach +6%."})}]},'+",".join(F)+'],kd=(t,e)=>')
R('brightfunded:{domain:"brightfunded.com",pfm:"brightfunded"}}','brightfunded:{domain:"brightfunded.com",pfm:"brightfunded"},blueguardian:{domain:"blueguardian.com",pfm:"blue-guardian"},goatfundedtrader:{domain:"goatfundedtrader.com",pfm:"goat-funded-trader"}}')
open(p,'w',encoding='utf-8').write(s);print('ok')
