import sqlite3
import os
import logging
from datetime import datetime
from InquirerPy import inquirer
from InquirerPy.base.control import Choice
import re

logging.basicConfig (
    filename = 'ficheiro_log.txt',
    level = logging.INFO,
)

con = sqlite3.connect('./AutoRent.db')
cur = con.cursor()

def clear ():
    os.system ('cls' if os.name == 'nt' else 'clear')

# Para registar novos clientes
def registo_clientes():
    try:
        print('-----Registo de Clientes-----')
        nif = input('NIF: ')
        if not (len(nif) == 9 and nif.isdigit()):
            print('O NIF deve conter 9 dígitos')
            return registo_clientes()
        nome_completo = input('Nome Completo: ')
        data_nascimento = input('Data de Nascimento (YYYY-MM-DD): ')
        try:
            datetime.strptime(data_nascimento, "%Y-%m-%d")
        except:
            print('\nData inválida! Formato correto: YYYY-MM-DD')
            return registo_clientes()
        sexo = input('Sexo (F/M): ').upper()
        if sexo not in ['F', 'M']:
            print('\nSexo inválido! Digite F ou M.')
            return registo_clientes()
        telemovel = input('\nNúmero Telemóvel: ')
        if not (telemovel.isdigit()):
            print('\nNúmero de telemóvel inválido!')
            return registo_clientes()
        email = input('Email: ')
        if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
            print('\nE-mail inválido!')
            return registo_clientes()
        cota_mensal = float(input('Cota Mensal: '))
        pergunta = selective_Menu('\nOs dados inseridos estão corretos?',['Sim','Não'])
        if pergunta == 'Sim':
            pass
        elif pergunta == 'Não':
            return
        clear()
        #Insere o novo registo de clientes na Base de Dados
        cur.execute('INSERT INTO clientes(NIF, nome_completo, data_nascimento, sexo, telemovel, email, cota_mensal) VALUES (?, ?, ?, ?, ?, ?, ?)',
                    (nif, nome_completo, data_nascimento, sexo, telemovel, email, cota_mensal))
        con.commit()
        print ('\nCliente registado com sucesso!')
         #Opção inserir novo cliente ou volta ao menu
        sair = selective_Menu('\nDeseja inserir novo cliente',['Sim','Não'])
        if sair == 'Sim':
            return registo_clientes()
        elif sair == 'Não':
            pass
    except Exception as erro:
            print (f'\nUps, algo não funcionou')
            logging.error (f'{erro}')

# Para registar nova viatura
def registo_viaturas():
    try:
        print('\n-----Registo de Viaturas-----')
        marca = input('Marca: ')
        modelo = input('Modelo: ')
        matricula = input('Matrícula: ')
        numero_assentos = input('Número de assentos: ')
        valor_dia = float(input('Valor diário: '))
        estado = selective_Menu('Estado',['Novo','Seminovo', 'Usado', 'Mau Estado']) 
        if estado == 'Novo':
            pass
        elif estado == 'Seminovo':
            pass
        elif estado == 'Usado':
            pass
        elif estado == 'Mau Estado':
            pass
        disponibilidade = selective_Menu('Disponibilidade',['Disponível','Alugada'])
        if disponibilidade == 'Disponível':
            pass
        elif disponibilidade == 'Alugada':
            pass
        #input('Disponibilidade (Disponível/Alugada): ')
        pergunta = selective_Menu('\nOs dados inseridos estão corretos?',['Sim','Não'])
        if pergunta == 'Sim':
            pass
        elif pergunta == 'Não':
            return registo_viaturas ()
        clear ()
        #Insere nova viatura na BD
        cur.execute('INSERT INTO viatura(marca, modelo, matricula, numero_assentos, valor_dia, estado, disponibilidade) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (marca, modelo, matricula, numero_assentos, valor_dia, estado, disponibilidade ))
        con.commit()
        print ('viatura registada com sucesso!')
        #Opção inserir nova viatura ou volta ao menu
        sair = selective_Menu('\nDeseja inserir nova viatura',['Sim','Não'])
        if sair == 'Sim':
            return registo_viaturas()
        elif sair == 'Não':
            return
    except Exception as erro:
            print (f'\nUps, algo não funcionou')
            logging.error (f'{erro}')

# Para consultar lista de todos os clientes
def consultar_clientes():
    try:
    # Vai buscar lista de clientes a BD
        cur.execute('SELECT*FROM clientes')
        clientes = cur.fetchall()
        print ('\n---- Lista de Clientes ----')
        for cliente in clientes:
            nif, nome, nascimento, sexo, telemovel, email, cota = cliente
            print (f'\nNIF: {nif} \nNome: {nome} \nData Nascimento: {nascimento} \nSexo: {sexo} \nTelemóvel: {telemovel} \nEmail: {email} \nCota Mensal: {cota}')
    except Exception as erro:
            print (f'\nUps, algo não funcionou')
            logging.error (f'{erro}')
 
# Para consultar, alterar ou eliminar viaturas
def consultar_viaturas():
    try:
        pergunta = selective_Menu('Que viaturas pretende visualizar?',['Viaturas disponíveis','Todas as viaturas'])
        #consulta apenas as viaturas disponiveis na BD
        if pergunta == 'Viaturas disponíveis':
            print ('\n---- Lista de Viaturas Disponíveis ----')
            cur.execute('SELECT * FROM viatura WHERE disponibilidade LIKE "Disponível"')
            viaturas = cur.fetchall()
            
        #consulta todas as viaturas na BD
        elif pergunta == 'Todas as viaturas':
            cur.execute ('SELECT*FROM viatura')
            viaturas = cur.fetchall ()
            print ('\n---- Lista de Todas as Viaturas ----')
        for viatura in viaturas:
            id, marca, modelo, numero_assentos, matricula, valor_dia, estado, disponibilidade = viatura
            print (f'\nId: {id} \nMarca: {marca} \nModelo: {modelo} \nNúmero de assentos: {numero_assentos} \nMatrícula: {matricula} \nValor por dia: {valor_dia} \nEstado: {estado} \nDisponibilidade: {disponibilidade}')    
        #opção para voltar ao menu, eliminar ou alterar viatura     
        opcao = selective_Menu('\nEscolha uma das opções:',['Voltar ao menu','Alterar viatura','Eliminar viatura'])
        #voltar ao menu
        if opcao == 'Voltar ao menu':
            return
        #eliminar viatura
        elif opcao == 'Eliminar viatura':
            id_viatura = input('Indique qual o ID da viatura que pretende eliminar: ')
            confirmar = selective_Menu('\nTem a certeza que pretende eliminar a viatura?' ,['Sim','Não'])
            if confirmar == 'Sim':
                cur.execute ('DELETE FROM viatura WHERE id LIKE ?', (id_viatura,))
                con.commit()
                clear ()
                print ('Viatura eliminada com sucesso!')
            elif confirmar == 'Não':
                return consultar_viaturas ()   
            print (f'\nViatura {id_viatura} eliminada com sucesso!')
        #alterar viatura (valor dia ou estado)
        elif opcao == 'Alterar viatura':
            id_viatura = input('\nIndique qual o ID da viatura que pretende alterar: ')
            valor_estado = selective_Menu('\nO que pretende alterar? ',['Valor dia','Estado', 'Ambas as opções'])
            #alterar valor dia
            if valor_estado == 'Valor dia':
                novo_valor =  input('\nIndique qual o novo valor por dia da viatura: ')
                pergunta = selective_Menu('\nOs dados inseridos estão corretos?',['Sim','Não'])
                if pergunta == 'Sim':
                    pass
                elif pergunta == 'Não':
                    return consultar_viaturas ()
                cur.execute ('UPDATE viatura SET valor_dia = ? WHERE id = ?', (novo_valor, id_viatura))
                con.commit()
                clear ()
                print ('Viatura alterada com sucesso!')
                print (f'\nViatura {id_viatura} atualizada para novo valor dia de {novo_valor}€')
            #alterar estado
            elif valor_estado == 'Estado':
                novo_estado = input('\nIndique qual o estado da viatura: ')
                pergunta = selective_Menu('\nOs dados inseridos estão corretos?',['Sim','Não'])
                if pergunta == 'Sim':
                    pass
                elif pergunta == 'Não':
                    return valor_estado ()
                cur.execute ('UPDATE viatura SET estado = ? WHERE id = ?', (novo_estado, id_viatura))
                con.commit()
                clear ()
                print ('Viatura alterada com sucesso!')
                print (f'\nViatura {id_viatura} atualizada para estado: {novo_estado}')
            #alterar valor e estado
            elif valor_estado == 'Ambas as opções':
                novo_valor =  input('\nIndique qual o novo valor por dia da viatura: ')
                novo_estado = input('\nIndique qual o estado da viatura: ')
                pergunta = selective_Menu('\nOs dados inseridos estão corretos?',['Sim','Não'])
                if pergunta == 'Sim':
                    pass
                elif pergunta == 'Não':
                    return valor_estado ()
                cur.execute ('UPDATE viatura SET estado = ? WHERE id = ?', (novo_estado, id_viatura))
                con.commit()
                clear ()
                print ('Viatura alterada com sucesso!')
                print (f'\nViatura {id_viatura} atualizada para novo valor dia de {novo_valor}€ e para estado {novo_estado}')
            else:
                print ('\nUps, algo não funcionou!')
        else:
            print ('\nNão foi realizada nenhuma alteração!')
    except Exception as erro:
            print (f'\nUps, algo não funcionou')
            logging.error (f'{erro}')

# Para consultar clientes com viaturas alugadas           
def consultar_alugueres():
    try:
        #Junção da tabela clientes com alugueres
        cur.execute ('''
                    SELECT c.nome_completo, c.nif, c.telemovel, c.email, v.id, v.marca, v.modelo, v.matricula, v.numero_assentos
                    FROM alugueres a
                    INNER JOIN clientes c ON a.clientes = c.nif
                    INNER JOIN viatura v ON a.viatura = v.id
                    WHERE v.disponibilidade LIKE 'Alugada' OR a.estado LIKE 'Em andamento'
                    ''')
        viaturas_alugadas = cur.fetchall()
        #Mostra a junção das tabelas
        if viaturas_alugadas:
            print ('\n----- Clientes com viaturas alugadas -----')
            for viatura in viaturas_alugadas:
                nome_completo, nif, telemovel, email, id, marca, modelo, matricula, numero_assentos = viatura
                print (f'''
                       \nCliente:\nNome: {nome_completo}\nNIF: {nif}\nTelemóvel: {telemovel}\nE-mail: {email}\nCom a viatura:\nId: {id}\nMarca: {marca}\nModelo: {modelo}\nMatrícula: {matricula}\nNúmero de assentos: {numero_assentos}''')
        else:
            print ('\nNão existem viaturas alugadas de momento')
    except Exception as erro:
        print (f'\nUps, algo não funcionou')
        logging.error (f'{erro}') 

#Para Efetuar novo contrato   
def efetuar_contrato(cliente):
    try:
        id_viatura= int (input('\nDigite o ID da viatura: '))
        #Procura o valor da diária da viatura escolhida
        cur.execute('SELECT id, valor_dia, marca, modelo FROM viatura WHERE id = ?', (id_viatura,))
        resultado = cur.fetchone()
        if not resultado:
            print('\nViatura não encontrada.')
            return efetuar_contrato()
        id, valor_dia, marca, modelo = resultado
        cota_mensal = float(cliente[6])
        #verifica se o valor diário é compativel com a cota mensal
        valor_mensal = valor_dia * 30
        if valor_mensal > cota_mensal:
            print('\nO valor da viatura ultrapassa a cota mensal do cliente.')
            print('\nViaturas disponíveis para este cliente: ')
            cur.execute('SELECT * FROM viatura WHERE disponibilidade LIKE "Disponível" and (valor_dia*30) <= ?', (cota_mensal,))
            viaturas_compativeis = cur.fetchall()
            if viaturas_compativeis:
                for viatura in viaturas_compativeis:
                    valor_mensal = float(viatura[5])*30
                    print(f'\nID: {viatura[0]}\nMarca: {viatura[1]}\nModelo: {viatura[2]}\nNúmero Assentos: {viatura[3]}\nEstado: {viatura[6]}\n')
            else:
                print('\nNenhuma viatura disponível dentro da cota mensal do cliente.')
                return
            pergunta = selective_Menu('\nDeseja seguir com uma viatura compatível com a cota do cliente',['Sim','Não'])
            if pergunta == 'Sim':
                 id_viatura= (input('\nDigite o ID da viatura: '))
            elif pergunta == 'Não':
                return
        data_inicio_str = input('Data início (YYYY/MM/DD): ')
        data_fim_str = input('Data fim (YYYY/MM/DD): ')
        #Para validar o formato da data inserida
        try:
            #coverter as datas de string para datetime para fazermos os cálculos
            data_inicio = datetime.strptime(data_inicio_str, "%Y-%m-%d").date()
            data_fim = datetime.strptime(data_fim_str, "%Y-%m-%d").date()
        except:
            print('Formato inválido! Dever ser: YYYY-MM-DD')
            return
        if data_fim <= data_inicio:
            print('A Data Fim deve ser maior que a de início!')
            return
        estado = selective_Menu('Estado: ', ['Previsto', 'Em andamento', 'Cancelado', 'Terminado'])
        pergunta = selective_Menu('\nOs dados inseridos estão corretos?',['Sim','Não'])
        if pergunta == 'Sim':
            pass
        elif pergunta == 'Não':
            return
        #Faz o cálculo e mostra o número de dias
        total_dias = (data_fim - data_inicio).days
        #Faz o cálculo e mostra o valor total do contrato
        valor_total = total_dias * valor_dia
        cur.execute('INSERT INTO alugueres(viatura, clientes, data_inicio, data_fim, valor_total, estado) VALUES (?, ?, ?, ?, ?, ?)',
                    (id_viatura, cliente[0], data_inicio_str, data_fim_str, valor_total, estado))
        con.commit()
        clear()
        print('\nContrato Efetuado com sucesso :)\n')
        print(f'Dados do Contrato: \nNIF: {cliente[0]}\nNome Completo: {cliente[1]}\nData de Nascimento: {cliente[2]}\nSexo: {cliente[3]}\nTelefone: {cliente[4]}\nE-mail: {cliente[5]}\nCota: {cliente[6]} \nID da Viatura: {id_viatura}\nTotal de Dias: {total_dias}\nValor Total: {valor_total}')
    except Exception as erro:
        print (f'\nUps, algo não funcionou')
        logging.error (f'{erro}')

#Para gerir contratos existentes
def gerir_contrato(cliente):
    #Buscar todos os contratos do cliente
    cur.execute('SELECT * FROM alugueres WHERE clientes LIKE ?',(cliente[0],))
    #retorna uma lista de tuplas com todos os valores
    contratos = cur.fetchall() 
    #Percorrer as listas retornadas
    for contrato_cliente in contratos:
       print(f'\nID Contrato: {contrato_cliente[0]}\nViatura: {contrato_cliente[1]}\nData Início: {contrato_cliente[3]}\nData Fim: {contrato_cliente[4]}\nValor Total: {contrato_cliente[5]}\nEstado: {contrato_cliente[6]}\n')
    id_alteracao = int(input('Insira o ID do contrato a ser gerido: '))
    #Buscar o contrato escolhido
    cur.execute('SELECT * FROM alugueres WHERE id = ?',(id_alteracao,))#clientes antes 
    contrato = cur.fetchone()
    data_inicio_str = contrato[3]
    data_inicio = datetime.strptime(data_inicio_str, "%Y-%m-%d").date()
    id_viatura = contrato[1]
    #Para buscar os dados das viaturas e poder ver o valor da diaria
    cur.execute('SELECT * FROM viatura WHERE id = ?', (id_viatura,))
    resposta = cur.fetchone()
    valor_dia = resposta[5]
    opcao = selective_Menu('\nO que pretende alterar?',['Data fim','Estado (Previsto/Em andamento/Cancelado/Terminado)', 'Ambas as opções'])
    if opcao == 'Data fim':
        nova_data_fim_str = input('Nova data fim(YYYY-MM-DD): ')
        try:
            nova_data_fim = datetime.strptime(nova_data_fim_str, '%Y-%m-%d').date()
        except:
            print('Formato Inválido! Dever ser: YYYY-MM-DD')
            return
        if nova_data_fim <= data_inicio:
            print('A Data Fim deve ser maior que a de início!')
            return
        #.days para que o resultado não vá para o sql como data, mas como int
        total_dias = (nova_data_fim - data_inicio).days
        novo_valor_total = (total_dias * valor_dia)
        pergunta = selective_Menu('\nOs dados inseridos estão corretos?',['Sim','Não'])
        if pergunta == 'Sim':
            pass
        elif pergunta == 'Não':
            return gerir_contrato (cliente)
        #Atualiza os dados no BD
        cur.execute ('UPDATE alugueres SET data_fim = ?, valor_total = ? WHERE id = ?', (nova_data_fim_str, novo_valor_total, id_alteracao))
        con.commit()
        print (f'\nNova data fim: {nova_data_fim_str}\n Valor Atualizado: {novo_valor_total}')

    elif opcao == 'Estado (Previsto/Em andamento/Cancelado/Terminado)':
        novo_estado = selective_Menu('\nSelecione o novo Estado: ',['Previsto', 'Em andamento', 'Cancelado', 'Terminado'])
        pergunta = selective_Menu('\nOs dados inseridos estão corretos?',['Sim','Não'])
        if pergunta == 'Sim':
            pass
        elif pergunta == 'Não':
            return gerir_contrato (cliente)
        cur.execute ('UPDATE alugueres SET estado = ? WHERE id = ?', (novo_estado, id_alteracao))
        con.commit()
        print (f'\nNovo estado: {novo_estado}, alterado com sucesso')
        
    elif opcao == 'Ambas as opções':
        nova_data_fim_str = input('Nova data fim(YYYY-MM-DD): ')
        try:
            nova_data_fim = datetime.strptime(nova_data_fim_str, '%Y-%m-%d').date()
        except:
            print('Formato Inválido! Dever ser: YYYY-MM-DD')
            return
        if nova_data_fim <= data_inicio:
            print('A Data Fim deve ser maior que a de início!')
            return
        #.days para que o resultado não vá para o sql como data, mas como int
        total_dias = (nova_data_fim - data_inicio).days
        novo_valor_total = (total_dias * valor_dia)
        novo_estado = selective_Menu('\nSelecione o novo Estado: ',['Previsto', 'Em andamento', 'Cancelado', 'Terminado'])
        pergunta = selective_Menu('\nOs dados inseridos estão corretos?',['Sim','Não'])
        if pergunta == 'Sim':
            pass
        elif pergunta == 'Não':
            return
        cur.execute ('UPDATE alugueres SET data_fim = ?, valor_total = ?, estado = ? WHERE id = ?', (nova_data_fim_str, novo_valor_total, novo_estado, id_alteracao))
        con.commit()
        print (f'\nNova data fim: {nova_data_fim_str}\nValor atualizado: {novo_valor_total}\nNovo estado: {novo_estado}')
 
#Para ter o NIF do cliente e poder escolher entre gerir ou fazer novo contrato
def contrato():
    nif = input('Insira o NIF do cliente: ')
    cur.execute('SELECT * FROM clientes WHERE NIF LIKE ?',(nif,))#vírgula no fim porque é tupla
    cliente = cur.fetchone()
    if cliente:
        opcao = selective_Menu('\nCliente encontrado, pretende:',['Efetuar Contrato','Gerir Contrato'])
        if opcao == 'Efetuar Contrato':
            efetuar_contrato(cliente)
        elif opcao == 'Gerir Contrato':
            gerir_contrato(cliente)
    else:
        print('Ups,algo não funcionou!')

#menu inicial
def selective_Menu(
    titleMsg: str = 'title Not Defined',
    choiceList: list = ['Options Not Defined'],
    choicePointer: str = '->'        
              )-> str :
   
    #Estruturação de Menu
    action = inquirer.select(
        qmark="",
        amark="",
        message=titleMsg,
        choices=choiceList,
        default = None,
        pointer=choicePointer
    ).execute()
    return action

while True:
    menu = selective_Menu(
        '\nEscolha uma das opções:\n',
        ['Registo de Clientes','Registo de Viaturas', 'Consultar Clientes','Consultar Viaturas','Consultar Alugueres','Contratos',' ','Fechar programa'])
    if menu == 'Registo de Clientes':
        registo_clientes()
    elif menu == 'Registo de Viaturas':
        registo_viaturas()
    elif menu == 'Consultar Clientes':
        consultar_clientes()
    elif menu == 'Consultar Viaturas':
        consultar_viaturas ()
    elif menu == 'Consultar Alugueres':
        consultar_alugueres()
    elif menu == 'Contratos':
        contrato()
    elif menu == 'Fechar programa':
        print ('O programa está encerrado!')
        break
    
con.close()    

