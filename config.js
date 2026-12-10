// Firebase 網頁設定（可公開，不是密碼）。
// 到 Firebase 主控台 → 專案設定 → 一般 → 你的應用程式 → SDK 設定，把 firebaseConfig 的值貼在這裡。
export const firebaseConfig = {
  apiKey: "請填入",
  authDomain: "",
  projectId: "",
  storageBucket: "",
  messagingSenderId: "",
  appId: ""
};

// 可以查看所有學員進度的管理者 Email（也要寫進 firestore.rules）。
export const ADMIN_EMAILS = ["cpb.yuyu@gmail.com"];
