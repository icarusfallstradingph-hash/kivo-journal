import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
assert 'kvTraits' not in s
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# state for custom tags
R('var _b=R.useState(cfg.bio||""),bio=_b[0],setBio=_b[1];',
  'var _b=R.useState(cfg.bio||""),bio=_b[0],setBio=_b[1];var _tg=R.useState(Array.isArray(cfg.tags)?cfg.tags.join(", "):""),tagTxt=_tg[0],setTagTxt=_tg[1];var cleanTags=function(){return String(tagTxt||"").split(",").map(function(x){return x.replace(/[^\\w\\s&+#.\\/\\-]/g,"").replace(/\\s+/g," ").trim().slice(0,24)}).filter(Boolean).slice(0,4)};')
# input under bio
R('placeholder:"Gold trader · The5ers funded",onChange:function(e){setBio(e.target.value)}})',
  'placeholder:"Gold trader · The5ers funded",onChange:function(e){setBio(e.target.value)}}),h("label",null,"Trader tags (optional, up to 4)"),h("input",{className:"kvs-in",value:tagTxt,maxLength:110,placeholder:"e.g. Gold sniper, NY session, Patience pays",onChange:function(e){setTagTxt(e.target.value)}}),h("p",{style:{margin:"6px 0 0",fontSize:12,color:"#8b919c",lineHeight:1.5}},"Separate with commas. Kivo also adds tags from your trades, like \\u201cXAUUSD lover\\u201d or \\u201cSniper\\u201d.")')
# payload: custom tags + auto traits
R('socials:cleanSoc(soc),certs:cleanCerts(),dollars:dollars,accounts:out,trades:tr.slice(0,300),at:new Date().toISOString()}};',
  'socials:cleanSoc(soc),certs:cleanCerts(),tags:cleanTags(),auto:kvTraits((S.trades||[]).filter(function(t){return sel.indexOf(t.accountId)>=0})),dollars:dollars,accounts:out,trades:tr.slice(0,300),at:new Date().toISOString()}};')
R('save({slug:slug,accounts:sel,dollars:dollars,trades:showT,title:title,bio:bio,avatar:avatar,',
  'save({slug:slug,accounts:sel,dollars:dollars,trades:showT,title:title,bio:bio,tags:cleanTags(),avatar:avatar,')
fn=r'''function kvTraits(ts){var out=[];ts=(ts||[]).filter(function(t){return t&&t.symbol});var n=ts.length;if(n<5)return out;
var cnt={},days={},longs=0,sides=0,hrs={am:0,pm:0,night:0},setups={},tagged=0;
ts.forEach(function(t){var sy=String(t.symbol).toUpperCase().replace(/[^A-Z0-9.!]/g,"").slice(0,12);if(sy)cnt[sy]=(cnt[sy]||0)+1;var d=String(t.date||"");if(d.length>=10)days[d.slice(0,10)]=1;
var sd=String(t.side||t.direction||"");if(/long|buy/i.test(sd)){longs++;sides++}else if(/short|sell/i.test(sd))sides++;
var hh=parseInt(d.slice(11,13),10);if(!isNaN(hh)){if(hh>=20||hh<5)hrs.night++;else if(hh<12)hrs.am++;else hrs.pm++}
var su=Array.isArray(t.setup)?t.setup:(t.setup?String(t.setup).split(","):[]);su=su.map(function(x){return String(x).trim()}).filter(Boolean);if(su.length){tagged++;su.forEach(function(x){setups[x]=(setups[x]||0)+1})}});
var top=Object.keys(cnt).sort(function(a,b){return cnt[b]-cnt[a]})[0];if(top&&cnt[top]/n>=.5)out.push({k:"sym",t:top+" lover",why:Math.round(cnt[top]/n*100)+"% of trades on "+top});
if(sides>=5){var lr=longs/sides;if(lr>=.7)out.push({k:"long",t:"Long bias",why:Math.round(lr*100)+"% of trades are longs"});else if(lr<=.3)out.push({k:"short",t:"Short seller",why:Math.round((1-lr)*100)+"% of trades are shorts"})}
var nd=Object.keys(days).length;if(nd){var tpd=n/nd;if(tpd<=2)out.push({k:"sniper",t:"Sniper",why:tpd.toFixed(1)+" trades per trading day"});else if(tpd>=6)out.push({k:"scalp",t:"Scalper",why:tpd.toFixed(1)+" trades per trading day"})}
var ht=hrs.am+hrs.pm+hrs.night;if(ht>=5){if(hrs.night/ht>=.5)out.push({k:"night",t:"Night owl",why:Math.round(hrs.night/ht*100)+"% of trades after 8 pm"});else if(hrs.am/ht>=.6)out.push({k:"am",t:"Morning trader",why:Math.round(hrs.am/ht*100)+"% of trades before noon"})}
var ts2=Object.keys(setups).sort(function(a,b){return setups[b]-setups[a]})[0];if(ts2&&tagged>=4&&setups[ts2]/tagged>=.4)out.push({k:"setup",t:ts2.slice(0,18)+" hunter",why:"Most-used setup: "+ts2.slice(0,30)});
return out.slice(0,5)}
'''
k=s.index('<script>');k=s.index('>',k)+1;s=s[:k]+fn+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok')
