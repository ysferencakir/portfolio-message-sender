# databaseden veriler çekilecek mesaj formatlanacak ve gönderilecek
import telegram
import asyncio
from API.telegram_api import TELEGRAM_BOT_TOKEN,TELEGRAM_CHAT_ID
from api_call import getPrice


chat_id = TELEGRAM_CHAT_ID
token = TELEGRAM_BOT_TOKEN 

async def send(msg,chat_id,token):
    bot = telegram.Bot(token=token)
    await bot.sendMessage(chat_id=chat_id, text=msg)
    

def send_message(message, chat_id, bot_token):
    asyncio.run(send(message, chat_id, bot_token))