# 自動降雨偵測與 Telegram 帶傘通知

## 專案目的
透過 Open-Meteo API 取得台北今日最高降雨機率，使用 Python 判斷是否超過門檻，符合條件時透過 Telegram Bot 傳送帶傘通知，並利用 GitHub Actions 每天定時執行，不必保持個人電腦開機。

## 功能與設定

| 項目 | 設定 |
|---|---|
| 查詢地點 | 台北（25.0330, 121.5654） |
| 時區 | Asia/Taipei |
| 降雨資料 | precipitation_probability_max |
| 通知門檻 | 超過 60%（不含 60%） |
| 執行時間 | 每天台灣時間早上 07:00 |
| 憑證管理 | GitHub Actions Secrets |

題目標題為 70%，第 2 點為 60%；此版依第 2 點設定為 60%。若老師確認應使用 70%，請在 weather.py 中將 RAIN_THRESHOLD 改為 70。

## 檔案結構

```text
weather_telegram/
├── weather.py
├── README.md
├── .gitignore
└── .github/
    └── workflows/
        └── weather.yml
```

Python 使用內建標準函式庫，因此不需要另外安裝套件。

## GitHub 部署步驟

1. 解壓縮 ZIP，建立 GitHub Repository，建議命名為 weather_telegram。
2. 將 weather.py、README.md、.gitignore 與 .github 資料夾上傳至 repository 的根目錄（不是再包一層 weather_telegram 資料夾）。
3. 確認 GitHub 上的 workflow 檔案路徑為 .github/workflows/weather.yml。如果上傳時沒有包含隱藏資料夾，請用 Add file → Create new file，輸入此完整路徑，再貼上 ZIP 中 weather.yml 的內容並 Commit changes。
4. 在 Repository 點選 Settings → Secrets and variables → Actions → New repository secret。
5. 分別建立下列 Secrets，使用自己已有的 Bot Token 與 Chat ID：

| Name | Secret |
|---|---|
| TELEGRAM_TOKEN | 自己的 Telegram Bot Token |
| TELEGRAM_CHAT_ID | 自己的 Telegram Chat ID |

請直接在 GitHub 私下輸入秘密值；不要將其貼至聊天、程式碼、README 或截圖。Python 透過 os.getenv() 讀取環境變數；Workflow 則以 GitHub Secrets 提供環境變數。

6. 確認已在自己 Bot 的聊天室開始對話。
7. 回到 Actions → Daily Weather Notification → Run workflow，手動測試。點選該次執行紀錄查看結果。

## 程式流程

GitHub Actions 定時啟動 → Python 呼叫 Open-Meteo → 取得今日最高降雨機率 → 判斷是否大於門檻 → 符合時才發 Telegram 通知。

## 結果範例（示意，不是實際天氣）

當今日最高降雨機率為 85%：

```text
☔ 帶傘提醒
日期：2026-12-19
地點：台北
今日最高降雨機率：85%
記得帶傘喔！
```

當今日最高降雨機率為 60% 或更低：只在 GitHub Actions 顯示執行結果，不發送通知。手動執行成功但未收到訊息時，先檢查當日機率是否達門檻。

GitHub 排程可能略有延遲。公開 repository 若 60 天沒有活動，排程可能自動停用。

## 官方參考資料

- [Open-Meteo API](https://open-meteo.com/en/docs)
- [Telegram Bot API](https://core.telegram.org/bots/api#sendmessage)
- [GitHub Actions 工作流程語法](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [GitHub Actions Secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)
