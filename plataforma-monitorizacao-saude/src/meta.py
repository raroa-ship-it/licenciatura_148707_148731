# Classe que guarda as informações de uma meta de saúde
class Meta:

    def __init__(self, nome, indicador, valor, relacao):
        self.nome = nome
        self.indicador = indicador
        self.valor = valor
        self.relacao = relacao

    # Verifica se um valor cumpre a meta definida
    def cumpre_meta(self, valor):

        if self.relacao == ">":
            return valor > self.valor

        elif self.relacao == "<":
            return valor < self.valor

        elif self.relacao == "==":
            return valor == self.valor

        elif self.relacao == ">=":
            return valor >= self.valor

        elif self.relacao == "<=":
            return valor <= self.valor

        return False

    # Apresenta as informações da meta
    def __str__(self):
        return (self.nome + " | " + self.indicador +
                " " + self.relacao + " " + str(self.valor))