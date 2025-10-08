# Uygun API çağrıları yapılacak ve databaseye yazılacak.
from API.yapikredi_api import (YK_ENDPOİNT,YAPIKREDİ_URL_API)
from API.tefas_api import(RAPIDAPI_KEY)
from API.telegram_api import(TELEGRAM_BOT_TOKEN,TELEGRAM_CHAT_ID)
import yfinance as yf


# TEFAS API

# YAHOO API


def getPrice():
    # ASELSAN
    def aselsanprice():
        aselsan = yf.Tickers('ASELS.IS')
        aselsan_info = aselsan.history(period="1d",interval="1m")
        aselsan_last_price = aselsan_info["Close"].iloc[-1]
        return(aselsan_last_price)

    # THY
    def thyprice():
        thy = yf.Tickers('THYAO.IS')
        thy_info = thy.history(period="1d",interval="1m")
        thy_last_price = thy_info["Close"].iloc[-1]
        return(thy_last_price)

    # TUPRAS
    def tuprasprice():
        tupras = yf.Tickers('TUPRS.IS')
        tupras_info = tupras.history(period="1d",interval="1m")
        tupras_last_price = tupras_info["Close"].iloc[-1]
        return(tupras_last_price)

    # KARDEMİR
    def kardemirprice():
        kardemir = yf.Tickers('KRDMD.IS')
        kardemir_info = kardemir.history(period="1d",interval="1m")
        kardemir_last_price = kardemir_info["Close"].iloc[-1]
        return(kardemir_last_price)
    return(aselsanprice(),thyprice(),tuprasprice(),kardemirprice())