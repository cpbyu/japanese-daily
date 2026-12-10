// Firebase 網頁設定（可公開，不是密碼）。
// 到 Firebase 主控台 → 專案設定 → 一般 → 你的應用程式 → SDK 設定，把 firebaseConfig 的值貼在這裡。
export const firebaseConfig = {
  apiKey: "AIzaSyCCrXTPMpA8XDa0y-chuQffikmMj17LAf8",
  authDomain: "japanese-daily-ec8bc.firebaseapp.com",
  projectId: "japanese-daily-ec8bc",
  storageBucket: "japanese-daily-ec8bc.firebasestorage.app",
  messagingSenderId: "182286059456",
  appId: "1:182286059456:web:d576209d4ec5e4fac7ea25"
};

// 可以查看所有學員進度的管理者 Email（也要寫進 firestore.rules）。
export const ADMIN_EMAILS = ["cpb.yuyu@gmail.com"];
