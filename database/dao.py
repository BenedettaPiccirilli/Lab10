from database.DB_connect import DBConnect
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_filiali():
        conn=DBConnect.get_connection()
        result=[]
        cursor = conn.cursor(dictionary=True)
        query="""
                SELECT id, codice, nome, citta, provincia, latitudine,
                longitudine FROM filiale
                """
        cursor.execute(query)
        for row in cursor:
            result.append(Filiale(
                id=row["id"],
                codice=row["codice"],
                nome=row["nome"],
                citta=row["citta"],
                provincia=row["provincia"],
                latitudine=row["latitudine"],
                longitudine=row["longitudine"],
            ))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_bonifici():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                   SELECT id_filiale_origine, id_filiale_destinazione, 
                   importo FROM bonifico
                   """
        cursor.execute(query)
        for row in cursor:
            result.append((
                row["id_filiale_origine"],
                row["id_filiale_destinazione"],
                row["importo"],
            ))
        cursor.close()
        conn.close()
        return result

