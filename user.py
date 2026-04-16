import datetime
class User:
    def __init__(self,name,book,date):
        self.name = name
        self.book = book
        self.date = date
u1 = User("Nia","Harry Potter",datetime.date(2021,9,8))
print(f"name of the person who borrowed the book : {u1.name}")
print(f"book : {u1.book}")
print(f"date : {u1.date}")
