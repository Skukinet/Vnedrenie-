import telebot
from telebot import types

token = "8476434216:AAE1Bnr5f3sMKDkKiqUaJcNRIZDpGXbdo9w"

bot = telebot.TeleBot(token)
img = r'img.png'
text1 = """         BuildGovMaster - ваша строительная компания\n
Профессиональная строительная компания с 15-летним опытом работы на рынке. Мы создаем пространства, которые меняют жизнь к лучшему.
В наших компетенциях - ремонт, строительство, дизайн. 



 При желании Вы можете посетить наш сайт: https://buildgovmaster.tilda.ws/main
        """
#bot.send_photo(message.chat.id, photo=open(img, 'rb'), caption=text, reply_markup = markup)
n = types.KeyboardButton("Назад")

markup_start = types.ReplyKeyboardMarkup(resize_keyboard=True)
button1 = types.KeyboardButton("Услуги нашей компании")
button2 = types.KeyboardButton("Быстрая помощь с проектами")

markup_start.add(button1)
markup_start.add(button2)


markup_1 = types.InlineKeyboardMarkup()
b1 = types.InlineKeyboardButton("Строительство", "https://buildgovmaster.tilda.ws/buildwip")
b2 = types.InlineKeyboardButton("Ремонт", "https://buildgovmaster.tilda.ws/buildwip")
b3 = types.InlineKeyboardButton("Дизайн", "https://buildgovmaster.tilda.ws/buildwip")
markup_1.add(b1)
markup_1.add(b2)
markup_1.add(b3)


count_list = {}

markup_2 = types.ReplyKeyboardMarkup(resize_keyboard=True)
b4 = types.KeyboardButton("Получить консультацию")
b5 = types.KeyboardButton("Калькулятор стоимости")
markup_2.add(b4)
markup_2.add(b5)
markup_2.add(n)


consultation = types.ReplyKeyboardMarkup(resize_keyboard=True)
build_b = types.KeyboardButton("Строительство")
remont_b = types.KeyboardButton("Ремонт")
dizane_b = types.KeyboardButton("Дизайн")
other_b = types.KeyboardButton("Другое")
otmena_b = types.KeyboardButton("Отмена")
consultation.add(build_b)
consultation.add(remont_b)
consultation.add(dizane_b)
consultation.add(other_b)
consultation.add(otmena_b)


raschet = types.ReplyKeyboardMarkup(resize_keyboard=True)
build_b = types.KeyboardButton("Расчет строительства")
remont_b = types.KeyboardButton("Расчет ремонта")
dizane_b = types.KeyboardButton("Расчет дизайна")
otmena_b = types.KeyboardButton("Отмена")
raschet.add(build_b)
raschet.add(remont_b)
raschet.add(dizane_b)
raschet.add(otmena_b)


kf_dif = types.ReplyKeyboardMarkup(resize_keyboard=True)
base = types.KeyboardButton("Базовый")
stand = types.KeyboardButton("Стандарт")
prem = types.KeyboardButton("Премиум")
kf_dif.add(base)
kf_dif.add(stand)
kf_dif.add(prem)
kf_dif.add(otmena_b)


kf_srok = types.ReplyKeyboardMarkup(resize_keyboard=True)
srochno = types.KeyboardButton("Срочно (до 1 мес.)")
obichno = types.KeyboardButton("Обычно (1-3 мес.)")
dolgo = types.KeyboardButton("Не торопимся (3+ мес.)")
kf_srok.add(srochno)
kf_srok.add(obichno)
kf_srok.add(dolgo)
kf_srok.add(otmena_b)



def podschet(id):
    c = 1
    for i in count_list[id]:
        c *= i
    return c

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_photo(message.chat.id, photo=open(img, 'rb'), caption=text1, reply_markup = markup_start)


@bot.message_handler(content_types=['text'])
def text(message):
    if message.text.lower() == "услуги нашей компании":
        bot.send_message(message.chat.id, "Выберите услугу на клавиатуре", reply_markup=markup_1)

    elif message.text.lower() == "быстрая помощь с проектами":
        bot.send_message(message.chat.id, "Выберите услугу на клавиатуре", reply_markup=markup_2)
    elif message.text.lower() == "получить консультацию":
        bot.send_message(message.chat.id, "Выберите тему консультации", reply_markup=consultation)
    elif message.text.lower() == "строительство":
        bot.send_message(message.chat.id, "Заявка принята!\nСкоро с вами свяжется наш специалист! Спасибо за ожидание!\nВыбранная услуга: строительство")
        
    elif message.text.lower() == "ремонт":
        bot.send_message(message.chat.id,"Заявка принята!\nСкоро с вами свяжется наш специалист! Спасибо за ожидание!\nВыбранная услуга: ремонт")
    elif message.text.lower() == "дизайн":
        bot.send_message(message.chat.id, "Заявка принята!\nСкоро с вами свяжется наш специалист! Спасибо за ожидание!\nВыбранная услуга: дизайн")
    elif message.text.lower() == "другое":
        bot.send_message(message.chat.id, "Заявка принята!\nСкоро с вами свяжется наш специалист! Спасибо за ожидание!\nВыбранная услуга: другое")
    elif message.text.lower() == "калькулятор стоимости":
        count_list[message.chat.id] = [0, 0, 0, 0]
        bot.send_message(message.chat.id, "Для расчета стоимости выберите тип услуги:", reply_markup=raschet)
        #шаг 1
    elif message.text.lower() == "расчет строительства":
        count_list[message.chat.id][0] = 18000
        bot.send_message(message.chat.id, "Введите площадь помещения в м² (только число):")
    elif message.text.lower() == "расчет ремонта":
        count_list[message.chat.id][0] = 2520
        bot.send_message(message.chat.id, "Введите площадь помещения в м² (только число):")
    elif message.text.lower() == "расчет дизайна":
        count_list[message.chat.id][0] = 864
        bot.send_message(message.chat.id, "Введите площадь помещения в м² (только число):")
    elif message.text.lower() == "отмена":
        bot.send_photo(message.chat.id, photo=open(img, 'rb'), caption=text1, reply_markup=markup_start)


    #шаг 2
    elif message.text.isdigit():
        count_list[message.chat.id][1] = int(message.text)
        bot.send_message(message.chat.id, "Выберите желаемый уровень сложности/отделки:", reply_markup=kf_dif)

    #шаг 4
    elif message.text.lower() == "базовый":
        count_list[message.chat.id][2] = 1
        bot.send_message(message.chat.id, "Укажите желаемые сроки выполнения проекта:", reply_markup=kf_srok)
    elif message.text.lower() == "стандарт":
        count_list[message.chat.id][2] = 1.25
        bot.send_message(message.chat.id, "Укажите желаемые сроки выполнения проекта:", reply_markup=kf_srok)
    elif message.text.lower() == "премиум":
        count_list[message.chat.id][2] = 1.875
        bot.send_message(message.chat.id, "Укажите желаемые сроки выполнения проекта:", reply_markup=kf_srok)


    #шаг 5
    elif message.text.lower() == "срочно (до 1 мес.)":
        count_list[message.chat.id][3] = 1.4
        bot.send_message(message.chat.id, f"Предварительная оценка стоимости вашего проекта: {int(podschet(message.chat.id))} рублей\nСтоимость на метр квадратный: {int(podschet(message.chat.id) / count_list[message.chat.id][1])} рублей")

    elif message.text.lower() == "обычно (1-3 мес.)":
        count_list[message.chat.id][3] = 1.1
        bot.send_message(message.chat.id,f"Предварительная оценка стоимости вашего проекта: {int(podschet(message.chat.id))} рублей\nСтоимость на метр квадратный: {int(podschet(message.chat.id) / count_list[message.chat.id][1])} рублей")

    elif message.text.lower() == "не торопимся (3+ мес.)":
        count_list[message.chat.id][3] = 1.0
        bot.send_message(message.chat.id,f"Предварительная оценка стоимости вашего проекта: {int(podschet(message.chat.id))} рублей\nСтоимость на метр квадратный: {int(podschet(message.chat.id) / count_list[message.chat.id][1])} рублей")







    elif message.text.lower() == "назад" or message.text.lower() == "отмена":
        bot.send_photo(message.chat.id, photo=open(img, 'rb'), caption=text1, reply_markup=markup_start)


    print(count_list)
    print(message.text.isdigit)
    print(type(1))








bot.polling()