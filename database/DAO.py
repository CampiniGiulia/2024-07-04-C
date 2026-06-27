from database.DB_connect import DBConnect
from model.state import State
from model.sighting import Sighting

#inizio15,36 fine abc 16,02, fine prima parte 16.05, finito tutto 16,20
class DAO():
    def __init__(self):
        pass

    @staticmethod
    def get_all_states():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """select * 
                    from state s"""
            cursor.execute(query)

            for row in cursor:
                result.append(
                    State(row["id"],
                          row["Name"],
                          row["Capital"],
                          row["Lat"],
                          row["Lng"],
                          row["Area"],
                          row["Population"],
                          row["Neighbors"]))

            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_all_sightings():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """select * 
                    from sighting s 
                    order by `datetime` asc """
            cursor.execute(query)

            for row in cursor:
                result.append(Sighting(**row))
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_all_years():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """SELECT distinct YEAR(s.`datetime` ) as anno
                        FROM sighting s 
                        order by anno desc"""
            cursor.execute(query)

            for row in cursor:
                result.append(row["anno"])
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_all_forme(anno):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """SELECT distinct s.shape 
                        FROM sighting s 
                        where s.shape <> '' and year(s.`datetime` ) = %s
                        order by s.shape"""
            cursor.execute(query, (anno,))

            for row in cursor:
                result.append(row["shape"])
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_all_nodi(anno, forma):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """SELECT distinct s.* 
                        FROM sighting s 
                        WHERE year(s.`datetime`) = %s and s.shape = %s """
            cursor.execute(query, (anno, forma))

            for row in cursor:
                result.append(Sighting(**row))
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_all_archi(anno, forma):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """SELECT t1.id as id1, t2.id as id2, (t2.longitude - t1.longitude) as peso 
                        from (SELECT distinct s.id, s.state, s.longitude 
                        FROM sighting s 
                        WHERE year(s.`datetime`) = %s and s.shape = %s ) t1,
                        (SELECT distinct s.id, s.state, s.longitude 
                        FROM sighting s 
                        WHERE year(s.`datetime`) = %s and s.shape = %s ) t2
                        where t1.id<> t2.id and t1.state = t2.state and t1.longitude < t2.longitude """
            cursor.execute(query, (anno, forma, anno, forma))

            for row in cursor:
                result.append((row["id1"], row["id2"], row["peso"]))
            cursor.close()
            cnx.close()
        return result