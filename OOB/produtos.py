class Produtos:

    def __init__(self, marca, tipo, validade, preco, setor, quantidade):
        self.marca = marca
        self.tipo = tipo
        self.validade = validade
        self.preco = preco
        self.setor = setor
        self.quantidade = quantidade

    def get_marca(self):
        return self.marca
    
    def get_tipo(self):
        return self.tipo

    def get_validade(self):
        return self.validade

    def get_preco(self):
        return self.preco

    def get_setor(self):
        return self.setor 

    def get_quantidade(self):
        return self.quantidade

    def exibir_informacoes(self):
        print(f"Marca: {self.marca}")
        print(f"Tipo: {self.tipo}")
        print(f"Validade: {self.validade}")
        print(f"Preço: R${self.preco:.2f}") 
        print(f"Setor: {self.setor}")  
        print(f"Quantidade: {self.quantidade}")

    def lista(self):
        print(f"O produto da marca {self.marca} tipo {self.tipo} com a validade {self.validade} com o preço R${self.preco:.2f} se encontra no setor {self.setor}.")

    def estoque(self):
        print(f'O produto {self.tipo} possui {self.quantidade} unidades')

# Criando os objetos
queijo = Produtos('Sadia', 'Queijo Mussarela', '10/12/2026', 25.90, 'Laticínios')
carne = Produtos('Friboi', 'Contrafilé', '15/11/2026', 45.50, 'Açougue')
arroz = Produtos('Tio João', 'Arroz Branco', '30/12/2027', 22.30, 'Grãos')

# Chamando o método para exibir a mensagem
queijo.lista()
carne.lista()
arroz.lista()