import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
R('i={week:"thisweek",view:"all",curs:[],impacts:["High","Medium"],withNotes:!1,...r.filters||{}}',
  'i={week:"thisweek",view:"all",curs:[],impacts:["High","Medium"],withNotes:!1,...r.filters||{}};if(i.withNotes&&!Object.values(a).some(q=>q&&(q.pre||q.post)))i={...i,withNotes:!1};let kvNewsReset=()=>e(I=>({...I,news:{...I.news||{},filters:{week:i.week,view:"all",curs:[],impacts:["High","Medium"],withNotes:!1}}}))')
R('body:i.view==="notes"?"Open any event and write your plan before the release.":"Try another currency or impact level."})',
  'body:i.view==="notes"?"Open any event and write your plan before the release.":"Try another currency or impact level.",action:i.view==="notes"?null:T.default.createElement("button",{type:"button",onClick:kvNewsReset,className:"mt-1 h-9 px-4 rounded-full border border-[#2a2f3a] text-[13px] text-zinc-200 hover:border-zinc-400"},"Show all events")})')
open(p,'w',encoding='utf-8').write(s);print('ok')
