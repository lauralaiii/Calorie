# 專屬熱量計算器（家庭版）

## 👉 網址：https://lauralaiii.github.io/Calorie/
把這個網址傳給家人，用 Safari 或 Chrome 打開，用自己的 Google 帳號登入。

給家人使用的熱量計算器。用 Google 帳號登入，手機、電腦登入同一個帳號，紀錄會自動同步。

- 每個人只看得到自己的紀錄
- 只有 `config.js` 和 `firestore.rules` 名單裡的 Email 能登入
- 資料存在 Firebase，不在這個 repo 裡（這裡只有程式碼）
- 和 Claude 版相比，拿掉了「拍照估算熱量」和「讓 Claude 估算營養」

## 要改的檔案
| 檔案 | 用途 |
|---|---|
| `config.js` | Firebase 設定＋可登入的 Email 名單 |
| `firestore.rules` | 貼到 Firebase 主控台 → Firestore → 規則，名單要跟 config.js 一樣 |

## 新增家人
1. 在 `config.js` 的 `FAMILY_EMAILS` 加上 Email
2. 在 Firebase 主控台的 Firestore 規則名單也加上同一個 Email，按「發布」
