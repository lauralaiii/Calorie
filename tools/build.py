import re,sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    assert n==count,(old[:60],n)
    s=s.replace(old,new)
# 1. hide photo-estimate section
rep("<div style='font-weight:600'>📷 拍照估算熱量</div>","<div id=ph_sec hidden><div style='font-weight:600'>📷 拍照估算熱量</div>")
rep("<div id=ph_out></div>\n<hr style='border:0;border-top:1px dashed var(--bd);margin:16px 0 12px'>","<div id=ph_out></div>\n<hr style='border:0;border-top:1px dashed var(--bd);margin:16px 0 12px'></div>")
# 2. swap Claude storage for Firebase
a=s.index("if(!window.claude||!claude.use){setSyn('local'")
b=s.index("此身分不能儲存資料');return}",a)+len("此身分不能儲存資料');return}")
s=s[:a]+"var db=FAM.db,id=FAM.uid;if(!db||!id){setSyn('local','請先用 Google 登入');return}"+s[b:]
# 3. title + login overlay + firebase
rep("<title>專屬熱量計算器</title>","<title>專屬熱量計算器（家庭版）</title>\n<link rel=manifest href=manifest.json><meta name=theme-color content=#2f8f5b><meta name=apple-mobile-web-app-capable content=yes><link rel=apple-touch-icon href=icon.png>")
rep("</style>\n<script>try{var __t","#ae_box,#ph_sec,#ea_box,.ee [data-eeai]{display:none!important}\n#fam_gate{position:fixed;inset:0;z-index:999;background:var(--bg);display:grid;place-items:center;padding:24px}\n#fam_gate[hidden]{display:none}\n#fam_gate .box{max-width:380px;width:100%;text-align:center}\n#fam_gate h2{font-size:26px;margin:0 0 6px}\n#fam_gate p{color:var(--mu);margin:0 0 20px}\n#fam_gate button{width:100%;padding:14px;font:inherit;font-weight:600;border-radius:12px;border:1px solid var(--bd);background:var(--card);color:var(--tx);cursor:pointer;display:flex;gap:10px;align-items:center;justify-content:center}\n#fam_gate .err{color:var(--wn);background:var(--wns);border-radius:10px;padding:10px 12px;margin-top:14px;font-size:14px}\n#fam_bar{display:flex;gap:8px;align-items:center;justify-content:flex-end;font-size:13px;color:var(--mu);margin:-8px 0 8px;flex-wrap:wrap}\n#fam_bar button{font:inherit;font-size:13px;background:none;border:1px solid var(--bd);border-radius:8px;padding:4px 10px;color:var(--mu);cursor:pointer}\n</style>\n<script>try{var __t")
rep("<body>\n<main>","<body>\n<div id=fam_gate><div class=box><div style=font-size:56px>🥗</div><h2>專屬熱量計算器</h2><p>家庭版・請用你的 Google 帳號登入<br>手機和電腦登入同一個帳號，紀錄會自動同步</p><button id=fam_in type=button><svg width=20 height=20 viewBox=\"0 0 48 48\" aria-hidden=true><path fill=#FFC107 d=\"M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34.1 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z\"/><path fill=#FF3D00 d=\"M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34.1 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z\"/><path fill=#4CAF50 d=\"M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z\"/><path fill=#1976D2 d=\"M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z\"/></svg>用 Google 登入</button><div id=fam_err class=err hidden></div></div></div>\n<main>\n<div id=fam_bar hidden><span id=fam_who></span><button id=fam_out type=button>登出</button></div>")
# 4. pull list: also sync keys added later (e.g. ct_cyc)
_L="'ct_drugs','ct_mc','ct_uis'].forEach(function(k){var r=R[k]"
for _k in ['ct_cyc']:
    if "'"+_k+"'" in s and s.count(_L)>=1 and ("'ct_uis','"+_k+"'") not in s:
        s=s.replace(_L,"'ct_drugs','ct_mc','ct_uis','"+_k+"'].forEach(function(k){var r=R[k]",1)
# 5. text tweaks for removed AI bits
s=s.replace("；也可以直接改數字，或改名稱後請 Claude 重新估算。","；也可以直接改數字。")
# 6. sticky record bar: no Claude header outside claude.ai
s=s.replace("@media (hover:none){#rs_bar{top:100px!important}}","")
fam=open(sys.argv[3],encoding='utf-8').read()
rep("</body>","<script src=\"https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js\"></script>\n<script src=\"https://www.gstatic.com/firebasejs/10.12.2/firebase-auth-compat.js\"></script>\n<script src=\"https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore-compat.js\"></script>\n<script src=\"config.js\"></script>\n<script>\n"+fam+"\n</script>\n</body>")
# 7. 自動更新：打開或切回 app 時檢查網站上的版本，有新版就重新載入（等資料上傳完）
import hashlib
_v=hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
_upd="""<script>
(function(){var V='%s';
function chk(){if(location.protocol.indexOf('http')!==0)return;
  fetch(location.pathname+'?v='+Date.now(),{cache:'no-store'}).then(function(r){return r.ok?r.text():''}).then(function(t){var m=t.match(/var FAMV='([0-9a-f]{10})'/);if(!m||m[1]===V)return;
    var k='fam_upd_'+m[1];try{if(sessionStorage.getItem(k))return;}catch(e){}
    var busy=window.SY&&(SY.busy||Object.keys(SY.dirty||{}).length);if(busy){setTimeout(chk,3000);return}
    try{sessionStorage.setItem(k,1)}catch(e){}location.reload()}).catch(function(){})}
setTimeout(chk,1500);document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible')chk()});
})();var FAMV='%s';
</script>
</body>""" % (_v,_v)
rep("</body>",_upd)
assert "claude.use('db')" not in s and "claude.use('user')" not in s
open(dst,'w',encoding='utf-8').write(s)
print("ok",len(s))
