/* ---- 家庭版：Google 登入＋Firebase 雲端同步 ---- */
var FAM={db:null,uid:null,unsub:null};
(function(){
var $g=function(i){return document.getElementById(i)};
function famErr(t){var e=$g('fam_err');e.textContent=t;e.hidden=!t}
function clearCt(){try{Object.keys(localStorage).forEach(function(k){if(k.indexOf('ct_')===0)localStorage.removeItem(k)})}catch(e){}}
if(!window.firebase||!window.FIREBASE_CONFIG||!FIREBASE_CONFIG.apiKey||/請填/.test(FIREBASE_CONFIG.apiKey)){famErr('還沒設定 Firebase：請在 config.js 填入你的 Firebase 設定。');$g('fam_in').disabled=true;return}
firebase.initializeApp(FIREBASE_CONFIG);
var auth=firebase.auth(),fs=firebase.firestore();
var allow=(window.FAMILY_EMAILS||[]).map(function(x){return String(x).trim().toLowerCase()}).filter(Boolean);
$g('fam_in').onclick=function(){famErr('');var p=new firebase.auth.GoogleAuthProvider();p.setCustomParameters({prompt:'select_account'});
  auth.signInWithPopup(p).catch(function(e){var c=e&&e.code||'';
    if(c==='auth/popup-blocked')return famErr('登入視窗被擋住了，請再按一次「用 Google 登入」。如果還是不行：到 iPhone 的「設定 → App → Safari」，把「阻擋彈出式視窗」關掉再試。');
    if(c==='auth/operation-not-supported-in-this-environment')return famErr('這個瀏覽器不能登入，請改用 Safari 或 Chrome 打開這個網址。');
    if(c==='auth/popup-closed-by-user'||c==='auth/cancelled-popup-request')return;
    famErr('登入失敗（'+(c||e.message)+'）。如果是從 LINE 或其他 App 裡打開，請改用 Safari 或 Chrome 開啟。')})};
$g('fam_out').onclick=function(){clearCt();try{localStorage.removeItem('fam_uid')}catch(e){}auth.signOut().then(function(){location.reload()})};
function live(uid){if(FAM.unsub)FAM.unsub();var first=true,t=null;
  FAM.unsub=fs.collection('data/users/'+uid).onSnapshot(function(s){
    if(first){first=false;return}
    if(s.metadata.hasPendingWrites)return;
    var ch=s.docChanges().some(function(c){return c.doc.id.indexOf('bak_')!==0&&c.doc.id.indexOf('snap')!==0});
    if(!ch)return;clearTimeout(t);
    (function go(){t=setTimeout(function(){if(SY.busy||Object.keys(SY.dirty).length){go();return}syInit()},700)})();
  },function(){});}
auth.onAuthStateChanged(function(u){
  if(!u){$g('fam_gate').hidden=false;$g('fam_bar').hidden=true;FAM.db=null;FAM.uid=null;return}
  var em=(u.email||'').toLowerCase();
  if(allow.length&&allow.indexOf(em)<0){famErr('這個 Google 帳號（'+u.email+'）沒有使用權限，請換一個帳號，或請管理者把你加進名單。');auth.signOut();return}
  var last=null;try{last=localStorage.getItem('fam_uid')}catch(e){}
  if(last&&last!==u.uid){clearCt();try{localStorage.setItem('fam_uid',u.uid)}catch(e){}location.reload();return}
  try{localStorage.setItem('fam_uid',u.uid)}catch(e){}
  $g('fam_gate').hidden=true;$g('fam_bar').hidden=false;$g('fam_who').textContent='👤 '+(u.displayName||u.email);
  FAM.db=fs;FAM.uid=u.uid;SY.pulled=0;SY.ro=0;SY.fail=0;
  syInit().then(function(){live(u.uid)});
});
})();
