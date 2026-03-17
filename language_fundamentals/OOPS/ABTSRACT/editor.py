from abc import ABC,abstractmethod
class Editor(ABC):
    @abstractmethod
    def open(self):pass
    @abstractmethod
    def  excecute(self):pass
    @abstractmethod
    def debug(self):pass
class Vscode(Editor):
    def open(self):
        print("open method")    
    def excecute(self):
        print("excecute method")    
    def debug(self):
        print("debug method")    
vs_instance=Vscode()
vs_instance.open()
vs_instance.excecute()
vs_instance.debug()