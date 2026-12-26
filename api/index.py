import os, requests
from flask import Flask, request

app = Flask(__name__)
TOKEN = os.environ["BOT_TOKEN"]
GEMINI = os.environ["GEMINI_KEY"]

def send(chat_id, text):
    requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                  json={"chat_id": chat_id, "text": text})

def ai_javob(savol):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI}"
    r = requests.post(url, json={"contents":[{"parts":[{"text": "Sen o'zbek tilida hazilkash AI botsan. Qisqa javob ber. Savol: " + savol}]}]})
    try:
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return "Xato bo'ldi, qayta urinib ko'ring"

@app.route("/", methods=["POST","GET"])
def home():
    if request.method == "POST":
        data = request.get_json()
        try:
            msg = data["message"]
            chat_id = msg["chat"]["id"]
            text = msg.get("text","")
            if text == "/start":
                send(chat_id, "Salom! Men AI botman 🤖 Savol bering!")
            else:
                send(chat_id, ai_javob(text))
        except: pass
    return "Bot ishlayapti!"