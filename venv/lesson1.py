import telebot
from telebot import types

bot = telebot.TeleBot('8556630895:AAG5NUfPh47qs5ONmIj_EHxTNpcsel4prPM')



@bot.message_handler(commands=['start'])
def start(message):
    t = f'Саламатсызбы {message.from_user.first_name}!'
    bot.send_message(message.chat.id, t)


compliment = [
                'Бетиндин жармы кана!'
                'сен жакшы сын'
                'cен суротко жаман тушотекенсин'
                'кебетен кантет']



@bot.message_handler(commands=['start'])
def start(massage):
    t = f'саламатсызбы {massage.from_user.fist_name}!'
    bot.send_message(massage.chat.id, t)


@bot.message_handler(content_types=['text'])
def set_user(message):
    if message.text == 'Hi':
        bot.send_message(message.chat.id, 'кандайсын алтышка')
    elif message.text == 'Pic':
        bot.send_photo(message.chat.id, open('media/img/animated_logo.webp', 'rb'))
    else:
        bot.send_message(message.chat.id, 'Мен сизди тушунбой атам')

@bot.message_handler(content_types=['photo'])
def handler_photo(massage):
    bot.send_message(chat.id, 'ИИ капатан кантет')








@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('Поздроватся')
    btn2 = types.KeyboardButton('Задать вапрос')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, text="Выберите кропки наже!", reply_markup=markup)

@bot.message_handler(content_types=['text'])
def func(massage):
    if (massage.text == "Паздроватся"):
        bot.send_message(massage.chat.id, text=f'привет...{massage.from_user.firt_name
        }Я помошник ментора')


    elif (message.text == "Задать вапрос"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bth1 = types.KeyboardButton(" Кто мой создатель")
        bth2 = types.KeyboardButton(" Что я могу?")
        bth3 = types.KeyboardButton("Вернутся в главную меню")
        markup.add(bth1, bth2, bth3)
        bot.send_message(message.chat.id, text="Выбери вопрос", reply_markup=markup)

    elif (message.text == "Вернуться в главное меню!"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("Поздороваться")
        btn2 = types.KeyboardButton("Задать вопрос?")
        markup.add(btn1, btn2)
        bot.send_message(message.chat.id, text="Вы вернулись в главное меню!", reply_markup=markup)

bot.polling(none_stop=True)








