from abc import ABC, abstractmethod
from typing import Optional


class Pet(ABC):
    @abstractmethod
    def express(self) -> None:
        pass

    @abstractmethod
    def getName(self) -> str:
        pass

    @abstractmethod
    def getAge(self) -> int:
        pass

    @abstractmethod
    def getAgeInHumanYears(self) -> int:
        pass


class Animal(Pet):
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = age

    def getName(self) -> str:
        return self.__name

    def getAge(self) -> int:
        return self.__age

    def happyBirthday(self) -> None:
        self.__age += 1


class Parrot(Animal):
    def express(self) -> None:
        print(f'{self.getName()}: "Hello!"')
        print(r'''   \
   (o>
\\_//)
 \_/_)
  _|_''')

    def getAgeInHumanYears(self) -> int:
        return self.getAge() * 5


class Turtle(Animal):
    def express(self) -> None:
        print(r'''  _____     ____
 /      \  |  o |
|        |/ ___\|
|_________/
|_|_| |_|_|''')

    def getAgeInHumanYears(self) -> int:
        if self.getAge() <= 0:
            return 0
        return 15 + (self.getAge() - 1) * 2


class Person:
    def __init__(self, name: str, pet: Optional[Pet] = None):
        self.__name = name
        self.__pet = pet

    def setPet(self, pet: Optional[Pet]) -> None:
        self.__pet = pet

    def getPetInfo(self) -> None:
        print('-' * 20)
        if self.__pet is None:
            print(f'{self.__name} has no pet yet')
        else:
            print(f'Pet for {self.__name} is named {self.__pet.getName()}')
            print(f'Age: {self.__pet.getAge()} year(s), '
                  f'about {self.__pet.getAgeInHumanYears()} human years')
            print('And it expresses itself like this:')
            self.__pet.express()
        print('-' * 20)


def main():
    kesha = Parrot('Kesha', 2)
    zavala = Turtle('Zavala', 4)
    kesha.happyBirthday()

    jack = Person('Jack', kesha)
    john = Person('John')

    jack.getPetInfo()
    john.getPetInfo()
    john.setPet(zavala)
    john.getPetInfo()


if __name__ == '__main__':
    main()
