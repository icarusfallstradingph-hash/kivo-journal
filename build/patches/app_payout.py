import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'id:"wait"' not in s
old='];c&&S.push({id:"days"'
assert s.count(old)==1
inj='];(()=>{let w=e&&e.payoutWait!=null&&e.payoutWait!==""?Number(e.payoutWait):e&&e.fundedAt?14:0,base=d?String(d.date).slice(0,10):e&&e.fundedAt;if(w>0&&base){let op=Ct(base,w),td=gt(),left=Math.max(0,Math.round((new Date(op+"T00:00:00")-new Date(td+"T00:00:00"))/864e5));S.push({id:"wait",label:`${w} days since ${d?"last payout":"funded"}`,ok:td>=op,detail:td>=op?"Payout window is open":`Opens ${St(op)} \\xB7 ${left} day${left===1?"":"s"} left`,progress:Math.min(1,Math.max(0,(w-left)/w))})}})();c&&S.push({id:"days"'
s=s.replace(old,inj,1)
open(p,'w',encoding='utf-8').write(s); print('ok')
