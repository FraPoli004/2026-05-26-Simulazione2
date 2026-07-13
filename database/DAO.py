from database.DB_connect import DBConnect
from model.attore import Attore


class DAO():
    @staticmethod
    def getDDvalue():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct r.avg_rating as col
                    from ratings r
                    where r.avg_rating is not null
                    order by r.avg_rating """  # <-- ADATTA colonna e ordine (spesso richiesto)
        cursor.execute(query)

        for row in cursor:
            result.append(float(row["col"]))  # <-- ADATTA nome colonna; valore puro, non oggetto
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllNodes_attori(rmin,rmax):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """select distinct n.id, n.name, n.height, n.date_of_birth, n.known_for_movies
                    from names n, role_mapping rm, movie m, ratings r 
                    where n.id = rm.name_id and rm.movie_id = m.id and m.id = r.movie_id 
                    and n.date_of_birth is not null
                    and n.date_of_birth <= Curdate()
                    and r.avg_rating >= %s and r.avg_rating <= %s
                    and r.avg_rating is not null"""  # <-- ADATTA se la traccia distingue
        cursor.execute(query,(rmin,rmax))
        for row in cursor:
            a = Attore(**row)

            if a.known_for_movies is not None:
                a.known_for_list = a.known_for_movies.split(",")
                a.known_for_dict = {m: True for m in a.known_for_list}
            result.append(a)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getEdges_attori(rmin,rmax):  # peso = n. film in comune
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """select rm1.name_id as nodo1, rm2.name_id as nodo2, SUM(CAST(REGEXP_REPLACE(m1.worlwide_gross_income,'[^0-9]','') AS UNSIGNED)) as peso
                    from names n1, names n2, role_mapping rm1, role_mapping rm2, movie m1, movie m2, ratings r 
                    where n1.id = rm1.name_id and n2.id = rm2.name_id  and rm1.movie_id = rm2.movie_id and rm1.movie_id = m1.id and rm2.movie_id = m2.id and m1.id = r.movie_id and m2.id = r.movie_id 
                    and rm1.name_id < rm2.name_id
                    and m1.id = m2.id 
                    and n1.date_of_birth is not null
                    and n2.date_of_birth is not null 
                    and n1.date_of_birth <= CURDATE()
                    and n2.date_of_birth <= CURDATE()         
                    and r.avg_rating between %s and %s
                    and m1.worlwide_gross_income like '$%'
                    and m2.worlwide_gross_income like '$%'
                    and rm1.category in ('actor','actress') and rm2.category in ('actor','actress')
                    group by rm1.name_id, rm2.name_id"""
        cursor.execute(query, (rmin,rmax))
        for row in cursor:
            result.append((row["nodo1"], row["nodo2"], row["peso"]))
        cursor.close()
        conn.close()
        return result
