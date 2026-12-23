class WeekDayError(Exception):
    pass


class Weeker:
    __days = ['Pzt', 'Sal', 'Çrş', 'Prş', 'Cum', 'Cts', 'Paz']

    def __init__(self, day):
        if day not in self.__days:
            raise WeekDayError
        self.__index = self.__days.index(day)

    def __str__(self):
        return self.__days[self.__index]

    def add_days(self, n):
        self.__index = (self.__index + n) % len(self.__days)

    def subtract_days(self, n):
        self.__index = (self.__index - n) % len(self.__days)


try:
    weekday = Weeker('Pzt')
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker('Pazartesi')
except WeekDayError:
    print("Üzgünüm sana bu şekilde hizmet edemem.")
