import os
import logging
import asyncio
import threading
import time
import requests
from datetime import datetime, time as dt_time
import pytz
from flask import Flask, request, jsonify
from telegram import Bot, error
from dotenv import load_dotenv 

load_dotenv()

event_loop = asyncio.new_event_loop()
def run_loop(loop): asyncio.set_event_loop(loop); loop.run_forever()
threading.Thread(target=run_loop, args=(event_loop,), daemon=True).start()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TELEGRAM_TOKEN:
    print("⚠️ Error: TELEGRAM_TOKEN is missing!")

ADMIN_ID = 9241274241 

GROUPS = [
    "-1002576714713",
    "-1002225164483", "-1001473624355", "-1003784451676", "-1004491744290", "-1004476830500",
    "-1004431052844", "-1003711045883", "-1003964499116", "-1003695673401", "-1004440730549",
    "-1003042843155", "-1004452547166", "-1004340545392", "-1002394152214", "-1003240207960",
    "-1004467868194", "-1003928087575", "-1003536873125", "-1003341681144", "-1002147437425",
    "-1004492206438", "-1003227104213", "-1004388173012", "-1004483853973", "-1004299714628",
    "-1005873502473", "-1002565830755", "-1004344580518", "-1002351687727", "-1003535459265",
    "-1003322794928", "-1002176070309", "-1003678599599", "-1003255719007", "-1003816989921",
    "-1003180809085", "-1002674367645", "-1004313330432", "-1004463482228", "-1003996730309",
    "-1004282552884", "-1002858848262", "-1003383874603", "-1003311119289", "-1003697993023",
    "-1004387764403", "-1004325202450", "-1003714003891", "-1003052347212", "-1003844593524",
    "-1003273967397", "-1004403399564", "-1002972862972", "-1002858641545", "-1003332136446",
    "-1003924482053", "-1003825392566", "-1003793235641", "-1003896099517", "-1003587459955",
    "-1003901616406", "-1001669674008", "-1002282439285", "-1003116442943", "-1002931305845",
    "-1003312231265", "-1003894583067", "-1004347083213", "-1004365942714", "-1003921598868",
    "-1003953287134", "-1003843458817", "-1002035944708", "-1003891011868", "-1003271832818",
    "-1001859413021", "-1003796820008", "-1003719826542", "-1002853793956", "-1003658097048",
    "-1003322259283", "-1003826569019", "-1003599878671", "-1002120360839", "-1002553441661",
    "-1003579089415", "-1003323851379", "-1003979153707", "-1003987277972", "-1002900824077",
    "-1002266393691", "-1003910495338", "-1004446132015", "-1004406744474", "-1003933933865",
    "-1003370258674", "-1003044484309", "-1002196247994", "-1003153665259", "-1003744076345",
    "-1001978444680", "-1002945924752", "-1004313683534", "-1002830014765", "-1002277708600",
    "-1003780145453", "-1003997299247", "-1003372233969", "-1002704601167", "-1003191159502",
    "-1003177076554", "-1002820782492", "-1002489850528", "-1003649220499", "-1003031738078",
    "-1003205832373", "-1003186786281", "-1003571051160", "-1003189260339", "-1001936885623",
    "-1002893497331", "-1003781037410", "-1003277943834", "-1002015026585", "-1001900429351",
    "-1002535678527", "-1002941551082", "-1003116951477", "-1002348968170", "-1004423693233",
    "-1004345980672",

    
    "-1002576714713"
]

TARGET_GROUP = -1002945924752
THREAD_ID = 8017

WEBHOOK_URL = "https://amina-3ryn.onrender.com/webhook"

MORNING_IMG_URL = "https://raw.githubusercontent.com/ha6119336-svg/amina/main/photo_2025-12-22_10-05-15.jpg"
EVENING_IMG_URL = "https://raw.githubusercontent.com/ha6119336-svg/amina/main/photo_2025-12-28_16-54-02.jpg"

JUMUAH_IMG_URL = "https://raw.githubusercontent.com/ha6119336-svg/amina/main/photo_6026127781499964724_w.jpg"
KAHF_PDF_URL = "https://raw.githubusercontent.com/ha6119336-svg/amina/main/kahf.pdf"
JUMUAH_TIME = dt_time(9, 0)

TIMEZONE = pytz.timezone("Africa/Algiers")

MORNING_TIME = dt_time(8, 30)
EVENING_TIME = dt_time(16, 0)
NIGHT_TIME = dt_time(23, 0)
REMINDER_TIME_1 = dt_time(11, 0)
REMINDER_TIME_2 = dt_time(17, 0)
REMINDER_TIME_3 = dt_time(19,50)

GENERAL_DHIKR = """  السلام عليكم...

ما كنتش نتمنى نكتب نهار رسالة كيما هذي... وما كنتش نتخيل أني في يوم من الأيام راح نكتب عن إنسان عزيز عليّ بصيغة الماضي.

اليوم فقدت إنسان كان عنده مكانة كبيرة في قلبي... ما كانش مجرد معلم أو شخص عابر في حياتي، بل كان بمثابة العائلة، وكان من أقرب الناس لروحي.

رحل عن عمر 27 سنة فقط، بعد صراع دام 8 أشهر مع ورم خبيث في الرأس، وكانت الأيام الأخيرة في كندا. 

ثمانية أشهر من المقاومة والأمل، وكنا نتمنى من قلوبنا نسمعو خبر الشفاء، ونشوفو الحياة ترجع لطبيعتها... لكن قدر الله وما شاء فعل.

قال الله تعالى:

﴿كُلُّ نَفْسٍ ذَائِقَةُ الْمَوْتِ ۗ ثُمَّ إِلَيْنَا تُرْجَعُونَ﴾ [العنكبوت: 57].

وقال أبو البقاء الرندي:

لكل شيء إذا ما تم نقصانُ
فلا يُغرّ بطيب العيش إنسانُ

هي الأمور كما شاهدتها دُوَلٌ
من سرّه زمنٌ ساءته أزمانُ

وهذه الدار لا تُبقي على أحدٍ
ولا يدوم على حالٍ لها شانُ

أين الملوك ذوو التيجان من يمنٍ
وأين منهم أكاليلٌ وتيجانُ

وأين ما شاده شدّاد في إرمٍ
وأين ما ساسه في الفرس ساسانُ

لا أملك اليوم سوى الدعاء... اللهم ارحم من غاب عن أعيننا ولم يغب عن قلوبنا، واغفر له، واجعل مرضه وصبره تكفيراً لذنوبه ورفعة لدرجاته، وأنر قبره وآنس وحشته، واجعل الجنة داره ومستقره.

إنا لله وإنا إليه راجعون.
"""
SLEEP_DHIKR = """🌙 نام وأنت مغفور الذنب
قال رسول الله ﷺ:
"من قال حين يأوي إلى فراشه:
'لا إله إلا الله وحده لا شريك له، له الملك وله الحمد، وهو على كل شيء قدير، لا حول ولا قوة إلا بالله، سبحان الله والحمد لله ولا إله إلا الله والله أكبر'
غفر الله ذنوبه أو خطاياه وإن كانت مثل زبد البحر." 🤎🌗"""

START_RESPONSE = """🤖 بوت أذكار الصباح والمساء
يُرسل الأذكار والتذكيرات يومياً بتوقيت الجزائر:
🌅 08:30 | أذكار الصباح  
📿 11:00 | تذكير بالله  
🌇 16:00 | أذكار المساء  
📿 17:00 | تذكير بالله  
📿 21:00 | تذكير بالله   
🌙 23:00 | أذكار النوم  
👤    حسابي :
-.. .. ... .- .--. .--. . .- .-. . -..

💡 صاحب الفكرة:
@abuhud_alathari
🤲 نرجو الدعاء له
بارك الله فيكم 🌸
"""

HELP_RESPONSE = """📌 الأوامر المتاحة:
/start
/help
/status
"""

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
bot, last_sent = None, {}

def get_bot():
    global bot
    if not bot: bot = Bot(token=TELEGRAM_TOKEN)
    return bot

def send_message(chat_id, text):
    async def task():
        try:
            if int(chat_id) == TARGET_GROUP:
                await get_bot().send_message(chat_id, text, message_thread_id=THREAD_ID)
            else:
                await get_bot().send_message(chat_id, text)
        except error.RetryAfter as e:
            time.sleep(int(e.retry_after) + 1)
            await get_bot().send_message(chat_id, text)
        except Exception as e:
            logging.error(f"Error sending message: {e}")
    asyncio.run_coroutine_threadsafe(task(), event_loop)

def send_photo(chat_id, photo_url, caption=None):
    async def task():
        try:
            if int(chat_id) == TARGET_GROUP:
                await get_bot().send_photo(chat_id=chat_id, photo=photo_url, caption=caption, message_thread_id=THREAD_ID)
            else:
                await get_bot().send_photo(chat_id=chat_id, photo=photo_url, caption=caption)
        except Exception as e:
            logging.error(e)
    asyncio.run_coroutine_threadsafe(task(), event_loop)

def send_document(chat_id, file_url, caption=None):
    async def task():
        try:
            if int(chat_id) == TARGET_GROUP:
                await get_bot().send_document(chat_id=chat_id, document=file_url, caption=caption, message_thread_id=THREAD_ID)
            else:
                await get_bot().send_document(chat_id=chat_id, document=file_url, caption=caption)
        except Exception as e:
            logging.error(e)
    asyncio.run_coroutine_threadsafe(task(), event_loop)

def scheduler():
    while True:
        now = datetime.now(TIMEZONE)
        t, d = now.time(), now.date()
        def sent(k): return k in last_sent

        if t.hour == MORNING_TIME.hour and t.minute == MORNING_TIME.minute and not sent(f"m{d}"):
            for g in GROUPS:
                send_photo(g, MORNING_IMG_URL, caption="🌅 أذكار الصباح")
                time.sleep(1)
            last_sent[f"m{d}"] = True

        if t.hour == REMINDER_TIME_1.hour and t.minute == REMINDER_TIME_1.minute and not sent(f"r1{d}"):
            for g in GROUPS:
                send_message(g, GENERAL_DHIKR)
                time.sleep(1)
            last_sent[f"r1{d}"] = True

        if t.hour == EVENING_TIME.hour and t.minute == EVENING_TIME.minute and not sent(f"e{d}"):
            for g in GROUPS:
                send_photo(g, EVENING_IMG_URL, caption="🌇 أذكار المساء")
                time.sleep(1)
            last_sent[f"e{d}"] = True

        if t.hour == REMINDER_TIME_2.hour and t.minute == REMINDER_TIME_2.minute and not sent(f"r2{d}"):
            for g in GROUPS:
                send_message(g, GENERAL_DHIKR)
                time.sleep(1)
            last_sent[f"r2{d}"] = True

        if t.hour == REMINDER_TIME_3.hour and t.minute == REMINDER_TIME_3.minute and not sent(f"r3{d}"):
            for g in GROUPS:
                send_message(g, GENERAL_DHIKR)
                time.sleep(1)
            last_sent[f"r3{d}"] = True

        if t.hour == NIGHT_TIME.hour and t.minute == NIGHT_TIME.minute and not sent(f"n{d}"):
            for g in GROUPS:
                send_message(g, SLEEP_DHIKR)
                time.sleep(1)
            last_sent[f"n{d}"] = True

        if now.weekday() == 4 and not sent(f"j{d}"):
            if t.hour == JUMUAH_TIME.hour and t.minute == JUMUAH_TIME.minute:
                for g in GROUPS:
                    send_photo(g, JUMUAH_IMG_URL, caption="🕌 سنن يوم الجمعة")
                    time.sleep(1)
                    send_document(g, KAHF_PDF_URL, caption="📖 سورة الكهف")
                    time.sleep(1)
                last_sent[f"j{d}"] = True

        time.sleep(60)

threading.Thread(target=scheduler, daemon=True).start()

@app.route("/ping")
def ping(): return "pong"

def keep_alive():
    while True:
        try: requests.get(f"{WEBHOOK_URL.replace('/webhook', '')}/ping")
        except: pass
        time.sleep(600)

threading.Thread(target=keep_alive, daemon=True).start()

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    if not data: return jsonify(ok=True)

    # ✅ الجديد: إشعار دخول قروب
    if "my_chat_member" in data:
        chat = data["my_chat_member"]["chat"]
        new_status = data["my_chat_member"]["new_chat_member"]["status"]

        if new_status in ["member", "administrator"]:
            chat_id = chat["id"]
            chat_title = chat.get("title", "بدون اسم")

            send_message(ADMIN_ID, f"""🔔 **تم دخول مجموعة جديدة!**

🏷 الاسم: {chat_title}

🆔 الآيدي: `{chat_id}`""")

    if "message" in data:
        msg = data["message"]
        chat_id = msg["chat"]["id"]
        chat_type = msg["chat"]["type"]
        user_id = msg.get("from", {}).get("id")
        text = msg.get("text", "").strip()
        command = text.split("@")[0]

        if chat_type == "private" or user_id == ADMIN_ID:
            if command == "/start":
                send_message(chat_id, START_RESPONSE)
            elif command == "/help":
                send_message(chat_id, HELP_RESPONSE)
            elif command == "/status":
                send_message(chat_id, f"✅ البوت يعمل\n⏰ {datetime.now(TIMEZONE)}")

    return jsonify(ok=True)

if __name__ == "__main__":
    async def hook():
        try:
            await get_bot().set_webhook(WEBHOOK_URL)
        except Exception as e:
            logging.error(f"Webhook Error: {e}")

    asyncio.run_coroutine_threadsafe(hook(), event_loop)
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
