class TV: ##CLASSE  
    def __init__(self): ## Isso é um metodo/função.
        self.cor = 'Preto' ##Isso todo aqui com self são atributos da minha classe TV.
        self.ligada = False
        self.tamanho = 55
        self.canal = 'Netflix'
        self.volume = 10

    def mudar_canal(self, novo_canal): ##Isso é um METODO.
        self.canal = novo_canal



##Isso aqui embaixo são instancias da minha classe TV e elas herdam as mesmar caracteristicas (ATRIBUTOS) da minha classe TV.
tv_sala = TV()
tv_quarto = TV()

print(tv_sala.cor)
print(f" A cor da minha TV do quarto é: {tv_quarto.cor}")
print(f"O volume da minha TV é: {tv_sala.volume}")

tv_sala.mudar_canal()   ##Se tem parenteses no final( ) então você esta usando um metodo, e se não tem os ( ) então você esta utilizando um atributo.


tv_quarto.cor = "Azul" ##Mudei o atributo de uma das minhas instancias.

print(tv_sala.canal) ##Aqui tem que aparecer a Disney+
print(tv_quarto.canal) ## E aqui deve continuar a Netflix