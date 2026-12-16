// ===== 家庭版設定（只需要改這個檔案）=====

// 1. 貼上 Firebase 專案設定（Firebase 主控台 → 專案設定 → 一般 → 你的應用程式 → SDK 設定）
window.FIREBASE_CONFIG = {
  apiKey: "AIzaSyDeKwlLDBexH4nRbBldwzJ5GGIW0G5cU_U",
  authDomain: "calorie-50e50.firebaseapp.com",
  projectId: "calorie-50e50",
  appId: "1:38100821878:web:bad785f1c75d76b9a83c57"
};

// 2. 可以登入的家人 Google 帳號（Email）
//    記得 firestore.rules 裡的名單也要一樣
window.FAMILY_EMAILS = [
  "c25052019@gmail.com",
  "lailun76@gmail.com"
];
