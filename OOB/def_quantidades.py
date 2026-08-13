class Produtos:

    def __init__(self, marca, tipo, validade, preco, setor, quantidade=0):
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

    def definir_quantidade(self):
        """Método para definir a quantidade do produto via input do usuário"""
        while True:
            try:
                qtd = int(input(f"Digite a quantidade de '{self.tipo}' da marca {self.marca} em estoque: "))
                if qtd >= 0:
                    self.quantidade = qtd
                    break
                else:
                    print("A quantidade não pode ser negativa. Digite novamente.")
            except ValueError:
                print("Por favor, digite um número válido.")

def definir_quantidades(produtos):
    """Função para definir as quantidades de todos os produtos"""
    print("\n=== DEFININDO QUANTIDADES EM ESTOQUE ===\n")
    for produto in produtos:
        produto.definir_quantidade()
        print()

def exibir_lista_completa(produtos):
    """Função para exibir a lista completa com todas as informações"""
    print("\n=== LISTA COMPLETA DE PRODUTOS ===\n")
    print("-" * 60)
    for i, produto in enumerate(produtos, 1):
        print(f"PRODUTO {i}:")
        produto.exibir_informacoes()
        print("-" * 60)

# Criando os objetos com quantidade inicial 0
queijo = Produtos('Sadia', 'Queijo Mussarela', '10/12/2026', 25.90, 'Laticínios')
carne = Produtos('Friboi', 'Contrafilé', '15/11/2026', 45.50, 'Açougue')
arroz = Produtos('Tio João', 'Arroz Branco', '30/12/2027', 22.30, 'Grãos')

# Lista com todos os produtos
produtos = [queijo, carne, arroz]

# Chamando os métodos
print("=== INFORMAÇÕES BÁSICAS ===\n")
for produto in produtos:
    produto.lista()
    print()

# Definindo as quantidades via input do usuário
definir_quantidades(produtos)

# Exibindo a lista completa com todas as informações e quantidades
exibir_lista_completa(produtos)

# Exibindo apenas o estoque de cada produto
print("\n=== RESUMO DO ESTOQUE ===\n")
for produto in produtos:
    produto.estoque()