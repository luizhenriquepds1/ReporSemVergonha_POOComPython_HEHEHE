class TV: ##CLASSE 

    volume = 10

    def __init__(self, tamanho): ## Eu passei tamanho como um parametro.
        self.cor = 'Preto' ##Isso todo aqui com self são atributos da minha classe TV.
        self.ligada = False
        self.tamanho = tamanho ## Isso significa que o atributo tamanho vai ter de ser expecificado pelo usuário.
        self.canal = 'Netflix'

    


#PROGRAMA

tv_sala = TV(tamanho=55) ## Aqui esta um exemplo de como eu tive que dizer qual era o tamanho das TVs porque o tamanho não estava pré-definido.
tv_quarto = TV(tamanho=70)

print(tv_sala.tamanho)
print(f"O tamanho da TV é {tv_quarto.tamanho}")
print(f"O volume da TV esta em {tv_quarto.volume}")