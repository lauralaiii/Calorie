# 專屬熱量計算器（家庭版）— 給 Claude 的說明

這是使用者自己的熱量計算器 Claude artifact 的「家庭版」複製品，給家人用。
使用者的原版（claude.ai artifact「專屬熱量計算器」）不要更動。

## 架構
- 網站：GitHub Pages，網址 https://lauralaiii.github.io/Calorie/ （main 分支、根目錄）
- 登入：Firebase Authentication（Google 登入），Firebase 專案 ID：`calorie-50e50`
- 資料：Firestore，路徑 `data/users/{uid}/...`，每人只能讀寫自己的
- 已拿掉需要 Claude 的功能（拍照估算熱量、Claude 估算營養），只是用 CSS 隱藏

## 新增／移除家人 Email（最常見的要求）
名單在兩個地方，必須一致：
1. `config.js` 的 `FAMILY_EMAILS`（這個 repo，Claude 可以直接改並 push 到 main）
2. Firebase 主控台的 Firestore 規則：Claude 無法登入 Firebase，
   要把更新後的 `firestore.rules` 全文給使用者，請她到
   Firebase → ☰ → 資料庫和儲存空間 → Firestore → 「規則」分頁，全部取代後按「發布」。
改完兩邊後，也同步更新本 repo 的 `firestore.rules` 檔案。

## 使用者
- 使用者是程式新手，請用繁體中文、一步一步說明，多用手機截圖確認。

## 從原版同步到家庭版（使用者說「熱量計算器有更新，更新到家庭版」）
1. 用 artifact 工具 read_file（paths:["index.html"]）下載原版「專屬熱量計算器」（slug 8a028c44-3c0e-4b3a-9e6d-9b2cba17913a），**只讀不改**
2. 完整原版複製到 lauralaiii/my-apps 的 `calorie/index.html`
3. 家庭版：`python3 tools/build.py <原版.html> index.html tools/fam.js`
   - 換掉 Claude 儲存→Firebase、加登入畫面、隱藏 AI 功能、加入自動更新（FAMV＝內容雜湊，自動產生）
   - build.py 的 rep() 找不到字串會報錯：代表原版改了那段，要調整 build.py
4. 測試後 commit + push 到 main

## 自動更新
index.html 結尾有一段檢查：打開或切回 app 時抓網站上的 index.html，若 `var FAMV='…'` 不同就重新載入（資料還在上傳時會等）。FAMV 由 build.py 自動產生，不用手動改。
