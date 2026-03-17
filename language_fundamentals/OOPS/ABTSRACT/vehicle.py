from abc import ABC,abstractmethod
class Bike(ABC):
    @abstractmethod
    def transmission(self): pass
    @abstractmethod
    def start(self):pass
class pulsar(Bike):
    def transmission(self):
             print("transmission method")
    def start(self):
          print("start method")
p_instacne=pulsar()
p_instacne.transmission()
p_instacne.start()                   