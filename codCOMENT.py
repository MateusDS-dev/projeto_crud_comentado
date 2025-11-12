# Importa o módulo 'json' para ler e gravar arquivos no formato JSON
import json

# Importa o módulo 'os' para interagir com o sistema operacional (ex: verificar se arquivo existe)
import os

# Nome do arquivo onde os dados dos alunos serão armazenados
armazenamento_dados = "alunos.json"


# Função para ler os dados do arquivo JSON
def leitura_dados():
    # Verifica se o arquivo de armazenamento não existe; se não existir, retorna um dicionário vazio
    if not os.path.exists(armazenamento_dados):
        return {}
    # Abre o arquivo JSON no modo leitura, com codificação UTF-8
    with open(armazenamento_dados, "r", encoding="utf-8") as f:
        # Lê o conteúdo do arquivo e converte de JSON para dicionário Python
        return json.load(f)


# Função para listar todos os alunos cadastrados
def listar_alunos(dados):
    # Se não houver dados, avisa o usuário
    if not dados:
        print("Nenhum aluno cadastrado.")
        return

    # Cabeçalho da listagem
    print("--- LISTA DE ALUNOS ---")

    # Percorre cada item do dicionário: chave = matrícula, valor = dados do aluno
    for matricula, aluno in dados.items():
        # Exibe a matrícula, nome, idade e turma do aluno formatados
        print(f"{matricula} | {aluno['nome']} | {aluno['idade']} anos | Turma: {aluno['turma']}")

    # Rodapé da listagem
    print("------------------------")


# Função para buscar alunos por nome ou matrícula
def buscar_alunos(dados):
    # Verifica se há alunos cadastrados
    if not dados:
        print("Nenhum aluno cadastrado.")
        return

    # Solicita que o usuário digite um termo de busca
    buscar = input("Digite a matrícula ou nome para buscar: ").lower().strip()

    # Lista para armazenar os resultados encontrados
    resultados = []

    # Percorre todos os alunos cadastrados
    for matricula, aluno in dados.items():
        # Compara o termo digitado com a matrícula ou nome (ambos em minúsculas)
        if buscar in matricula.lower() or buscar in aluno["nome"].lower():
            # Se houver correspondência, adiciona o aluno à lista de resultados
            resultados.append((matricula, aluno))

    # Se houver resultados, mostra quantos foram encontrados e lista os detalhes
    if resultados:
        print(f"{len(resultados)} resultado(s) encontrado(s):")
        for matricula, aluno in resultados:
            print(f"{matricula} | {aluno['nome']} | {aluno['idade']} anos | Turma: {aluno['turma']}")
    else:
        # Caso nenhum aluno seja encontrado
        print("Nenhum aluno encontrado.")


# Função que gera um relatório geral sobre os alunos
def relatorio(dados):
    # Verifica se há alunos cadastrados
    if not dados:
        print("Nenhum aluno cadastrado.")
        return

    # Calcula o total de alunos
    total_alunos = len(dados)

    # Cria uma lista com todas as idades dos alunos
    idade_alunos = [aluno["idade"] for aluno in dados.values()]

    # Calcula a média das idades (tratando o caso de não haver alunos)
    media_idade_alunos = sum(idade_alunos) / total_alunos if total_alunos > 0 else 0

    # Cria um dicionário para contar quantos alunos há em cada turma
    turmas = {}

    # Percorre os alunos e contabiliza cada turma
    for aluno in dados.values():
        turma = aluno["turma"]
        turmas[turma] = turmas.get(turma, 0) + 1  # se a turma não existir, começa do 0 e soma 1

    # Exibe o relatório formatado
    print("\n=== RELATÓRIO GERAL DE ALUNOS ===")
    print(f" Total de alunos: {total_alunos}")
    print(f" Média de idade: {media_idade_alunos:.1f} anos")
    print(" Alunos por turma:")
    for turma, qtd in turmas.items():
        print(f"  - {turma}: {qtd} aluno(s)")
    print("----------------------------------")


# Função principal que exibe o menu do sistema
def menu():
    # Carrega os dados do arquivo JSON ao iniciar o programa
    dados = leitura_dados()

    # Loop principal do menu (só termina quando o usuário escolhe sair)
    while True:
        # Exibe o menu de opções
        print("\n---- SISTEMA DE CONSULTA DE ALUNOS ----")
        print("1. Listar alunos")
        print("2. Buscar aluno")
        print("3. Gerar relatório")
        print("0. Sair")
        print("---------------------------------------")

        # Pede que o usuário escolha uma opção
        opcao = input("Escolha uma opção: ").strip()

        # Verifica a opção digitada e chama a função correspondente
        if opcao == "1":
            listar_alunos(dados)
        elif opcao == "2":
            buscar_alunos(dados)
        elif opcao == "3":
            relatorio(dados)
        elif opcao == "0":
            # Encerra o programa
            print("Encerrando o sistema. Até logo!")
            break
        else:
            # Caso o usuário digite algo inválido
            print("Opção inválida. Tente novamente.")


# Esta condição garante que o menu só seja executado se o arquivo for executado diretamente
if __name__ == "__main__":
    menu()
