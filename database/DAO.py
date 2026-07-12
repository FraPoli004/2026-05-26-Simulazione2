from database.DB_connect import DBConnect
from model.nodo import Nodo


class DAO():

    @staticmethod
    def getAllRatings():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct r.avg_rating 
                    from ratings r 
                    where r.avg_rating is not null 
                    order by r.avg_rating asc"""
        cursor.execute(query)

        for row in cursor:
            result.append(float(row["avg_rating"]))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllNodes(vmin,vmax):  # <-- ADATTA parametri
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct n.id , n.name ,n.date_of_birth as dataNascita
                    from ratings r ,movie m ,role_mapping rm ,names n 
                    where r.movie_id = m.id and  m.id = rm.movie_id and rm.name_id = n.id
                    and r.avg_rating between %s and %s
                    and n.date_of_birth is not null
                    and n.date_of_birth <= CURDATE() """
        cursor.execute(query, (vmin,vmax))

        for row in cursor:
            result.append(Nodo(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllEdges(vmin,vmax):  # <-- ADATTA parametri
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select rm1.name_id as nodo1, rm2.name_id as nodo2,
                    SUM(CAST(REGEXP_REPLACE(m.worlwide_gross_income,'[^0-9]','') AS UNSIGNED)) as peso
                    from role_mapping rm1, role_mapping rm2, ratings r, movie m, names n1, names n2
                    where r.movie_id = m.id
                      and m.id = rm1.movie_id
                      and m.id = rm2.movie_id
                      and rm1.name_id = n1.id
                      and rm2.name_id = n2.id
                      and r.avg_rating >= %s
                      and r.avg_rating <= %s
                      and n1.date_of_birth is not null
                      and n2.date_of_birth is not null
                      and n1.date_of_birth <= CURDATE()
                      and n2.date_of_birth <= CURDATE()
                      and m.worlwide_gross_income like '$%'
                      and rm1.name_id < rm2.name_id
                    group by rm1.name_id, rm2.name_id"""
        cursor.execute(query, (vmin,vmax))

        for row in cursor:
            result.append((row["nodo1"], row["nodo2"], row["peso"]))
        cursor.close()
        conn.close()
        return result



