import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'KvCoachIcon' not in s
icon='var KvCoachIcon=function(p){var h=Er.default.createElement;return h("svg",{viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:1.8,strokeLinecap:"round",strokeLinejoin:"round",className:p.className,style:p.style},h("circle",{cx:10.5,cy:10.5,r:6.5}),h("path",{d:"M20.5 20.5l-5.3-5.3"}),h("path",{d:"M7 12.5l2.2-2.4 1.8 1.6 2.9-3.4"}))};\n'
k=s.index('var Je=['); s=s[:k]+icon+s[k:]
a='{id:"insights",hue:"#a855f7",label:"Insights & coach",short:"Insights",icon:Kt,'
assert s.count(a)==1; s=s.replace(a,a.replace('icon:Kt','icon:KvCoachIcon'))
open(p,'w',encoding='utf-8').write(s);print('ok')
