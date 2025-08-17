import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()


def get_db():
    return mysql.connector.connect(
            host=os.getenv('DB_HOST'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD'),
            database=os.getenv('DB_NAME')
        ) 

if __name__ == "__main__":
    try:
        conn = get_db()
        print("Conectado ao banco de dados!")
        cursor = conn.cursor()

        with open('./model/dump.sql', 'r', encoding='utf-8') as file:
            sql = file.read()


        comandos = sql.split(';')

        for command in comandos:
            if command.strip():
                cursor.execute(command)

        conn.commit()
        print("Dump SQL executado com sucesso!")

    except mysql.connector.Error as err:
        print(f"Erro: {err}")

        if conn:
            conn.rollback()
            print("rollback realizado")

    finally:
        if cursor:
            conn.close()
        if conn:
            conn.close()

    print("dump executado!")