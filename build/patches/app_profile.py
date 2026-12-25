import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
assert 'kvs-avi' not in s
def R(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
R('var _b=R.useState(cfg.bio||""),bio=_b[0],setBio=_b[1];',
 'var _b=R.useState(cfg.bio||""),bio=_b[0],setBio=_b[1];var _av=R.useState(cfg.avatar||""),avatar=_av[0],setAvatar=_av[1];'
 'var pick=function(e){var f=e.target.files&&e.target.files[0];e.target.value="";if(!f)return;if(!/^image\\//.test(f.type)){setMsg("Choose an image file.");return}var img=new Image(),u=URL.createObjectURL(f);'
 'img.onload=function(){var z=320,c=document.createElement("canvas");c.width=c.height=z;var m=Math.min(img.width,img.height),g=c.getContext("2d");g.fillStyle="#111";g.fillRect(0,0,z,z);g.drawImage(img,(img.width-m)/2,(img.height-m)/2,m,m,0,0,z,z);URL.revokeObjectURL(u);setAvatar(c.toDataURL("image/jpeg",.85));setMsg("Photo added. Press Update profile to put it on your page.")};'
 'img.onerror=function(){URL.revokeObjectURL(u);setMsg("Couldn\'t read that image. Try a JPG or PNG.")};img.src=u};')
R('bio:bio.trim().slice(0,240),dollars:dollars,accounts:out','bio:bio.trim().slice(0,240),avatar:avatar||"",dollars:dollars,accounts:out')
R('title:title,bio:bio,publishedAt:','title:title,bio:bio,avatar:avatar,publishedAt:')
R('h("div",{className:"kvs-card"},h("label",null,"Name on the page")',
 'h("div",{className:"kvs-card"},h("label",null,"Profile picture"),h("div",{className:"kvs-av"},h("span",{className:"kvs-avi"},avatar?h("img",{src:avatar,alt:""}):((title||"?").trim().charAt(0)||"?").toUpperCase()),h("label",{className:"kvs-b kvs-up"},avatar?"Change photo":"Upload photo",h("input",{type:"file",accept:"image/png,image/jpeg,image/webp,image/gif",onChange:pick,style:{display:"none"}})),avatar?h("button",{type:"button",className:"kvs-b",onClick:function(){setAvatar("")}},"Remove"):null),h("label",null,"Name on the page")')
R('link?"Your journal is public":"Share your journal"','link?"Your profile is public":"Make your profile public"')
R('"Anyone with this link can see a read-only snapshot. Last updated "','"Anyone with this link can see your profile and a read-only snapshot of your journal. Last updated "')
R('busy?"Working…":link?"Update public page":"Create public link"','busy?"Working…":link?"Update profile":"Publish profile"')
R('label:"Public link",short:"Share"','label:"Profile",short:"Profile"')
R('share:"Share a read-only page of your journal",','share:"Your public trader profile",')
R('h("path",{d:"M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1 1M14 10a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1-1"})',
 'h("circle",{cx:12,cy:8,r:4}),h("path",{d:"M4 20.5c1.2-3.8 4.3-5.5 8-5.5s6.8 1.7 8 5.5"})')
css='''.kvs-av{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.kvs-avi{width:56px;height:56px;border-radius:50%;overflow:hidden;display:grid;place-items:center;background:linear-gradient(135deg,#2a2b30,#121316);border:1px solid rgba(255,255,255,.14);font-size:22px;font-weight:600;color:#e6e7ea;flex:0 0 auto}.kvs-avi img{width:100%;height:100%;object-fit:cover;display:block}
.kvs-card label.kvs-up{display:inline-flex;margin:0!important;font-size:13px;color:#e6e7ea}html.light .kvs-card label.kvs-up{color:#0c0d10}html.light .kvs-avi{background:#eef0f3;color:#0c0d10;border-color:rgba(0,0,0,.1)}
'''
x=s.index('</style>'); s=s[:x]+css+s[x:]
open(p,'w',encoding='utf-8').write(s); print('ok')
