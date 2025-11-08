name=input("enter your name:")
lastname=input("enter your last name:")
age=int(input("your age:"))
from datetime import datetime
birth_year = datetime.now().year - age
print("dear",name,lastname,"today is",birth_year,"happy birthday") 