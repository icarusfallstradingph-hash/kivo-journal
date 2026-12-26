import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
assert 'pickCover' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
R('var _cb=R.useState(cfg.calBg||"crimson")',
  'var _cv=R.useState(cfg.cover||""),cover=_cv[0],setCover=_cv[1];var pickCover=function(e){var f=e.target.files&&e.target.files[0];e.target.value="";if(!f)return;if(!/^image\\//.test(f.type)){setMsg("Choose an image file.");return}var img=new Image(),u=URL.createObjectURL(f);img.onload=function(){var W=Math.min(1500,img.width),H=Math.round(W*img.height/img.width);if(H>1000){H=1000;W=Math.round(H*img.width/img.height)}var c=document.createElement("canvas");c.width=W;c.height=H;var g=c.getContext("2d");g.fillStyle="#111";g.fillRect(0,0,W,H);g.drawImage(img,0,0,W,H);URL.revokeObjectURL(u);var q=.82,out=c.toDataURL("image/jpeg",q);while(out.length>450000&&q>.5){q-=.08;out=c.toDataURL("image/jpeg",q)}setCover(out);setMsg("Cover photo added. Press Update profile to put it on your page.")};img.onerror=function(){URL.revokeObjectURL(u);setMsg("Couldn\'t read that image. Try a JPG or PNG.")};img.src=u};var _cb=R.useState(cfg.calBg||"crimson")')
R('h("div",{className:"kvs-card"},h("label",null,"Profile picture"),',
  'h("div",{className:"kvs-card"},h("label",null,"Cover photo"),h("div",{style:{position:"relative",height:120,borderRadius:14,overflow:"hidden",border:"1px solid rgba(255,255,255,.12)",background:cover?"#000 url("+cover+") center/cover":"linear-gradient(120deg,#4a0d18,#1a080b 55%,#0e0e10)",display:"flex",alignItems:"flex-end",gap:8,padding:10,marginBottom:6}},h("label",{className:"kvs-b kvs-up"},cover?"Change cover":"Upload cover",h("input",{type:"file",accept:"image/png,image/jpeg,image/webp",onChange:pickCover,style:{display:"none"}})),cover?h("button",{type:"button",className:"kvs-b",onClick:function(){setCover("")}},"Remove"):null),h("p",{style:{margin:"0 0 12px",fontSize:12,color:"#8b919c",lineHeight:1.5}},"Wide photos work best. It sits behind your name, like a TikTok profile."),h("label",null,"Profile picture"),')
R('avatar:avatar||"",calBg:','avatar:avatar||"",cover:/^data:image\\/jpeg;base64,/.test(cover)?cover:"",calBg:')
R('title:title,bio:bio,tags:cleanTags(),avatar:avatar,','title:title,bio:bio,tags:cleanTags(),avatar:avatar,cover:cover,')
open(p,'w',encoding='utf-8').write(s);print('ok')
