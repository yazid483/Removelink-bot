import os
import telebot

TOKEN = os.getenv("8564049906:AAF4kVmW0ME5wrLAl4XwRU_PcmhZCU3nJ5I")
ADMIN_ID = int(os.getenv("7337091751"))

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

def has_link_or_tag(text):
    if not text:
        return False
    keywords = ["http://", "https://", "t.me/", "@"]
    return any(k in text for k in keywords)

@bot.channel_post_handler(content_types=["text"])
def monitor_channel(post):
    chat_id = post.chat.id

    # إلا ما كانش فيه رابط ولا @
    if not has_link_or_tag(post.text):
        return

    try:
        # مسح الرسالة
        bot.delete_message(chat_id, post.message_id)

        # نجيبو جميع الأدمنية
        admins = bot.get_chat_administrators(chat_id)

        for admin in admins:
            if admin.user and admin.status == "administrator":
                # تنحية الأدمنية
                bot.promote_chat_member(
                    chat_id=chat_id,
                    user_id=admin.user.id,
                    can_change_info=False,
                    can_post_messages=False,
                    can_edit_messages=False,
                    can_delete_messages=False,
                    can_invite_users=False,
                    can_restrict_members=False,
                    can_pin_messages=False,
                    can_promote_members=False
                )

                # تنبيه ليك فـ الخاص
                bot.send_message(
                    ADMIN_ID,
                    f"🚫 تم حذف رسالة فيها رابط وتنحية أدمن فـ {post.chat.title}"
                )

    except Exception as e:
        print(e)

print("Bot is running...")
bot.infinity_polling()
