class Pessoa:
    def __init__(self, nome, idade, cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf

    #Reescrevendo a função __str__
    #A função __str__ representa a string referente a instancia
    def __str__(self):
        return f'Pessoa[Nome: {self.nome}, Idade: {self.idade}, CPF: {self.cpf}]'

    #Retorna True se as instancias forem iguais a uma determinada regra
    def __eq__(self, other):
        # Verifica se a instancia comparada é do tipo Pessoa
        if isinstance(other, Pessoa):
            return self.cpf == other.cpf
        else:
            return False
    #Retorna o valor determinado como o tamanho da instancia
    def __len__(self):
        return self.idade

class Funcionario:
    def __init__(self, nome, idade, cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf

p1 = Pessoa('Juca', 34, 12345)
p2 = Pessoa('Ana', 25, 98765)
p3 = Pessoa('Ana', 25, 98765)
f1 = Funcionario('Ana', 25, 98765)

print(p1)
print(p2)

print(p2 == p3)
print(p2 == f1)

print(len(p1))
print(len(p2))