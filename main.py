#Write a program to create two classes for two different countries that consist of three methods to display the following information of respective country - capital, language and type of country. Then, use Polymorphism to create a common interface for both classes.

class Africa:
    def capital(self):
        print("The capital of Africa is Addis Ababa.")

    def language(self):
        print("The language spoken in Africa is Swahili.")

    def type(self):
        print("Africa is a developing contry.")

class New_York:
    def capital(self):
        print("The capital of New York is USA.")

    def language(self):
        print("The language spoken in New York is English.")

    def type(self):
        print("New York is a nice contry.")

obj1=Africa()
obj2=New_York()

for country in(obj1,obj2):
     country.capital()
     country.language()
     country.type()