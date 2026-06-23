import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask

# تشغيل سيرفر ويب وهمي للخطة المجانية
app = Flask('')

@app.route('/')
def home():
    return "Bot is running!"

# ضع التوكن الخاص بك هنا
BOT_TOKEN = 'ضع_التوكن_هنا'
bot = telebot.TeleBot(8469209699:AAEOjl9ORYclAkKrYP-PZl6tnHceN4Ssses)

MY_LONG_TEXT = """
احتاج مديرين من المنزل
I need a managers from home 

لا تحتاج الي المال للبدأ، لا تحتاج إلى الخبرة، لا توجد شروط، لا نطلب ايداع ابداً بل نحن من نرسل لك يوميا.

تحتاج فقط هاتف اندرويد او ايفون و انترنت سريع📶
 و قليل🤏🏼 من الاجتهاد و كثير من أصدقائك😂✅ لنربح من خلالهم الأموال 😉  و لو ما عندك اصدقائك تقدر تربح بنفسك😚

 ندفع لك بعد كل مهمه  مقابل تثبيت تطبيقات معروفه و مشهورة من علي Google play و ندفع لك علي كل تطبيق تثبته و تستخدمه ، و كل يوم نحتاج تطبيقات مختلفه و لو ليك اصدقاء كثير يعني ممكن تستلم من 30$ الي 120$ يوميا عن كل تطبيق🤫 لا تستعجب او تتهمني بأي شيء قبل الانضمام الي الجروب بنفسك و مشاهدة العملاء الكرام و اثباتاتهم لأني ايضا كما أُفيدك انا استفيد من ورائك و من معارفك لان بعض التطبيقات لا يمكنك عمل حسابين عليها في نفس الهاتف ممكن تأخذ حظر من المنصه لهذا السبب احتاج الي تعيين مديرين من جميع الدول للعمل معي برواتب يوميه مجزيه 😍🌹 



((((((( لا تضيف صديقك الي المجموعه انا اريد مديرين فقط و لا اريده ان يعرف راتبك🤌🏼👈🏼انا اتواصل معك و اشرح لك المهمه المطلوبه اليوم و انت تتواصل مع صديقك و تشرح له المهمه كما شرحت لك لكي ينفذها و بعد كل تطبيق ارسل لك راتبك علي Binance او Insta pay او Axis و بعدها ترسل لصديقك المبلغ اللي انت تحدده و تحتفظ بالباقي ثم نبدأ في التطبيق التالي و هكذا الي الانتهاء من عمل اليوم))))))





I want an online manager work from home  
I need home-based managers No money needed to start, no experience required, no conditions, no deposit required, we send you money daily. All you need is an Android or iPhone and a fast internet connection. And a little bit of effort and lots of friends to help us earn money together. If you don't have friends, you can still earn on your own. We pay you after each task for popular and well-known apps from Google Play. We also pay you for each app you install and use. You'll need different apps every day, and if you have many friends, you could earn between $30 and $120 daily. Test each app. If you don't like or care about anything before joining the group, please check out our valued clients and their testimonials. Just as you benefit, I also benefit from you and your network.
 Because some apps don't allow you to have two accounts on the same phone, and you might get banned from the platform, I need to hire managers from all countries to work with me with generous daily salaries. 😍🌹 ((((((( Don't add your friend to the group. I only want managers, and I don't want them to know your salary. 🤌🏼👈🏼 I'll contact you and explain the task required for the day, and you'll contact your friend and explain the task to them as I explained it to you so they can complete it. After each app, I'll send you your salary via Binance, Instapay, or Axis. Then you'll send your friend the amount you specify and keep the rest. Then we'll start the next app, and so on until we finish the day's work.))))))
"""

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = InlineKeyboardMarkup()
    button = InlineKeyboardButton(text="اضغط لقراءة النص الكامل 📖", callback_data="show_text")
    markup.add(button)
    bot.send_message(message.chat.id, "أهلاً بك! اضغط على الزر أدناه لإظهار النص:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "show_text")
def callback_query(call):
    bot.send_message(call.message.chat.id, MY_LONG_TEXT)
    bot.answer_callback_query(call.id)

# تشغيل البوت والسيرفر معاً
if __name__ == "__main__":
    import threading
    threading.Thread(target=lambda: bot.infinity_polling(timeout=10, long_polling_timeout=5)).start()
    port = int(os.environ.get("PORT", 80).split(',')[0])
    app.run(host='0.0.0.0', port=port)
    bot.send_message(message.chat.id, "أهلاً بك! اضغط على الزر أدناه لإظهار النص:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "show_text")
def callback_query(call):
    bot.send_message(call.message.chat.id, MY_LONG_TEXT)
    bot.answer_callback_query(call.id)

print("البوت جاهز ويعمل الآن بنجاح!")
bot.infinity_polling()
