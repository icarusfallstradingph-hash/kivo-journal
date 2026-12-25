import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'kvs-cert' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
R('var _s=R.useState(""),msg=_s[0],setMsg=_s[1],_w=R.useState(!1)',
  'var _ce=R.useState(cfg.certs||[]),certs=_ce[0],setCerts=_ce[1];'
  'var addCert=function(e){var fs=[].slice.call(e.target.files||[]);e.target.value="";fs.slice(0,Math.max(0,4-certs.length)).forEach(function(f){if(!/^image\\//.test(f.type)){setMsg("Certificates must be images (PNG or JPG). Screenshot a PDF first.");return}var img=new Image(),u=URL.createObjectURL(f);img.onload=function(){var W=img.width,H=img.height,k=Math.min(1,1400/Math.max(W,H));W=Math.round(W*k);H=Math.round(H*k);var c=document.createElement("canvas");c.width=W;c.height=H;var g=c.getContext("2d");g.fillStyle="#fff";g.fillRect(0,0,W,H);g.drawImage(img,0,0,W,H);URL.revokeObjectURL(u);var d=c.toDataURL("image/jpeg",.74);setCerts(function(p){return p.length>=4?p:p.concat([{id:Math.random().toString(36).slice(2,9),img:d,title:"",date:"",url:""}])});setMsg("Certificate added. Press Update profile to put it on your page.")};img.onerror=function(){URL.revokeObjectURL(u);setMsg("Couldn\'t read that image.")};img.src=u});if(fs.length+certs.length>4)setMsg("Up to 4 certificates.")};'
  'var setCert=function(id,patch){setCerts(function(p){return p.map(function(c){return c.id===id?Object.assign({},c,patch):c})})};'
  'var cleanCerts=function(){return certs.filter(function(c){return/^data:image\\/jpeg;base64,/.test(c.img)}).slice(0,4).map(function(c){var u=String(c.url||"").trim();if(u&&!/^https?:\\/\\//i.test(u))u="https://"+u;try{var U=new URL(u);u=U.protocol==="https:"&&u.length<=300?U.href:""}catch(e){u=""}return{img:c.img,title:String(c.title||"").trim().slice(0,80),date:/^\\d{4}-\\d{2}-\\d{2}$/.test(c.date||"")?c.date:"",url:u}})};'
  'var _s=R.useState(""),msg=_s[0],setMsg=_s[1],_w=R.useState(!1)')
R('socials:cleanSoc(soc),dollars:dollars,','socials:cleanSoc(soc),certs:cleanCerts(),dollars:dollars,')
R('var res=await sb.from("public_shares").upsert({slug:slug,user_id:u.id,data:build(),',
  'var payload=build();if(JSON.stringify(payload).length>1400000)throw new Error("Your page is too large to publish. Remove a certificate or the calendar picture, or untick the trade list.");var res=await sb.from("public_shares").upsert({slug:slug,user_id:u.id,data:payload,')
R('calBg:calBg,calImg:calImg,socials:soc,publishedAt:','calBg:calBg,calImg:calImg,socials:soc,certs:certs,publishedAt:')
ui=r'''h("div",{className:"kvs-card kvs-cert"},h("label",null,"Prop firm certificates"),h("p",{className:"kvs-hint"},"Upload the certificates your firm sent you (funded, passed, payout). Up to 4 images. Add the firm\u2019s verify link if it has one."),
h("div",{className:"kvs-certs"},certs.map(function(c){return h("div",{key:c.id,className:"kvs-ci"},h("img",{src:c.img,alt:c.title||"Certificate"}),h("div",{className:"kvs-cf"},
h("input",{className:"kvs-in",value:c.title,maxLength:80,placeholder:"e.g. The5ers $100K Funded",onChange:function(e){setCert(c.id,{title:e.target.value})}}),
h("input",{className:"kvs-in",type:"date",value:c.date,onChange:function(e){setCert(c.id,{date:e.target.value})}}),
h("input",{className:"kvs-in",value:c.url,maxLength:300,placeholder:"Verify link (optional)",onChange:function(e){setCert(c.id,{url:e.target.value})}}),
h("button",{type:"button",className:"kvs-b",onClick:function(){setCerts(function(p){return p.filter(function(x){return x.id!==c.id})})}},"Remove")))}),
certs.length<4?h("label",{className:"kvs-b kvs-up kvs-add"},"+ Add certificate",h("input",{type:"file",accept:"image/png,image/jpeg,image/webp",multiple:!0,onChange:addCert,style:{display:"none"}})):null)),
h("div",{className:"kvs-act"},'''
R('h("div",{className:"kvs-act"},h("button",{type:"button",className:"kvs-pub"',ui+'h("button",{type:"button",className:"kvs-pub"')
css='''.kvs-cert{margin-top:16px}.kvs-certs{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}
.kvs-ci{border:1px solid rgba(255,255,255,.08);border-radius:14px;overflow:hidden;background:rgba(255,255,255,.02)}.kvs-ci img{display:block;width:100%;aspect-ratio:4/3;object-fit:contain;background:#0b0b0d}
.kvs-cf{display:flex;flex-direction:column;gap:6px;padding:10px}.kvs-add{min-height:120px;display:flex!important;align-items:center;justify-content:center;border-style:dashed!important}
'''
i=s.index('</style>'); s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s); print('ok')
