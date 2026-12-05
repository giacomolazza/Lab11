from mysql.connector import cursor

from database.DB_connect import DBConnect
from model.collegamento import Collegamento
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        result = {}
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM stazione"
        cursor.execute(query)
        for row in cursor:
            result[row["id"]] = Stazione(**row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_collegamenti():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id as id_tratta, id_stazione1 as s1, id_stazione2 as s2, anno
                FROM tratta"""
        cursor.execute(query)
        for row in cursor:
            result.append(Collegamento(**row))

        cursor.close()
        conn.close()
        return result

