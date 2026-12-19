"""每日降雨機率偵測與 Telegram 帶傘通知。"""
import json
import os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

LOCATION = "台北"
LATITUDE = 25.0330
LONGITUDE = 121.5654
RAIN_THRESHOLD = 60  # 題目第 2 點要求超過 60%；若老師指定 70%，修改此數值


def get_rain_probability():
    """向 Open-Meteo 查詢台灣時間今天的最高降雨機率。"""
    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "daily": "precipitation_probability_max",
        "timezone": "Asia/Taipei",
        "forecast_days": 1,
    }
    url = "https://api.open-meteo.com/v1/forecast?" + urlencode(params)
    with urlopen(url, timeout=30) as response:
        data = json.load(response)

    day = data["daily"]["time"][0]
    rain = data["daily"]["precipitation_probability_max"][0]
    if rain is None or not isinstance(rain, (int, float)) or not 0 <= rain <= 100:
        raise ValueError("無法取得有效的今日降雨機率。")
    return day, rain


def send_telegram(message):
    """從環境變數讀取憑證，不將實際 Token 或 ID 寫入程式碼。"""
    token = os.getenv("TELEGRAM_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        raise RuntimeError("請先在 GitHub Secrets 設定 Telegram 憑證。")

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = json.dumps({"chat_id": chat_id, "text": message}).encode("utf-8")
    try:
        request = Request(
            url, data=payload, headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(request, timeout=30) as response:
            result = json.load(response)
        if not result.get("ok"):
            raise RuntimeError("Telegram API 回報發送失敗。")
    except Exception:
        # 不輸出原始例外或網址，避免 Token 出現在執行紀錄中。
        raise RuntimeError("Telegram 通知失敗，請檢查 Bot 與 Secrets 設定。") from None


def main():
    day, rain = get_rain_probability()
    print(f"{day} {LOCATION}最高降雨機率：{rain}%")

    if rain > RAIN_THRESHOLD:
        message = (
            f"☔ 帶傘提醒\n"
            f"日期：{day}\n"
            f"地點：{LOCATION}\n"
            f"今日最高降雨機率：{rain}%\n"
            "記得帶傘喔！"
        )
        send_telegram(message)
        print("Telegram 通知成功。")
    else:
        print(f"降雨機率未超過 {RAIN_THRESHOLD}%，不發送通知。")


if __name__ == "__main__":
    main()
