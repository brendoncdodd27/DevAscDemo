#!/bin/python3

class Person:
    def __init__(self, first_name: str, last_name: str, age: int, hair_color: str) -> None:
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.hair_color = hair_color
        self.big = False
        if (first_name == "Brendon") and (last_name == "Dodd"):
            self.big = True

    def say_hello(self) ->None:
        print(f"Hello, my name is {self.first_name} {self.last_name}.\n I am {self.age} years old and have {self.hair_color} hair.")

if __name__ == "__main__":
    big_dodd = Person("Brendon", "Dodd", 34, "black")
    big_dodd.say_hello()

