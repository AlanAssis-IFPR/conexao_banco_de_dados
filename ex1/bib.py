import banco
con = banco.con
cursor = banco.cursor

def insert(valores):
    sql  = """
    INSERT INTO produtos (nome, valor, data_validade)
    VALUES (%s, %s, %s)
    """
    cursor.execute(sql, valores)
    con.commit()
    print_alteracao()

def select():
    sql = """
    SELECT * FROM produtos ORDER BY nome
    """
    cursor.execute(sql)
    resultado = cursor.fetchall()
    print_alteracao()

    for linha in resultado:
        print(f"ID: {linha[0]}")
        print(f"Nome: {linha[1]}")
        print(f"Valor: {linha[2]}")
        print(f"Data de Validade: {linha[3]}")
        print_alteracao()

def delete(valores):
    sql = """
    DELETE FROM produtos WHERE nome = %s    
    """
    cursor.execute(sql, valores)
    con.commit()
    print_alteracao()

def update(valores):
    sql = """
    UPDATE produtos 
    SET nome = %s, valor = %s, data_validade = %s
    WHERE id = %s
    """
    cursor.execute(sql, valores)
    con.commit()
    print_alteracao()

def fechar():
    cursor.close()
    con.close()
    print("\nConexão e Cursor Encerrados.")

def print_alteracao():
    if(cursor.rowcount > 0):
        print("\nOperação realizada com sucesso!")
    else:
        print("\nFalha ao realizar a operação selecionada.")