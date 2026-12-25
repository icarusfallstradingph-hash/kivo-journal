import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'kvCardTpl' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# picker list: Gothic out, Axiom renamed, five new templates
R('jl=[{id:"axiom",name:"Axiom"},{id:"ticket",name:"Ticket"},{id:"minimal",name:"Minimal"},{id:"neon",name:"Neon"},{id:"split",name:"Split"},{id:"gothic",name:"Gothic"}]',
  'jl=[{id:"axiom",name:"Signature"},{id:"ticket",name:"Ticket"},{id:"minimal",name:"Minimal"},{id:"neon",name:"Neon"},{id:"split",name:"Split"},{id:"anime",name:"Anime"},{id:"comic",name:"Comic"},{id:"rosso",name:"Rosso"},{id:"giallo",name:"Giallo"},{id:"track",name:"Track"}]')
# saved cards that used Gothic fall back to Signature
R('function mi({d:t,o:e,account:r,innerRef:a,onDragGraphic:i,layer:n}){','function mi({d:t,o:e,account:r,innerRef:a,onDragGraphic:i,layer:n}){e&&e.template==="gothic"&&(e={...e,template:"axiom"});')
# render the new templates
R('if(e.template==="gothic"){let rt=Math.min(o,d)/1080',
  'if(["anime","comic","rosso","giallo","track"].includes(e.template)){R=kvCardTpl(e.template,{h:u.default.createElement,c,o,d,g,p,C,G,U,K,t,$,S,xt,lt,_,z,O,e})}if(e.template==="gothic"){let rt=Math.min(o,d)/1080')
# picker thumbnails
R('t==="split"&&u.default.createElement(u.default.Fragment,null,u.default.createElement("span",{className:"absolute left-0 top-0 bottom-0 w-3 bg-accent/80"})',
  'kvThumb(t,u.default.createElement),t==="split"&&u.default.createElement(u.default.Fragment,null,u.default.createElement("span",{className:"absolute left-0 top-0 bottom-0 w-3 bg-accent/80"})')
fn=r'''function kvThumb(t,h){var m={anime:"linear-gradient(180deg,#2b1055,#c2417a 55%,#ffb35c)",comic:"radial-gradient(circle,rgba(0,0,0,.35) 30%,transparent 34%) 0 0/5px 5px,#ffd23f",rosso:"linear-gradient(135deg,#e8212e,#7a0a12)",giallo:"linear-gradient(135deg,#ffd000,#e0a400)",track:"repeating-linear-gradient(45deg,#222 0 2px,#111 2px 4px)"};if(!m[t])return null;return h("span",{style:{position:"absolute",inset:2,borderRadius:4,background:m[t]}},t==="track"?h("span",{style:{position:"absolute",left:"38%",top:0,bottom:0,width:"24%",borderLeft:"2px solid var(--accent)",borderRight:"2px solid var(--accent)"}}):null,t==="comic"?h("span",{style:{position:"absolute",left:"30%",top:"30%",width:"40%",height:"40%",background:"#ff3b30",clipPath:"polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)"}}):null,t==="anime"?h("span",{style:{position:"absolute",left:"30%",top:"35%",width:"40%",height:"40%",borderRadius:"50%",background:"linear-gradient(#ffe259,#ff4e50)"}}):null,t==="giallo"?h("span",{style:{position:"absolute",left:0,bottom:0,width:"60%",height:"40%",background:"#111",clipPath:"polygon(0 30%,100% 100%,0 100%)"}}):null,t==="rosso"?h("span",{style:{position:"absolute",right:"15%",top:"18%",width:"34%",height:"40%",borderRadius:"50%",background:"#fff"}}):null)}
function kvCardTpl(id,X){var h=X.h,c=X.c,o=X.o,d=X.d,t=X.t,up=t.net>=0,tall=d/o>1.2,wide=o/d>1.4,e=X.e,ownBg=e.bg==="gradient"||e.bg==="dark";
var big=c(tall?200:wide?150:178),dir=X.K?(t.direction==="Long"?"\u25B2 LONG":"\u25BC SHORT")+X.$:"",title=String(X.U||"").toUpperCase();
var pos=function(s){return Object.assign({position:"absolute"},s)};
var statRow=function(st){return h("div",{style:{display:"flex",flexWrap:"wrap",gap:c(14),marginTop:c(30),justifyContent:st.center?"center":"flex-start"}},X.G?h("span",{style:st.pill},X.G):null,X.S.map(function(kv){return h("span",{key:kv[0],style:st.pill},h("span",{style:{opacity:.6,marginRight:c(10)}},kv[0]),kv[1])}))};
var foot=function(col){return h("div",{style:{display:"flex",justifyContent:"space-between",alignItems:"flex-end",fontSize:c(22),color:col,marginTop:"auto",gap:c(20)}},X.lt||h("div",null),X._?h("span",null,X._):null)};
var head=function(pill){return h("div",{style:{display:"flex",justifyContent:"space-between",alignItems:"center",gap:c(20)}},pill&&X.xt&&X.xt.props&&X.xt.props.children?h("div",{style:{background:"#0d0d0d",padding:c(14)+"px "+c(22)+"px",borderRadius:c(16)}},X.xt):X.xt,null)};
var body,bg,layers=[];
if(id==="anime"){bg={background:"linear-gradient(180deg,#22104a 0%,#5d1f7a 38%,#c2417a 62%,#ff8a5c 82%,#ffc371 100%)"};
var sr=Math.min(o,d)*0.62;
layers.push(h("div",{key:"sl",style:pos({inset:0,background:"repeating-conic-gradient(from 0deg at 50% 62%,rgba(255,255,255,0.07) 0deg 2deg,transparent 2deg 10deg)"})}));
layers.push(h("div",{key:"sun",style:pos({width:sr,height:sr,left:(o-sr)/2,top:d*0.62-sr/2,borderRadius:"50%",background:"linear-gradient(180deg,#fff3a8 0%,#ffd04d 40%,#ff5e62 100%)",boxShadow:"0 0 "+c(120)+"px rgba(255,120,120,0.55)",WebkitMaskImage:"linear-gradient(180deg,#000 52%,transparent 52%,transparent 56%,#000 56%,#000 64%,transparent 64%,transparent 69%,#000 69%,#000 76%,transparent 76%,transparent 82%,#000 82%,#000 88%,transparent 88%,transparent 95%,#000 95%)",maskImage:"linear-gradient(180deg,#000 52%,transparent 52%,transparent 56%,#000 56%,#000 64%,transparent 64%,transparent 69%,#000 69%,#000 76%,transparent 76%,transparent 82%,#000 82%,#000 88%,transparent 88%,transparent 95%,#000 95%)"})}));
layers.push(h("div",{key:"kj",style:pos({right:c(50),top:c(120),fontSize:c(260),fontWeight:900,color:"rgba(255,255,255,0.10)",lineHeight:1})},up?"\u52DD":"\u8CA0"));
body=h("div",{style:{position:"absolute",inset:0,padding:c(64),display:"flex",flexDirection:"column",fontFamily:X.z,color:"#fff"}},head(),
h("div",{style:{marginTop:"auto",marginBottom:"auto",textAlign:"center"}},
h("div",{style:{fontSize:c(38),fontWeight:800,letterSpacing:"0.18em",textShadow:"0 "+c(3)+"px 0 #22104a"}},title,dir?h("span",{style:{marginLeft:c(16),color:up?"#9dffcb":"#ffd1d8"}},dir):null),
h("div",{style:{fontSize:big,fontWeight:900,fontStyle:"italic",lineHeight:1,marginTop:c(18),letterSpacing:"-0.02em",WebkitTextStroke:c(5)+"px #22104a",textShadow:c(10)+"px "+c(10)+"px 0 #ff4f8b"}},X.C),
statRow({center:true,pill:{fontSize:c(26),fontWeight:700,padding:c(10)+"px "+c(20)+"px",borderRadius:c(999),background:"rgba(34,16,74,0.55)",border:"2px solid rgba(255,255,255,0.35)"}})),foot("rgba(255,255,255,0.75)"));}
else if(id==="comic"){bg={background:"#ffd23f",backgroundImage:"radial-gradient(circle,rgba(0,0,0,0.16) 22%,transparent 25%)",backgroundSize:c(26)+"px "+c(26)+"px"};
var bw=Math.min(o,d)*0.86,pts=[];for(var i=0;i<24;i++){var a=i/24*Math.PI*2,rr=i%2?0.66:1;pts.push((50+Math.cos(a)*50*rr).toFixed(1)+"% "+(50+Math.sin(a)*50*rr).toFixed(1)+"%")}
layers.push(h("div",{key:"fr",style:pos({inset:c(26),border:c(10)+"px solid #111",borderRadius:c(8)})}));
layers.push(h("div",{key:"bb",style:pos({width:bw+c(24),height:bw*0.72+c(24),left:(o-bw)/2-c(12),top:d*0.5-bw*0.36-c(12),background:"#111",clipPath:"polygon("+pts.join(",")+")"})}));
layers.push(h("div",{key:"bu",style:pos({width:bw,height:bw*0.72,left:(o-bw)/2,top:d*0.5-bw*0.36,background:up?"#ffffff":"#ff3b30",clipPath:"polygon("+pts.join(",")+")"})}));
body=h("div",{style:{position:"absolute",inset:c(36),padding:c(46),display:"flex",flexDirection:"column",fontFamily:X.z,color:"#111"}},
h("div",{style:{display:"flex",justifyContent:"space-between",alignItems:"flex-start"}},h("div",{style:{background:"#fff",border:c(5)+"px solid #111",padding:c(10)+"px "+c(18)+"px",borderRadius:c(6),fontWeight:800,fontSize:c(24)}},title+(dir?"  "+dir:"")),
h("div",{style:{transform:"rotate(-8deg)",fontSize:c(64),fontWeight:900,fontStyle:"italic",color:up?"#ff3b30":"#fff",WebkitTextStroke:c(4)+"px #111",textShadow:c(6)+"px "+c(6)+"px 0 #111"}},up?"PROFIT!":"OUCH!")),
h("div",{style:{marginTop:"auto",marginBottom:"auto",textAlign:"center"}},h("div",{style:{fontSize:big,fontWeight:900,lineHeight:1,letterSpacing:"-0.02em",color:up?"#111":"#fff",WebkitTextStroke:up?"0":c(4)+"px #111",transform:"rotate(-3deg)"}},X.C),
statRow({center:true,pill:{fontSize:c(26),fontWeight:800,padding:c(10)+"px "+c(18)+"px",background:"#111",color:"#ffd23f",border:"none"}})),foot("#111"));}
else if(id==="rosso"){bg={background:"radial-gradient(circle at 28% 18%,#ef2b37 0%,#b5121d 45%,#5b070d 100%)"};
layers.push(h("div",{key:"pin",style:pos({inset:0,backgroundImage:"repeating-linear-gradient(115deg,rgba(0,0,0,0.16) 0 "+c(5)+"px,transparent "+c(5)+"px "+c(16)+"px)"})}));
layers.push(h("svg",{key:"car",viewBox:"0 0 1000 300",preserveAspectRatio:"xMidYMax meet",style:pos({left:0,right:0,bottom:c(30),width:o,height:d*0.32,opacity:0.32})},h("path",{d:"M40 230 L120 205 L300 170 L430 120 L560 100 L700 110 L820 150 L930 175 L965 205 L960 235 L860 240 A60 60 0 0 0 740 240 L330 240 A60 60 0 0 0 210 240 Z",fill:"#000"}),h("circle",{cx:270,cy:240,r:48,fill:"#000"}),h("circle",{cx:800,cy:240,r:48,fill:"#000"})));
layers.push(h("div",{key:"flag",style:pos({left:0,right:0,top:0,height:c(14),background:"linear-gradient(90deg,#0a8f3c 0 33.3%,#f4f4f4 33.3% 66.6%,#d81e2c 66.6%)"})}));
layers.push(h("div",{key:"rd",style:pos({right:c(56),top:c(60),width:c(150),height:c(150),borderRadius:"50%",background:"#f4f4f4",border:c(8)+"px solid #111",display:"flex",alignItems:"center",justifyContent:"center",fontSize:c(up?68:46),fontWeight:900,fontStyle:"italic",color:"#111",letterSpacing:"-0.04em"})},up?"P1":"DNF"));
body=h("div",{style:{position:"absolute",inset:0,padding:c(64),paddingTop:c(80),display:"flex",flexDirection:"column",fontFamily:X.z,color:"#fff"}},head(),
h("div",{style:{marginTop:"auto",marginBottom:"auto"}},h("div",{style:{fontSize:c(34),fontWeight:800,letterSpacing:"0.22em",fontStyle:"italic"}},title,dir?h("span",{style:{marginLeft:c(16),opacity:.85}},dir):null),
h("div",{style:{fontSize:big,fontWeight:900,fontStyle:"italic",lineHeight:1,marginTop:c(14),letterSpacing:"-0.03em",textShadow:"0 "+c(8)+"px "+c(24)+"px rgba(0,0,0,0.45)"}},X.C),
statRow({pill:{fontSize:c(24),fontWeight:700,padding:c(10)+"px "+c(18)+"px",background:"rgba(0,0,0,0.35)",borderLeft:c(6)+"px solid #f4f4f4"}})),foot("rgba(255,255,255,0.75)"));}
else if(id==="giallo"){var hx="data:image/svg+xml,"+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="56" height="97" viewBox="0 0 56 97"><path d="M28 0 L56 16 L56 48 L28 64 L0 48 L0 16 Z M28 64 L28 97" fill="none" stroke="rgba(0,0,0,0.09)" stroke-width="2"/></svg>');
bg={background:"linear-gradient(140deg,#ffd60a 0%,#f5c000 55%,#d99a00 100%)"};
layers.push(h("div",{key:"hx",style:pos({inset:0,backgroundImage:"url(\""+hx+"\")",backgroundSize:c(56)+"px "+c(97)+"px"})}));
layers.push(h("div",{key:"w1",style:pos({left:0,bottom:0,width:o*0.75,height:d*0.34,background:"#0d0d0d",clipPath:"polygon(0 25%,100% 100%,0 100%)"})}));
layers.push(h("div",{key:"w2",style:pos({right:0,top:0,width:o*0.45,height:d*0.2,background:"#0d0d0d",clipPath:"polygon(30% 0,100% 0,100% 100%)"})}));
body=h("div",{style:{position:"absolute",inset:0,padding:c(64),display:"flex",flexDirection:"column",fontFamily:X.z,color:"#0d0d0d"}},head(true),
h("div",{style:{marginTop:"auto",marginBottom:"auto"}},h("div",{style:{fontSize:c(34),fontWeight:900,letterSpacing:"0.2em"}},title,dir?h("span",{style:{marginLeft:c(16),opacity:.7}},dir):null),
h("div",{style:{fontSize:big,fontWeight:900,lineHeight:1,marginTop:c(14),letterSpacing:"-0.03em",transform:"skewX(-8deg)",transformOrigin:"left"}},X.C),
statRow({pill:{fontSize:c(24),fontWeight:800,padding:c(10)+"px "+c(18)+"px",background:"#0d0d0d",color:"#ffd60a",clipPath:"polygon("+c(12)+"px 0,100% 0,calc(100% - "+c(12)+"px) 100%,0 100%)"}})),h("div",{style:{marginTop:"auto",display:"flex",justifyContent:"space-between",alignItems:"flex-end",fontSize:c(22),gap:c(20)}},h("div",{style:{color:"#f5c000"}},X.lt||null),X._?h("span",{style:{color:"#0d0d0d",fontWeight:700}},X._):null));}
else{var acc=X.p||"#e5232f";bg={background:"#111",backgroundImage:"repeating-linear-gradient(45deg,rgba(255,255,255,0.045) 0 "+c(6)+"px,transparent "+c(6)+"px "+c(12)+"px),repeating-linear-gradient(-45deg,rgba(0,0,0,0.5) 0 "+c(6)+"px,transparent "+c(6)+"px "+c(12)+"px)"};
layers.push(h("div",{key:"st",style:pos({top:0,bottom:0,left:o*0.4,width:o*0.2,borderLeft:c(26)+"px solid "+acc,borderRight:c(26)+"px solid "+acc,opacity:0.85})}));
var pctv=t.pct!=null?t.pct:(up?3:-3),f=Math.max(0,Math.min(1,0.5+pctv/10)),ang=-120+240*f,R0=Math.min(o,d)*0.12,cx=o-R0-c(60),cy=R0+c(56);
var ticks=[];for(var k=0;k<=12;k++){var aa=(-120+k*20-90)*Math.PI/180;ticks.push(h("line",{key:k,x1:Math.cos(aa)*0.78,y1:Math.sin(aa)*0.78,x2:Math.cos(aa)*0.95,y2:Math.sin(aa)*0.95,stroke:k>=10?"#ff3b30":"#ddd",strokeWidth:0.04}))}
layers.push(h("svg",{key:"g",viewBox:"-1 -1 2 2",style:pos({left:cx-R0,top:cy-R0,width:R0*2,height:R0*2})},h("circle",{r:0.98,fill:"#0b0b0b",stroke:"#333",strokeWidth:0.03}),ticks,h("line",{x1:0,y1:0,x2:0,y2:-0.82,stroke:up?"#2ee88f":"#ff4d67",strokeWidth:0.05,strokeLinecap:"round",transform:"rotate("+ang+")"}),h("circle",{r:0.08,fill:"#ddd"})));
body=h("div",{style:{position:"absolute",inset:0,padding:c(64),display:"flex",flexDirection:"column",fontFamily:X.z,color:"#fff"}},head(),
h("div",{style:{marginTop:"auto",marginBottom:"auto",textAlign:"center"}},h("div",{style:{fontSize:c(34),fontWeight:800,letterSpacing:"0.25em"}},title,dir?h("span",{style:{marginLeft:c(16),color:up?"#2ee88f":"#ff4d67"}},dir):null),
h("div",{style:{fontSize:big,fontWeight:900,lineHeight:1,marginTop:c(16),letterSpacing:"-0.02em",fontVariantNumeric:"tabular-nums",textShadow:"0 0 "+c(40)+"px rgba(0,0,0,0.9)"}},X.C),
statRow({center:true,pill:{fontSize:c(24),fontWeight:700,padding:c(10)+"px "+c(18)+"px",background:"rgba(0,0,0,0.7)",border:"1px solid rgba(255,255,255,0.18)"}})),foot("rgba(255,255,255,0.7)"));}
if(ownBg)Object.assign(X.O,bg,{backgroundSize:bg.backgroundSize||"auto"});
return h("div",{style:{position:"absolute",inset:0,overflow:"hidden"}},ownBg?null:h("div",{style:Object.assign({position:"absolute",inset:0,opacity:0.35},bg)}),layers,body)}
'''
k=s.index('function mi({d:t,o:e,account:r,innerRef:a,onDragGraphic:i,layer:n}){'); s=s[:k]+fn+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok')
