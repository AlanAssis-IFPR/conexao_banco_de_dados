import psycopg2

#PASSO 1: conectar no BD

con = psycopg2.connect(
    host = "localhost",
    database = "espelunca",
    user = "postgres",
    password = "postgres",
    port = "5432"
)
print(f"Conectado no Banco de Dados")

#PASSO 2: obter o manipulador dos dados

cursor = con.cursor()


