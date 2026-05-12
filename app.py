#classe pai
class Animal:
    def __init__(self, nome, idade):
        self.__nome=nome
        self.__idade=idade

    def apresentar(self):
        print("olá ,meu nome é %s e tenho %d anos" % (self.__nome, self.__idade))

#classe filha
class Cachorro(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome,idade)
        self.__raca=raca

    def latir(self):
        print("Au au!!!")

class Gato(Animal):
    def __init__(self, nome, idade ,cor):
        super().__init__(nome,idade)
        self.__cor=cor

    def miar(self):
        print("Miau!!!")

a=Animal ("hulk" ,5)
g1=Gato ("mimi",2,"branco")
c1=Cachorro ("rex",15,"pincher")
a.apresentar()
c1.apresentar()
c1.latir()
g1.apresentar()
g1.miar()
