# Classe que guarda as informações de cada país
class Pais:

    def __init__(self, nome, codigo):
        self.nome = nome
        self.codigo = codigo

        # Dicionários para guardar os indicadores por ano
        self.esperanca = {}
        self.despesa = {}
        self.medicos = {}

    # Adiciona o valor de um indicador ao ano correspondente
    def adicionar_indicador(self, indicador, ano, valor):

        if indicador == "Esperança de vida":
            self.esperanca[ano] = valor

        elif indicador == "Despesa em saúde":
            self.despesa[ano] = valor

        elif indicador == "Médicos por 1000 habitantes":
            self.medicos[ano] = valor

    # Consulta o valor de um indicador num determinado ano
    def consultar_indicador(self, indicador, ano):

        if indicador == "Esperança de vida":
            return self.esperanca.get(ano)

        elif indicador == "Despesa em saúde":
            return self.despesa.get(ano)

        elif indicador == "Médicos por 1000 habitantes":
            return self.medicos.get(ano)

        return None

    # Permite apresentar o nome e o código do país
    def __str__(self):
        return self.nome + " (" + self.codigo + ")"