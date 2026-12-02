from abc import ABC, abstractmethod
class Animal(ABC):
    def __init__(self, name:str, species:str):
        self.name=name
        self.species=species
        self.__healthy=100

    @abstractmethod
    def make_sound(self)->str:
        pass

class Lion(Animal):
    def make_sound(self):
        return "Arrr!"
         
class Pticy(Animal):
    def make_sound(self):
        return "Iu!"
            
class ZOO:
    def __init__(self):
        self.animals_dict={}
        self.animals_set=set()
        self.animals_list=[]
        self.species=frozenset(["Fog","cat"])

    def add(self,animal):
        self.animals_list.append(animal)
        self.animals_dict[id(animal)]=animal
        self.animals_set.add(animal.species)

upravlyushiy=ZOO()
kurica=Pticy('gadkiy','Птица')
upravlyushiy.add(kurica)
print(upravlyushiy.animals_set)


        
