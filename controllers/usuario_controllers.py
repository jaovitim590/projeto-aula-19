from model.usuario import Usuario
from model.db import get_db
import mysql.connector



class Usuario_control:
    @staticmethod
    def listar_users() -> list[Usuario]:
        try:
            conn = get_db()
            cursor = conn.cursor()

            sql = """SELECT * FROM usuarios"""

            cursor.execute(sql)
            rows = cursor.fetchall()

            users = [Usuario(*row) for row in rows]  

            return users

        except mysql.connector.Error as err:
            print(f"error: {err}")
            return []
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()