# 毎日ニュース日本語

每天一篇日本新聞（簡單日文改寫＋原文連結）與 5 個 N4–N5 單字，附讀音、日文朗讀、測驗與簽到月曆。

- 網站：https://cpbyu.github.io/japanese-daily/
- 講義資料：`data/lessons/YYYY-MM-DD.json`（新聞）、`data/vocab/YYYY-MM-DD.json`（單字）
- 新增或修改講義後執行 `python3 scripts/build_index.py`，會檢查格式並更新 `data/index.json`
- 登入與簽到：Firebase（Google 登入＋Firestore），設定在 `config.js`，資料庫規則在 `firestore.rules`（每個人只能讀寫自己的紀錄，不存名稱，沒有管理者權限）

新聞摘要皆以簡單日文自行改寫，並附原文連結；原文版權屬各媒體所有。
