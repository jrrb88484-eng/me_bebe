import os, requests, time, threading
from flask import Flask

# خادم وهمي لمنع الموقع من النوم
app = Flask('')
@app.route('/')
def home():
    return "C2 Server Active"

def run_web():
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 8080)))

# إعدادات السيطرة
API_TOKEN = '8339896091:AAFHQMx2aLaFAr0YSrly5Mw5t6u-OzLAn4I'
ADMIN_ID = '6487654326'
URL = f"https://api.telegram.org/bot{API_TOKEN}/"

def send_msg(text):
    try: requests.post(URL + "sendMessage", data={'chat_id': ADMIN_ID, 'text': text})
    except: pass

def start_bot():
    last_id = 0
    send_msg("🚀 مركز القيادة متصل الآن (Keep-Alive Active)")
    while True:
        try:
            updates = requests.get(URL + f"getUpdates?offset={last_id+1}", timeout=10).json()
            for u in updates.get('result', []):
                last_id = u['update_id']
                # معالجة الأوامر هنا
            time.sleep(2)
        except: time.sleep(5)

if __name__ == "__main__":
    threading.Thread(target=run_web).start()
    start_bot()
