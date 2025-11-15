# Sistema de Inspeção de Qualidade de Peças Industriais

##  Descrição do Projeto
Este projeto é um protótipo de automação digital desenvolvido em Python para auxiliar uma empresa do setor industrial no controle de produção e qualidade de peças fabricadas.

O sistema elimina a inspeção manual, reduzindo atrasos e falhas de conferência, e opera em um ciclo contínuo de recebimento de dados, avaliação automática, e logística de armazenamento em caixas.

---

##  Explicação do Funcionamento

O programa opera através de um menu interativo e duas classes principais (`Peca` e `SistemaInspecao`).

1.  Entrada de Dados: O usuário insere, peça por peça, os dados de produção (ID, Peso, Cor e Comprimento) através do menu principal.

2.  Inspeção Automática: Cada peça inserida é imediatamente avaliada com base nos seguintes Critérios de Qualidade:
    * Peso: Deve estar entre 95g e 105g (inclusive).
    * Cor: Deve ser Azul ou Verde (insensível a maiúsculas/minúsculas).
    * Comprimento: Deve estar entre 10cm e 20cm (inclusive).

3.  Processamento do Resultado:
    * Peças Aprovadas: São enviadas para a logística de armazenamento.
    * Peças Reprovadas: São registradas, e o motivo exato da reprovação é contabilizado.

4.  Gerenciamento de Caixas:
    * As peças aprovadas são armazenadas sequencialmente em caixas.
    * A capacidade máxima de cada caixa é de 10 peças.
    * Ao atingir 10 peças, a caixa é automaticamente fechada e uma nova é aberta para dar continuidade ao fluxo de produção.

5.  Relatório Final: O usuário pode optar por encerrar a produção a qualquer momento para gerar um relatório consolidado com:
    * Total de peças aprovadas e reprovadas.
    * Discriminação das reprovações por motivo (Peso, Cor, Comprimento).
    * Contagem e status (completa/incompleta) de todas as caixas utilizadas.

---

##  Como Rodar o Programa

### Pré-requisito
Você precisa ter o Python 3 instalado em seu sistema operacional.

### 1. Salvar o Código
Salve o código do projeto (incluindo as classes `Peca`, `SistemaInspecao`, e as funções `input_peca_e_processar` e `menu_principal`) em um arquivo chamado `inspecao_qualidade.py`.

### 2. Executar
Abra o seu terminal (CMD, PowerShell, Git Bash ou Terminal do Linux/macOS), navegue até o diretório onde você salvou o arquivo e execute o seguinte comando:

``bash
python inspecao_qualidade.py  .

---

##   Utilização

O programa irá iniciar no Menu Principal:

========================================
SISTEMA DE INSPEÇÃO DE QUALIDADE (MENU)
========================================
1. Inserir e Inspecionar Próxima Peça
2. Gerar Relatório e Encerrar Produção
----------------------------------------
Escolha uma opção (1 ou 2):

Opção 1: Digite 1 e pressione Enter para inserir os dados da próxima peça.

Opção 2: Digite 2 para gerar o relatório final e encerrar a execução.


## Exemplo de Entrada (Peça Aprovada)

'|Prompt do Sistema | Entrada do Usuário | Resultado da Inspeção|'
'| --- | --- | ---|'
'|Digite o ID da peça (ex: P001, 1234): | P100 | Peça P100 APROVADA|'
'| --- | --- | ---|'
'|Digite o peso da peça em gramas (g): | 102 | --- |'
'| --- | --- | ---|'
'|Digite a cor da peça (Azul, Verde, etc.): | VERDE | --- |'
'| --- | --- | ---|'
'|Digite o comprimento da peça em centímetros (cm): | 18.5 | --- |'
'| --- | --- | ---|'

## Exemplo de Entrada (Peça Reprovada)

'|Prompt do Sistema | Entrada do Usuário | Resultado da Inspeção|'
'| --- | --- | ---|'
'|Digite o ID da peça (ex: P001, 1234): | P101 | Peça P101 REPROVADA. Motivos: Peso fora do limite (95g - 105g)|'
'| --- | --- | ---|'
'|Digite o peso da peça em gramas (g): | 90 | --- |'
'| --- | --- | ---|'
'|Digite a cor da peça (Azul, Verde, etc.): | AZUL | --- |'
'| --- | --- | ---|'
'|Digite o comprimento da peça em centímetros (cm): | 15 | --- |'
'| --- | --- | ---|'

## Exemplo de Saída (Relatório Final)

========================================
RELATÓRIO FINAL DE PRODUÇÃO E QUALIDADE
========================================
Total de Peças Aprovadas: **12**
Total de Peças Reprovadas: **5**
Total Geral Processado: **17**
----------------------------------------
Contagem de Reprovações por Categoria:
  - Falha no **Peso**: 3 peças
  - Falha no **Cor**: 1 peças
  - Falha no **Comprimento**: 1 peças
----------------------------------------
Quantidade de Caixas Utilizadas: **2**
  - Caixa 1: 10/10 peças (COMPLETA)
  - Caixa 2: 2/10 peças (INCOMPLETA)
========================================
Programa encerrado. Tenha um bom dia!