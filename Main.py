import telebot
import time

BOT_TOKEN = "8616798452:AAHgnQ70CxIuQUa6RSkYqse6kpSITw4h13Q"
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(content_types=['new_chat_members'])
def welcome_flow(message):
    for new_user in message.new_chat_members:
        name = new_user.first_name
        chat_id = message.chat.id
        
        # 1-xabar: Assalomu alaykum
        bot.send_message(chat_id, f"Assalomu alaykum, {name}! Grand Faberlic jamoamizga xush kelibsiz! 🌸")
        time.sleep(2)  # 2 soniya kutish
        
        # 2-xabar: Faberlic_shop haqida
        bot.send_message(chat_id, "Faberlic_shop - bu go‘zallik va sifat olami!!!")
        time.sleep(2)
        
        # 3-xabar: Aksiyalar va murojaat
        bot.send_message(chat_id, "Hozirgi kunda bizda juda ajoyib aksiyalar ketmoqda! Ular haqida batafsil ma’lumot olish uchun guruh adminiga yoki @faberlic_guzal25 ga murojaat qilishingiz mumkin!!!")
        time.sleep(2)
        
        # 4-xabar: Qiziqishlar haqida so'rash
        bot.send_message(chat_id, "Sizni aynan qaysi mahsulotlar qiziqtiradi? Yoki Faberlic biznesi haqida bilishni istaysizmi? Bemalol yozib qoldiring, biz yordam beramiz!")

print("Bot onamning guruhida ketma-ket xabar yuborish rejimida faol...")
bot.polling(none_stop=True)
