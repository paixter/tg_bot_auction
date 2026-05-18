import telebot
import config
from telebot import types

bot = telebot.TeleBot(config.TOKEN)
max_summ = 0
auction = False

@bot.message_handler(commands=['start'])
def welcome(message):

    bot.send_message(message.chat.id, 'Добро пожаловать на аукцион карты-пропуска лицея 32. Введите сумму (только число) для того, чтобы участвовать в аукционе')

@bot.message_handler(content_types=['text', 'post'])

def lalala(message):
    global max_summ
    global auction
    id_ = message.from_user.id
    username = message.from_user.username
    
    if message.chat.type == 'private':
        chat_id = '-1002364888406'
        
        if id_ == 5104111073 and message.text == 'open':
            auction = True
            
        if id_ == 5104111073 and message.text == 'close':
            auction = False
            
        try:
            summ = int(message.text)
            
            if summ > max_summ:
                max_summ = summ
                chat_id = '-1002364888406'
                name = message.from_user.first_name
                
                if auction:
                    bot.send_message(chat_id, name + ' поставил ' + str(summ) + ' руб.')
                    print(username)
                    
                else:
                    bot.send_message(message.chat.id, 'Аукцион ещё не начался')
            else:
                bot.send_message(message.chat.id, 'Нельзя поставить меньше другого пользователя/начальной ставки')
                
        except:
            bot.send_message(message.chat.id, 'Введи только число!')

bot.polling(none_stop=True)
