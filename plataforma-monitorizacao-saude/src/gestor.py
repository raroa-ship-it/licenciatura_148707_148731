import csv

from pais import Pais
from meta import Meta


# Classe responsável por gerir os países e as metas
class Gestor:

    def __init__(self):

        # Listas para guardar os países e as metas
        self.lista_paises = []
        self.lista_metas = []


    # Procura um país pelo nome ou código
    def procurar_pais(self, nome):

        for pais in self.lista_paises:

            if pais.nome.lower() == nome.strip().lower():
                return pais

            if pais.codigo.lower() == nome.strip().lower():
                return pais

        return None


    # Lê os dados de um ficheiro CSV
    def ler_csv(self, nome_ficheiro, indicador, coluna):

        with open(nome_ficheiro, "r", encoding="utf-8-sig") as ficheiro:

            leitor = csv.DictReader(ficheiro)

            for linha in leitor:

                nome = linha["Entity"]
                codigo = linha["Code"]

                # Ignora registos sem um código de três letras
                if len(codigo) != 3 or not codigo.isalpha():
                    continue

                try:
                    ano = int(linha["Year"])
                    valor = float(linha[coluna])

                except (ValueError, TypeError):
                    continue

                # Procura se o país já existe
                pais = self.procurar_pais(codigo)

                if pais is None:

                    # Cria um novo país
                    pais = Pais(nome, codigo)

                    # Adiciona o país à lista
                    self.lista_paises.append(pais)

                # Guarda o indicador do país no ano correspondente
                pais.adicionar_indicador(indicador, ano, valor)


    # Carrega os três datasets
    def carregar_datasets(self):

        self.lista_paises = []

        self.ler_csv(
            "esperanca_vida.csv",
            "Esperança de vida",
            "Life expectancy"
        )

        self.ler_csv(
            "despesa_saude.csv",
            "Despesa em saúde",
            "Current health expenditure per capita, PPP (current international $)"
        )

        self.ler_csv(
            "medicos.csv",
            "Médicos por 1000 habitantes",
            "Physicians (per 1,000 people)"
        )


    # Apresenta os países por ordem alfabética
    def listar_paises(self):

        return sorted(
            self.lista_paises,
            key=lambda pais: pais.nome
        )


    # Consulta os indicadores de um país num determinado ano
    def consultar_indicadores(self, nome, ano):

        pais = self.procurar_pais(nome)

        if pais is None:
            return None

        indicadores = [
            "Esperança de vida",
            "Despesa em saúde",
            "Médicos por 1000 habitantes"
        ]

        resultados = {}

        for indicador in indicadores:

            resultados[indicador] = pais.consultar_indicador(
                indicador, ano
            )

        return resultados


    # Compara os indicadores de dois países
    def comparar_paises(self, pais1, pais2, ano):

        return (
            self.consultar_indicadores(pais1, ano),
            self.consultar_indicadores(pais2, ano)
        )


    # Procura uma meta pelo nome
    def procurar_meta(self, nome):

        for meta in self.lista_metas:

            if meta.nome.lower() == nome.strip().lower():
                return meta

        return None


    # Cria uma nova meta
    def criar_meta(self, nome, indicador, valor, relacao):

        if self.procurar_meta(nome) is not None:
            return False

        meta = Meta(nome, indicador, valor, relacao)

        self.lista_metas.append(meta)

        return True


    # Lista as metas existentes
    def listar_metas(self):

        return self.lista_metas


    # Edita uma meta existente
    def editar_meta(self, nome, novo_nome, indicador, valor, relacao):

        meta = self.procurar_meta(nome)

        if meta is None:
            return False

        outra = self.procurar_meta(novo_nome)

        if outra is not None and outra is not meta:
            return False

        meta.nome = novo_nome
        meta.indicador = indicador
        meta.valor = valor
        meta.relacao = relacao

        return True


    # Apaga uma meta existente
    def apagar_meta(self, nome):

        meta = self.procurar_meta(nome)

        if meta is None:
            return False

        self.lista_metas.remove(meta)

        return True


    # Procura países que cumprem uma meta num determinado ano
    def visualizar_paises_cumprem_meta(self, meta, ano):

        resultados = []

        for pais in self.lista_paises:

            valor = pais.consultar_indicador(meta.indicador, ano)

            if valor is not None:

                if meta.cumpre_meta(valor):
                    resultados.append((pais.nome, ano, valor))

        return sorted(resultados)


    # Procura os anos em que um país cumpre uma meta
    def consultar_anos_meta(self, meta, pais):

        resultados = []

        if meta.indicador == "Esperança de vida":
            dados = pais.esperanca

        elif meta.indicador == "Despesa em saúde":
            dados = pais.despesa

        else:
            dados = pais.medicos

        for ano in sorted(dados):

            valor = dados[ano]

            if meta.cumpre_meta(valor):
                resultados.append((ano, valor))

        return resultados