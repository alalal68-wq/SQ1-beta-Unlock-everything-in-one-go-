#class bilding:
    #year1 = None
    #city1 = None

    #def __init__(self, year1, city1):
        #self.year1 = year1
        #self.city1 = city1

    #def get_info(self):
        #print("year1:", self.year1, ". city1:", self.city1)


#class sholl(bilding):
    #puplse = 1

    #def __init__(self, puplse, house, shop):
        #super(sholl, self).__init__(house, shop)
        #self.puplse = puplse
        #self.house = house
        #self.shop = shop

    #def get_info(self):
        #super().get_info()
        #print("puplse:", self.puplse)





#class house(bilding):
    #pass


#class shop (bilding):
    #pass

#sholl = sholl(100, 2007, 'Moscow')
#sholl.get_info()
#house = house(10, 'Moscow')
#shop = shop(500, 'Moscow')


import webbrowser

def validator(func):
    def wrapper(url):
        if "." in url:
            func(url)
        else:
            print("не верно переделывай")

        if "www." in url:
            func(url)
        else:
            print("ошибка www.")

    return wrapper

@validator
def open_url(url):
    webbrowser.open(url)


open_url("https://www.youtube.com/")
open_url("https://discord.com/channels/1196378418669961299/1206282104737112164")



































