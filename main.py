from api_call import getPrice
from API.telegram_api import TELEGRAM_BOT_TOKEN,TELEGRAM_CHAT_ID
from message import send_message


prices=getPrice()
converted = tuple(round(float(x), 2) for x in prices)
message = (f"Aselsan = {converted[0]}\nTHY = {converted[1]}\nTÜPRAŞ = {converted[2]}\nKARDEMİR = {converted[3]}")  

send_message(message,TELEGRAM_CHAT_ID,TELEGRAM_BOT_TOKEN)