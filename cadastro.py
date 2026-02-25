import time
alunos= []

def cadastrar_aluno():
    nome = str(input('Nome: ')).strip().title()
    idade = int(input('Idade: '))
    faixa = str(input('Faixa: ')).strip().title()
    print('-'*40)

    aluno = {
        'Nome': nome,
        'Idade': idade,
        'Faixa': faixa
    }

    alunos.append(aluno)
    time.sleep(1)
    print('Aluno cadastrado com sucesso!')
    time.sleep(1)

def listar_alunos():
    if len(alunos) == 0:
        print('Nenhum aluno cadastrado')
        print('-'*40)
    else:
        time.sleep(1)
        print('='*40)
        print('*'*11,'Lista de Alunos','*'*11)
        print('='*40)

        for aluno in alunos:
            print(f'Nome = {aluno['Nome']}')
            print(f'Idade = {aluno['Idade']}')
            print(f'Faixa = {aluno['Faixa']}')
            print('-'*40)
            time.sleep(2)

def buscar_aluno():
    nome_busca = str(input('Nome do aluno: ')).strip().title()
    time.sleep(1)
    print('='*40)
    print('*'*11,'Dados do Aluno','*'*11)
    print('='*40)
    
    for aluno in alunos:
        if aluno['Nome'] == nome_busca:
            print(f'Nome = {aluno['Nome']}'),
            print(f'Idade = {aluno['Idade']}'),
            print(f'Faixa = {aluno['Faixa']}')
            time.sleep(1)
            return
    time.sleep(1)
    print('Aluno não encontrado')


while True:
    print('='*40)
    print('*'*8,'Academia de Jiu-Jitsu','*'*8)
    print('='*40)

    print('[1]Cadastrar aluno')
    print('[2]Listar alunos')
    print('[3]Buscar aluno')
    print('[4]Sair')
    print('-'*40)

    opcao = input('Escolha uma opção: ')
    print('-'*40)

    if opcao == '1':
        cadastrar_aluno()
    elif opcao == '2':
        listar_alunos()
    elif opcao == '3':
        buscar_aluno()
    elif opcao == '4':
        sair = input('Deseja sair do sistema? [S/N]: ').upper().strip()
        print('-'*40)
        
        if sair == 'S':
            print('Saindo do sistema....')
            time.sleep(1)
            print('='*40)
            print(' '*12,'SISTEMA ENCERRADO!')
            print('='*40)
            break 
        else:
            print('Retornando ao menu...')
            time.sleep(1)
    else:
        print('Erro!Opção inválida!')