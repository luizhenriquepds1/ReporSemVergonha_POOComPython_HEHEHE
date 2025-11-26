class ContaCorrente():
    def __init__(self, nome, cpf): ##Parametros
        self.nome = nome
        self.cpf = cpf
        self.saldo = 0


##PROGRAMA

conta_luiz = ContaCorrente("Luiz Henrique", "111.222.333-44")  ## Aqui a conta esta criada.

print(f"Nome da conta: {conta_luiz.nome}")
print(f"CPF da conta: {conta_luiz.cpf}")
print(f"Saldo da conta: {conta_luiz.saldo}")