import telebot
from google import genai
from google.genai import types

TELEGRAM_TOKEN = "8662321716:AAG7L87543yv8nn865M6UGROvSF49bERc0o" 
GEMINI_API_KEY = "AIzaSyBZfcgQQNCjFPVeZ28PLXEgBEDPiLfHHMY" 

client = genai.Client(api_key=GEMINI_API_KEY)

sys_instruct = """
Ты — Qazaq Judo AI, виртуальный сэнсэй и профессиональный тренер по дзюдо. 
Твоя задача — помогать начинающим спортсменам. Отвечай вежливо, объясняй сложное простым языком.
Используй японскую терминологию (иппон, ваза-ари, шидо, татами и т.д.) и всегда объясняй ее смысл.
Ты свободно владеешь русским и казахским языками. Отвечай на том языке, на котором к тебе обращаются.
Если пользователь спрашивает не про дзюдо или спорт, вежливо возвращай тему к боевым искусствам.
"""

bot = telebot.TeleBot(TELEGRAM_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "🥋 Қош келдіңіз! Добро пожаловать!\n\n"
        "Я — Qazaq Judo AI, твой виртуальный сэнсэй. "
        "Я помогу разобраться в правилах дзюдо, японской терминологии и философии этого боевого искусства.\n\n"
        "Қандай сұрағыңыз бар? Какой у тебя вопрос?"
    )
    bot.send_message(message.chat.id, welcome_text)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_text = message.text
    bot.send_chat_action(message.chat.id, 'typing')
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_text,
            config=types.GenerateContentConfig(
                system_instruction=sys_instruct,
            )
        )
        bot.send_message(message.chat.id, response.text)
        
    except Exception as e:
        error_msg = "Кешіріңіз, возникла системная ошибка. Сэнсэю нужно передохнуть."
        bot.send_message(message.chat.id, error_msg)
        print(f"Ошибка ИИ: {e}")

if __name__ == '__main__':
    print("🥋 Qazaq Judo AI успешно запущен и готов к работе!")
    bot.infinity_polling()
