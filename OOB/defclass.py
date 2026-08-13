class Automovel:

    def __init__(self, marca, modelo, ano, placa):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.placa = placa

    def get_marca(self):
        return self.marca
    
    def get_modelo(self):
        return self.modelo

    def get_ano(self):
        return self.ano

    def get_placa(self):
        return self.placa

    def exibir_informacoes(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Ano: {self.ano}")
        print(f"Placa: {self.placa}")

    def dirigir(self):
        print(f"O automóvel {self.marca} modelo {self.modelo} do ano {self.ano} com a placa {self.placa}.")

# Criando o objeto
carro_eletrico = Automovel('BYD', 'Dolphin', '2021', 'BEE4R22')

carro_acombustao = Automovel('Toyota', 'Corolla', '2023', 'ABC1D23')


# Chamando o método para exibir a mensagem
carro_eletrico.dirigir()
carro_acombustao.dirigir()