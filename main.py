alunos = []

def exibir_menu():
    print("\n===== SISTEMA DE CADASTRO =====")
    print("1- Cadastrar aluno")
    print("2- Listar alunos")
    print("3- Consultar aluno")
    print("4- Remover aluno")
    print("5- Sair")

def cadastrar_aluno():
    print("\n--- CADASTRAR ALUNO ---")
    nome = input("Digite o nome completo do aluno: ").strip()
    idade = input("Digite a idade do aluno: ").strip()
    curso = input("Digite o curso do aluno: ").strip()

    if nome and idade and curso:
        aluno = {
            "nome": nome,
            "idade": idade,
            "curso": curso
        }
        alunos.append(aluno)
        print(f"Sucesso! Aluno '{nome}' cadastrado com sucesso.")
    else:
        print("Erro: Todos os camposdevem ser preenchidos")

def listar_alunos():
    print("\n--- LISTA DE ALUNOS")
    if not alunos:
        print("Nenhum aluno cadastrado no momento.")
        return

    for i, aluno in enumerate(alunos, start=1):
        print(f"{i}. Nome: {aluno['nome']} | Idade: {aluno['idade']} | Curso: {aluno['curso']}")

def consultar_aluno():
    print("\n--- CONSULTAR ALUNO ---")
    if not alunos:
        print("Nenhum aluno cadastrado para consulta.")
        return
        
    pesquisa = input("Digite o nome do aluno que deseja buscar: ").strip().lower()
    encontrados = [a for a in alunos if pesquisa in a['nome'].lower()]
    
    if encontrados:
        print(f"\nResultados encontrados ({len(encontrados)}):")
        for aluno in encontrados:
            print(f"- Nome: {aluno['nome']}, Idade: {aluno['idade']}, Curso: {aluno['curso']}")
    else:
        print("Nenhum aluno encontrado com esse nome.")

def remover_aluno():
    print("\n--- REMOVER ALUNO ---")
    if not alunos:
        print("Nenhum aluno cadastrado para remover.")
        return
        
    listar_alunos()
    nome_remover = input("\nDigite o nome exato do aluno que deseja remover: ").strip().lower()
    
    removido = False
    for aluno in alunos:
        if aluno['nome'].lower() == nome_remover:
            alunos.remove(aluno)
            print(f"Aluno '{aluno['nome']}' removido com sucesso!")
            removido = True
            break
            
    if not removido:
        print("Aluno não encontrado.")

# Função principal que controla o fluxo do programa
def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-5): ").strip()
        
        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            consultar_aluno()
        elif opcao == "4":
            remover_aluno()
        elif opcao == "5":
            print("\nSaindo do sistema. Até mais!")
            break
        else:
            print("Opção inválida! Por favor, escolha um número entre 1 e 5.")

if __name__ == "__main__":
    main()