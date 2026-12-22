from gestor import Gestor
import csv

# Classe responsável pelo menu e pelo funcionamento principal do programa
class Main:

    # Inicializa o gestor e o estado dos datasets
    def __init__(self):
        self.gestor = Gestor()
        self.carregado = False

    # Permite ao utilizador voltar ao menu principal
    def voltar_menu(self):

        while True:
            try:
                valor = int(input("\nDigite 0 para voltar ao menu: "))

                if valor == 0:
                    return
                else:
                    print("ERRO! Digite apenas 0.")

            except ValueError:
                print("ERRO! Introduza um número.")

    # Verifica se o ano introduzido é um número inteiro
    def pedir_ano(self):

        while True:
            try:
                ano = int(input("Introduza o ano: "))
                return ano

            except ValueError:
                print("ERRO! O ano deve ser um número inteiro.")

    # Verifica se o valor objetivo da meta é numérico
    def pedir_valor(self):

        while True:
            try:
                valor = float(input("Valor objetivo: "))
                return valor

            except ValueError:
                print("ERRO! Introduza um número.")

    # Verifica se a relação introduzida é válida
    def pedir_relacao(self):

        while True:
            relacao = input("Relação (>, <, ==, >=, <=): ").strip()

            if relacao == ">" or relacao == "<" or relacao == "==" or relacao == ">=" or relacao == "<=":
                return relacao

            else:
                print("ERRO! Relação inválida.")

    # Solicita um nome e impede que seja introduzido um nome vazio
    def pedir_nome(self, mensagem):

        while True:
            nome = input(mensagem).strip()

            if nome != "":
                return nome

            else:
                print("ERRO! O nome não pode estar vazio.")

    # Permite escolher um dos três indicadores de saúde
    def pedir_indicador(self):

        indicadores = {
            "1": "Esperança de vida",
            "2": "Despesa em saúde",
            "3": "Médicos por 1000 habitantes"
        }

        while True:
            print("\nIndicadores disponíveis:")
            print("1 - Esperança de vida")
            print("2 - Despesa em saúde")
            print("3 - Médicos por 1000 habitantes")

            opcao = input("Escolha o indicador (1, 2 ou 3): ").strip()

            if opcao in indicadores:
                return indicadores[opcao]

            else:
                print("ERRO! Escolha uma opção entre 1 e 3.")

    # Verifica se os datasets já foram carregados
    def verificar_dados(self):

        if self.carregado == False:
            print("ERRO! Primeiro tem de carregar os datasets na opção 1.")
            return False

        return True

    # Apresenta os indicadores e informa quando não existem dados
    def mostrar_indicadores(self, resultados):

        for indicador in resultados:

            valor = resultados[indicador]

            if valor is not None:
                print(indicador, ":", valor)

            else:
                print(indicador, ": Sem dados disponíveis.")

    # OPÇÃO 1 - Carrega os três ficheiros CSV
    def carregar(self):

        try:
            print("\nA carregar datasets...")

            # Utiliza o Gestor para ler os ficheiros
            self.gestor.carregar_datasets()

            # Regista que os datasets foram carregados
            self.carregado = True

            print("Datasets carregados com sucesso!")
            print("Total de países:", len(self.gestor.lista_paises))

        except (OSError, ValueError, csv.Error) as erro:
            self.carregado = False
            print("ERRO ao carregar datasets:", erro)

    # OPÇÃO 2 - Lista os países por ordem alfabética
    def listar_paises(self):

        if not self.verificar_dados():
            return

        print("\nLISTA DE PAÍSES DISPONÍVEIS")

        # Obtém a lista ordenada através do Gestor
        paises = self.gestor.listar_paises()

        for pais in paises:
            print(pais)

    # OPÇÃO 3 - Consulta os indicadores de um país num determinado ano
    def consultar(self):

        if not self.verificar_dados():
            return

        # Solicita o país em inglês e procura-o no Gestor
        nome = self.pedir_nome("Introduza o país (em inglês): ")
        pais = self.gestor.procurar_pais(nome)

        if pais is None:
            print("ERRO! País não encontrado.")
            return

        # Solicita o ano que pretende consultar
        ano = self.pedir_ano()

        # Obtém os três indicadores do país no ano escolhido
        resultados = self.gestor.consultar_indicadores(nome, ano)

        print("\nINDICADORES ENCONTRADOS")
        print("País:", pais.nome)
        print("Ano:", ano)

        self.mostrar_indicadores(resultados)

    # OPÇÃO 4 - Compara os indicadores de dois países
    def comparar(self):

        if not self.verificar_dados():
            return

        # Solicita os países que pretende comparar, em inglês
        nome1 = self.pedir_nome("Primeiro país (em inglês): ")
        nome2 = self.pedir_nome("Segundo país (em inglês): ")

        # Procura os países no Gestor
        pais1 = self.gestor.procurar_pais(nome1)
        pais2 = self.gestor.procurar_pais(nome2)

        if pais1 is None or pais2 is None:
            print("ERRO! Um ou ambos os países não foram encontrados.")
            return

        # Solicita o ano da comparação
        ano = self.pedir_ano()

        # Consulta os indicadores dos dois países
        resultados1, resultados2 = self.gestor.comparar_paises(
            nome1, nome2, ano
        )

        print("\nCOMPARAÇÃO DE INDICADORES")
        print("Ano:", ano)

        # Apresenta os indicadores do primeiro país
        print("\nPaís:", pais1.nome)
        self.mostrar_indicadores(resultados1)

        # Apresenta os indicadores do segundo país
        print("\nPaís:", pais2.nome)
        self.mostrar_indicadores(resultados2)

    # OPÇÃO 5 - Permite criar uma nova meta de saúde
    def criar_meta(self):

        # Solicita o nome da meta
        nome = self.pedir_nome("Nome da meta: ")

        # Impede a criação de metas com nomes repetidos
        if self.gestor.procurar_meta(nome) is not None:
            print("ERRO! Já existe uma meta com esse nome.")
            return

        # Solicita as restantes informações da meta
        indicador = self.pedir_indicador()
        valor = self.pedir_valor()
        relacao = self.pedir_relacao()

        # Cria e guarda a meta através do Gestor
        self.gestor.criar_meta(nome, indicador, valor, relacao)

        print("\nMeta criada com sucesso!")

    # OPÇÃO 6 - Apresenta todas as metas pela ordem de criação
    def listar_metas(self):

        metas = self.gestor.listar_metas()

        if len(metas) == 0:
            print("Não existem metas.")
            return

        print("\nMETAS EXISTENTES")

        # Percorre e apresenta as metas criadas
        for meta in metas:
            print("\n" + str(meta))
            print("-" * 30)

    # OPÇÃO 7 - Permite editar uma meta existente
    def editar_meta(self):

        # Solicita a meta que pretende alterar
        nome = self.pedir_nome("Nome da meta a editar: ")

        if self.gestor.procurar_meta(nome) is None:
            print("ERRO! Meta não encontrada.")
            return

        # Solicita o novo nome da meta
        novo_nome = self.pedir_nome("Novo nome: ")

        # Verifica se o novo nome pertence a outra meta
        outra = self.gestor.procurar_meta(novo_nome)

        if outra is not None and outra.nome.lower() != nome.lower():
            print("ERRO! Já existe outra meta com esse nome.")
            return

        # Solicita os novos dados da meta
        indicador = self.pedir_indicador()
        valor = self.pedir_valor()
        relacao = self.pedir_relacao()

        # Atualiza a meta através do Gestor
        self.gestor.editar_meta(
            nome, novo_nome, indicador, valor, relacao
        )

        print("\nMeta alterada com sucesso!")

    # OPÇÃO 8 - Permite apagar uma meta existente
    def apagar_meta(self):

        # Verifica se existem metas para apagar
        if len(self.gestor.lista_metas) == 0:
            print("Não existem metas para apagar.")
            return

        # Apresenta as metas existentes
        self.listar_metas()

        # Solicita o nome da meta a apagar
        nome = self.pedir_nome("Nome da meta a apagar: ")

        if self.gestor.procurar_meta(nome) is None:
            print("ERRO! Meta não encontrada.")
            return

        # Pede confirmação antes de remover a meta
        confirmacao = input(
            "Tem a certeza que deseja apagar esta meta? (s/n): "
        ).strip().lower()

        if confirmacao == "s":

            # Remove a meta através do Gestor
            self.gestor.apagar_meta(nome)

            print("\nMeta apagada com sucesso!")

            # Apresenta a lista atualizada de metas
            self.listar_metas()

        elif confirmacao == "n":
            print("Operação cancelada.")

        else:
            print("ERRO! Resposta inválida. Meta não apagada.")

    # OPÇÃO 9 - Visualiza os países ou anos que cumprem uma meta
    def visualizar_metas(self):

        # Verifica se os datasets estão carregados
        if not self.verificar_dados():
            return

        # Verifica se existem metas criadas
        if len(self.gestor.lista_metas) == 0:
            print("ERRO! Primeiro tem de criar uma meta na opção 5.")
            return

        # Apresenta as metas disponíveis
        self.listar_metas()

        # Solicita a meta que pretende consultar
        nome = self.pedir_nome("Nome da meta: ")
        meta = self.gestor.procurar_meta(nome)

        if meta is None:
            print("ERRO! Meta não encontrada.")
            return

        # Permite escolher o tipo de consulta
        print("\n1 - Ver países que cumprem a meta num ano")
        print("2 - Ver anos em que um país cumpre a meta")

        while True:
            escolha = input("Escolha 1 ou 2: ").strip()

            if escolha == "1" or escolha == "2":
                break

            else:
                print("ERRO! Escolha 1 ou 2.")

        if escolha == "1":

            # Solicita o ano a analisar
            ano = self.pedir_ano()

            # Procura os países que cumprem a meta nesse ano
            resultados = self.gestor.visualizar_paises_cumprem_meta(
                meta, ano
            )

            if len(resultados) == 0:
                print("Nenhum país cumpre a meta nesse ano.")

            else:
                print("\nPAÍSES QUE CUMPREM A META")

                # Apresenta o país, o ano e o valor encontrado
                for pais, ano_resultado, valor in resultados:
                    print(
                        pais,
                        "| Ano:", ano_resultado,
                        "| Valor:", valor
                    )

                print("\nTotal de países:", len(resultados))

        else:

            # Solicita o país em inglês para verificar os anos em que cumpre a meta
            nome_pais = self.pedir_nome("Introduza o país (em inglês): ")
            pais = self.gestor.procurar_pais(nome_pais)

            if pais is None:
                print("ERRO! País não encontrado.")
                return

            # Procura os anos em que o país cumpre a meta
            resultados = self.gestor.consultar_anos_meta(meta, pais)

            if len(resultados) == 0:
                print("O país não cumpre a meta nos anos disponíveis.")

            else:
                print("\nANOS EM QUE O PAÍS CUMPRE A META")
                print("País:", pais.nome)

                # Apresenta cada ano e o valor do indicador
                for ano, valor in resultados:
                    print("Ano:", ano, "| Valor:", valor)

    # Apresenta o menu e controla o ciclo principal do programa
    def executar(self):

        while True:

            print("\n" + "-" * 50)
            print("MENU PRINCIPAL")
            print("-" * 50)
            print("1 - Carregar datasets")
            print("2 - Listar países")
            print("3 - Consultar indicadores de um país/ano")
            print("4 - Comparar indicadores entre países")
            print("5 - Criar meta de saúde")
            print("6 - Listar metas")
            print("7 - Editar meta")
            print("8 - Apagar meta")
            print("9 - Visualizar países que cumprem uma meta")
            print("10 - Sair")

            # Lê a opção escolhida pelo utilizador
            opcao = input("\nEscolha uma opção: ").strip()

            # Executa a função correspondente à opção escolhida
            if opcao == "1":
                self.carregar()

            elif opcao == "2":
                self.listar_paises()

            elif opcao == "3":
                self.consultar()

            elif opcao == "4":
                self.comparar()

            elif opcao == "5":
                self.criar_meta()

            elif opcao == "6":
                self.listar_metas()

            elif opcao == "7":
                self.editar_meta()

            elif opcao == "8":
                self.apagar_meta()

            elif opcao == "9":
                self.visualizar_metas()

            elif opcao == "10":
                print("A encerrar programa...")
                break

            else:
                print("ERRO! Escolha uma opção válida do menu.")

            # Aguarda que o utilizador volte ao menu
            self.voltar_menu()


# Inicia o programa apenas quando este ficheiro é executado diretamente
if __name__ == "__main__":
    programa = Main()
    programa.executar()