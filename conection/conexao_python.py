import mysql.connector
from mysql.connector import Error
import time

def get_connection(host, user, password, database):
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        if conn.is_connected():
            # Força o autocommit para que cada SELECT veja dados atualizados no servidor
            conn.autocommit = True
            return conn
    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
    return None

def close_connection(conn):
    if conn and conn.is_connected():
        conn.close()

def main():
    conn = get_connection(
        host='172.16.22.17', 
        user='admin', 
        password='senaiead',
        database='sucolandia'
    )

    if not conn:
        print("Falha na conexão inicial. Programa encerrado.")
        return

    print("Conexão estabelecida! Pressione Ctrl + C para interromper o loop.")

    try:
        while True:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tabela_de_produtos;")
            resultados = cursor.fetchall()

            print("\n--- Resultados atualizados ---")
            for linha in resultados:
                print(linha)

            cursor.close()

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nExecução interrompida pelo usuário.")
    except Error as e:
        print(f"\nErro de execução no MySQL: {e}")
    finally:
        close_connection(conn)
        print("Conexão encerrada com segurança.")

if __name__ == "__main__":
    main()