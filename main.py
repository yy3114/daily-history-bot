import os
import google.generativeai as genai
import requests
from datetime import datetime

# 設定區（請確認你的 Token 與 Chat ID 是否正確）
TELEGRAM_TOKEN = "8404414657:AAHmBJGH00xo_EaEubqp9cTDAS55hBIJeGc"
CHAT_ID = "7098668543"
# API KEY 建議從 Railway 環境變數讀取，比較安全
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

def get_report():
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-1.5-flash') # 使用最新的 Flash 模型
    
    today = datetime.now().strftime("%m月%d日")
    prompt = f"你是歷史百科專家。請針對今天的日期（{today}）搜尋並整理全球各類事件。內容需包含：中華/印加文明、皇帝妃子將相、醫藥發明（如膀胱鏡）、顏料色彩、社會制度、服飾飲食、動物奇聞、明星AV女優八卦、重大建設、天價彩券、地球環境。每項摘要500字內，繁體中文。請在開頭加上「你好！這是今天的百科報告」。"
    
    response = model.generate_content(prompt)
    return response.text

def send_msg(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    # 分段傳送（避免訊息太長超過 Telegram 限制）
    if len(text) > 4000:
        for i in range(0, len(text), 4000):
            requests.post(url, json={"chat_id": CHAT_ID, "text": text[i:i+4000]})
    else:
        requests.post(url, json={"chat_id": CHAT_ID, "text": text})

if __name__ == "__main__":
    try:
        content = get_report()
        send_msg(content)
        print("發送成功！")
    except Exception as e:
        print(f"發生錯誤: {e}")

