#biblioteca de funcçoes para trabalhar com o SQLite

import sqlite3

# FUNÇÃO DE CRIAR TABELAS----------------------------

def criarTabela(nomeDB, nomeTabela):
    conn = sqlite3.connect(nomeDB)
    cursor = conn.cursor()

    querySQL = f'''
    create table if not EXISTS "{nomeTabela}"(
    "id" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    "nome" TEXT NOT NULL,
    "sobrenome" TEXT NOT NULL,
    "email" TEXT NOT NULL  
    );
    '''

    cursor.execute(querySQL)
    conn.commit()
    conn.close()

def inserirDados(nomeDB, nomeTabela, nome, sobrenome, email):
    conn = sqlite3.connect(nomeDB)
    cursor = conn.cursor()

    querySQL = f'''
    INSERT INTO {nomeTabela} (nome, sobrenome, email)
    VALUES ("{nome}", "{sobrenome}", "{email}");
    '''
    cursor.execute(querySQL)
    conn.commit()
    conn.close()

# função de atualizar dados
def atualizarDados (nomeDB,nomeTabela, nome, sobrenome, email, id):
    conn = sqlite3.connect(nomeDB)
    cursor = conn.cursor()

    if len(nome) != 0 and nome != '\r':

        querySQL = f'''
        UPDATE {nomeTabela} 
        SET nome = "{nome}"
        WHERE id = "{id}";
        '''
        cursor.execute(querySQL)
        conn.commit()

    if len(sobrenome) != 0 and nome != '\r':

        querySQL = f'''
        UPDATE {nomeTabela} 
        SET sobrenome = "{sobrenome}"
        WHERE id = "{id}";
        '''
        cursor.execute(querySQL)
        conn.commit()

    if len(nome) != 0 and nome != '\r':

        querySQL = f'''
        UPDATE {nomeTabela}     
        SET email = "{email}"
        WHERE id = "{id}";
        '''

        cursor.execute(querySQL)
        conn.commit()

    conn.close()

# função apagar dados

def apagarDado(nomeDB, nomeTabela, id):
    conn = sqlite3.connect(nomeDB)
    cursor = conn.cursor()

    querySQL = f'''
        DELETE FROM {nomeTabela}     
        WHERE id = "{id}";
        '''
    
    cursor.execute(querySQL)
    conn.commit()

    conn.close()

#função para selecionar dados
def  selecionarTodosDados (nomeDB, nomeTabela):
    conn = sqlite3.connect(nomeDB)
    cursor = conn.cursor()
    
    querySQL = f'''
        SELECT * FROM "{nomeTabela}";
        '''
    
    cursor.execute(querySQL)
    dados = cursor.fetchall()
    conn.commit()

    conn.close()

    return dados


#função para selecionar dados por id
def  selecionarTodosDadosPorID (nomeDB, nomeTabela, id):
    conn = sqlite3.connect(nomeDB)
    cursor = conn.cursor()
    
    querySQL = f'''
        SELECT * FROM "{nomeTabela}"
        WHERE id = "{id}";
        '''
    
    cursor.execute(querySQL)
    dados = cursor.fetchall()
    conn.commit()

    conn.close()

    return dados

def main ():
    nomeDB = "clientes.db"
    nomeTabela = "contatos"

    # criarTabela(nomeDB,nomeTabela)

    # inserirDados(nomeDB, nomeTabela, "juca", "antonio", "toto@sp.br")

    # atualizarDados(nomeDB, nomeTabela, "ana", "", "ana@sp.br", 2)

    # apagarDado(nomeDB, nomeTabela, 1)

    # dados = selecionarTodosDados(nomeDB, nomeTabela)
    # for dado in dados:
    #     print(f"{dado[0]}, {dado[1]}, {dado[2]}, {dado[3]}")

    dados = selecionarTodosDadosPorID(nomeDB, nomeTabela, 4)
    for dado in dados:
        print(f"{dado[0]}, {dado[1]}, {dado[2]}, {dado[3]}")


if __name__ == "__main__":
    main()