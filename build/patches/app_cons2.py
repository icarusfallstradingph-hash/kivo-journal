import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'kvConsTog' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# On/Off switch + % for the account's consistency rule, next to the inactivity limit
tog=('h("label",null,"Consistency rule",h("span",null,'
 'h("button",{type:"button",className:"kvConsTog","aria-pressed":Number(rules.consistency)>0,onClick:function(){var on=Number(rules.consistency)>0;'
 'setAcc({rules:Object.assign({},rules,on?{consistency:0,consistencyLast:rules.consistency}:{consistency:Number(rules.consistencyLast)||50})})},'
 'style:{height:34,padding:"0 12px",borderRadius:10,border:"1px solid "+(Number(rules.consistency)>0?"rgba(52,211,153,.45)":"rgba(255,255,255,.12)"),background:Number(rules.consistency)>0?"rgba(52,211,153,.12)":"rgba(0,0,0,.3)",color:Number(rules.consistency)>0?"#6ee7b7":"#a1a1aa",font:"inherit",fontSize:13,cursor:"pointer"}},'
 'Number(rules.consistency)>0?"On":"Off"),'
 'Number(rules.consistency)>0?h("input",{type:"number",min:1,max:99,value:rules.consistency,"aria-label":"Consistency limit in percent",onChange:function(e){var v=e.target.value;setAcc({rules:Object.assign({},rules,{consistency:v===""?"":Math.min(99,Math.max(1,Number(v)||0))||""})})}}):null,'
 'Number(rules.consistency)>0?"%":null)),')
R('h("label",null,"Inactivity limit",', tog+'h("label",null,"Inactivity limit",')
# Consistency card only when this account has a rule
R('ocard("Consistency rule",','!(Number(rules.consistency)>0)?null:ocard("Consistency rule",')
# card and calculator follow the rule when it changes
R('R.useEffect(function(){setPct(Number(rules.consistency)||50)},[i&&i.id]);','R.useEffect(function(){setPct(Number(rules.consistency)||50)},[i&&i.id,rules.consistency]);')
open(p,'w',encoding='utf-8').write(s);print('ok')
