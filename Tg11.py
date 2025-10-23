b1 = input("Здраствуйте нажмите на кнопку F")
def validate_b1(b2):
    if "1" in b2:
        b1(b2)
    else:
        print("не правильно нажали букву нажмите F ")

    return validator

def valiator(b2):
    if "2" in b2:
        b2(b2)
    else:
        print("не правильно нажали букву нажмите F ")

import webbrowser

def validator(func):
    def wrapper(url):
        if "." in url:
            func(url)
        else:
            print("привет ошибка")

        if "." in url:
            func(url)
        else:
            print("ошибка www.")

    return wrapper

@validator
def open_url(url):
    webbrowser.open(url)

print("добро пожаловать! 😍", end="спасибо что выбрали нас!✋", flush=True)
open_url("https://www.youtube.com/")
open_url("https://i.pinimg.com/736x/9b/7e/99/9b7e99685741d3da9ed7a47330bd11b7.jpg")
open_url("https://discord.com/channels/1196378418669961299/1206282104737112164")
open_url("https://www.deepseek.com/en?__cf_chl_tk=c2ues9UrKhP2TmTHqpAd8Yid647azIluKVR0qtkG5fA-1745037090-1.0.1.1-u7FuWVGMml1PB6o2k1uW.otWiRDgV06UxH8gWY1MrXA")




















