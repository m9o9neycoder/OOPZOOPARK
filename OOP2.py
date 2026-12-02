from abc import ABC, abstractmethod
class CosmicheskayStanciaObject(ABC):
    def __init__(self, objectq):
        self.objectq=objectq

    @abstractmethod
    def personal_object(self): ...

class Human(CosmicheskayStanciaObject):
    def __init__(self, objectq, name):
        super().__init__(objectq)
        self.name=name
    
    def nastroenie(self, shkala:int)->int:
        shkala=int(input())
        if shkala<50 or shkala==0:
            print('Настроение плохое, не буду делать')
        elif shkala >=50 and shkala<80:
            print('Настроение неочень')
        else:
            print("Хорошее настроение, давай приступим к работе")
            
    def personal_object(self):
        return 'Выполняю повседневные задачи'

class Enginer(Human):
    def personal_object(self):
        return 'Давай приступим к разработке и внедрению новых изобретений'

class Mashina(CosmicheskayStanciaObject):
    def personal_object(self):
        return 'Нажмите начать работу'    

class RobotAi(Human, Mashina):
    def personal_object(self):
        return 'Что для вас выполнить '

class Station:
    def __init__(self):
        self.personal_list=[]
        self.resources={"eda": 70 ,"kislorod": 100, "zadachi": 12}

    def add(self, chelovek):
        self.personal_list.append(chelovek.name)
    def show(self):
        print('Станция привествует вас')
        print('Статус станции')
        print(f'{self.resources}')
        print(f'Crew: {self.personal_list}')
        print('crew:')
        for chelovek in self.personal_list:
            print(chelovek)
       
station1=Station()
station1.add(Enginer(1,'Bob'))
station1.add(Human(2,'Fagi'))
station1.show()

        






