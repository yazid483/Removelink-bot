import telebot
from telebot.types import Message

TOKEN = "8564049906:AAF4kVmW0ME5wrLAl4XwRU_PcmhZCU3nJ5I"
ADMIN_ID = 7337091751  # ID ديالك نتا فقط

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

def has_link_or_tag(text):
    if not text:
        return False
    keywords = ["http://", "https://", "t.me/", "@"]
    return any(k in text for k in keywords)

@bot.message_handler(content_types=["text"])
def monitor_admins(message: Message):
    chat_id = message.chat.id
    user_id = message.from_user.id

    try:
        member = bot.get_chat_member(chat_id, user_id)

        # غير الأدمنية (ماشي creator)
        if member.status == "administrator":
            if has_link_or_tag(message.text):
                # 1️⃣ مسح الرسالة
                bot.delete_message(chat_id, message.message_id)

                # 2️⃣ تنحية الأدمنية
                bot.promote_chat_member(
                    chat_id=chat_id,
                    user_id=user_id,
                    can_change_info=False,
                    can_post_messages=False,
                    can_edit_messages=False,
                    can_delete_messages=False,
                    can_invite_users=False,
                    can_restrict_members=False,
                    can_pin_messages=False,
                    can_promote_members=False
                )

                # 3️⃣ تنبيه
                bot.send_message(
                    chat_id,
                    "🚫 تم حذف الرسالة وتنحّات الأدمنية بسبب رابط أو @tag"
                )

                # 4️⃣ تنبيه ليك فـ الخاص
                bot.send_message(
                    ADMIN_ID,
                    f"⚠️ أدمن تنحات ليه الصلاحية فـ {message.chat.title}"
                )

    except Exception as e:
        print(e)

print("Bot is running...")
bot.infinity_polling()
