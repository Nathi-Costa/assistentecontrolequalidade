class Peca:
    """
    Representa uma peça produzida com seus atributos.
    """
    def __init__(self, id_peca, peso, cor, comprimento):
        self.id = id_peca
        self.peso = peso
        # Padroniza a cor para minúsculas
        self.cor = cor.lower()
        self.comprimento = comprimento
        self.aprovada = False
        self.motivo_reprovacao = []

    def __str__(self):
        # Representação amigável da peça
        return f"ID: {self.id}, Peso: {self.peso}g, Cor: {self.cor.upper()}, Comp: {self.comprimento}cm"
    
class SistemaInspecao:
    
    
    def __init__(self):
        # Contadores e armazenamento de caixas
        self.total_aprovadas = 0
        self.total_reprovadas = 0
        self.contagem_motivos_reprovacao = {"Peso": 0, "Cor": 0, "Comprimento": 0}
        self.caixas_aprovadas = [[]]  # Primeira caixa inicial
        self.capacidade_caixa = 10
        self.pecas_reprovadas = []

    def _avaliar_qualidade(self, peca):
        """ Avalia a peça de acordo com os critérios de qualidade. """
        aprovada = True
        motivos = []
        
        # 1. Peso entre 95g e 105g
        if not (95 <= peca.peso <= 105):
            aprovada = False
            motivos.append("Peso fora do limite (95g - 105g)")
            self.contagem_motivos_reprovacao["Peso"] += 1

        # 2. Cor azul ou verde
        cores_validas = ["azul", "verde"]
        if peca.cor not in cores_validas:
            aprovada = False
            motivos.append(f"Cor inválida (esperado: {', '.join(cores_validas)})")
            self.contagem_motivos_reprovacao["Cor"] += 1

        # 3. Comprimento entre 10cm e 20cm
        if not (10 <= peca.comprimento <= 20):
            aprovada = False
            motivos.append("Comprimento fora do limite (10cm - 20cm)")
            self.contagem_motivos_reprovacao["Comprimento"] += 1

        peca.aprovada = aprovada
        peca.motivo_reprovacao = motivos

        return aprovada

    def inspecionar_e_armazenar(self, peca):
        """ Executa a inspeção e armazena o resultado. """
        if self._avaliar_qualidade(peca):
            self.total_aprovadas += 1
            self._armazenar_peca_aprovada(peca)
        else:
            self.total_reprovadas += 1
            self.pecas_reprovadas.append(peca)
            print(f"❌ Peça {peca.id} **REPROVADA**. Motivos: {', '.join(peca.motivo_reprovacao)}")


    def _armazenar_peca_aprovada(self, peca):
        """ Gerencia a adição da peça aprovada à caixa. """
        caixa_atual = self.caixas_aprovadas[-1]

        if len(caixa_atual) < self.capacidade_caixa:
            caixa_atual.append(peca)
            print(f"✅ Peça {peca.id} **APROVADA** e adicionada à Caixa {len(self.caixas_aprovadas)} ({len(caixa_atual)}/{self.capacidade_caixa}).")
        else:
            print(f"\n📦 Caixa {len(self.caixas_aprovadas)} **FECHADA** ({self.capacidade_caixa} peças). Iniciando nova caixa.")
            # Inicia uma nova caixa
            nova_caixa = [peca]
            self.caixas_aprovadas.append(nova_caixa)
            print(f"✅ Peça {peca.id} **APROVADA** e adicionada à nova Caixa {len(self.caixas_aprovadas)} (1/{self.capacidade_caixa}).")

    def gerar_relatorio(self):
        """ Gera o relatório final consolidado. """
        print("\n" + "="*60)
        print("📊 RELATÓRIO FINAL DE PRODUÇÃO E QUALIDADE")
        print("="*60)

        # Totais
        print(f"Total de Peças Aprovadas: **{self.total_aprovadas}**")
        print(f"Total de Peças Reprovadas: **{self.total_reprovadas}**")
        print(f"Total Geral Processado: **{self.total_aprovadas + self.total_reprovadas}**")
        print("-" * 60)

        # Motivos de Reprovação
        print("Contagem de Reprovações por Categoria:")
        for motivo, contagem in self.contagem_motivos_reprovacao.items():
            print(f"  - Falha no **{motivo}**: {contagem} peças")
        
        # Detalhe das Reprovadas
        if self.pecas_reprovadas:
            print("\nDetalhe das Peças Reprovadas (ID e Motivo):")
            # Mostra no máximo 5 detalhes para não sobrecarregar
            for peca in self.pecas_reprovadas[:5]:
                print(f"  -> ID: {peca.id}. Motivos: {', '.join(peca.motivo_reprovacao)}")
        
        print("-" * 60)

        # Caixas Utilizadas
        qtd_caixas = len(self.caixas_aprovadas)
        # Ajusta a contagem se nenhuma peça foi aprovada e a lista só tem uma caixa vazia
        if self.total_aprovadas == 0 and qtd_caixas == 1 and len(self.caixas_aprovadas[0]) == 0:
            qtd_caixas = 0
            
        print(f"Quantidade de Caixas Utilizadas: **{qtd_caixas}**")
        if qtd_caixas > 0:
            for i, caixa in enumerate(self.caixas_aprovadas):
                status = "COMPLETA" if len(caixa) == self.capacidade_caixa else "INCOMPLETA"
                print(f"  - Caixa {i+1}: {len(caixa)}/{self.capacidade_caixa} peças ({status})")
        
        print("="*60)

def input_peca_e_processar(sistema):
    """
    Solicita os dados da peça ao usuário e processa a inspeção.
    """
    print("\n" + "~"*40)
    print("PRODUÇÃO: Inserção dos Dados da Próxima Peça")
    print("~"*40)
    
    # Recebe ID
    id_peca = input("Digite o ID da peça (ex: P001, 1234): ").strip()
    if not id_peca:
        print("⚠️ ID da peça não pode ser vazio. Retornando ao menu.")
        return

    # Recebe Peso (com tratamento de erro para garantir que é um número)
    while True:
        try:
            peso = float(input("Digite o peso da peça em gramas (g): "))
            break
        except ValueError:
            print("❌ Entrada inválida. Por favor, digite um número para o peso.")

    # Recebe Cor
    cor = input("Digite a cor da peça (Azul, Verde, etc.): ").strip()

    # Recebe Comprimento (com tratamento de erro)
    while True:
        try:
            comprimento = float(input("Digite o comprimento da peça em centímetros (cm): "))
            break
        except ValueError:
            print("❌ Entrada inválida. Por favor, digite um número para o comprimento.")
            
    # Cria o objeto Peça e envia para o sistema de inspeção
    nova_peca = Peca(id_peca, peso, cor, comprimento)
    sistema.inspecionar_e_armazenar(nova_peca)

def menu_principal():
    """
    Função principal que gerencia o fluxo do programa.
    """
    sistema = SistemaInspecao()
    
    while True:
        print("\n" + "="*40)
        print("SISTEMA DE INSPEÇÃO DE QUALIDADE (MENU)")
        print("="*40)
        print("1. Inserir e Inspecionar Próxima Peça")
        print("2. Gerar Relatório e Encerrar Produção")
        print("-" * 40)
        
        opcao = input("Escolha uma opção (1 ou 2): ").strip()
        
        if opcao == '1':
            input_peca_e_processar(sistema)
        elif opcao == '2':
            sistema.gerar_relatorio()
            print("\nPrograma encerrado. Tenha um bom dia!")
            break
        else:
            print("Opção inválida. Por favor, escolha 1 ou 2.")

# --- Execução do Programa ---
if __name__ == "__main__":
    menu_principal()     