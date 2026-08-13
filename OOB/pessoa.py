class Pessoa:
    def __init__(self, nome, idade, cor, altura, genero):
        self.nome = nome
        self.idade = idade
        self.cor = cor
        self.altura = altura
        self.genero = genero

    def ficha(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")
        print(f"Cor: {self.cor}")
        print(f"Altura: {self.altura}") 
        print(f"Genero: {self.genero}")        


# Criando uma instância da classe peossa

pessoa1 = Pessoa("Alisson",27,"Pardo",1.72,"Masculino")

# Exibindo informações da pessoa

pessoa1.ficha()



# estutura de repetição
# for i in range(3):
#    name = input(f"Enter the name of person {i + 1}: ")
#    age = int(input(f"Enter the age of person {i + 1}: "))