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
        query = """select distinct ct1.name_id as nodo1, ct2.name_id as nodo2, SUM(CAST(REGEXP_REPLACE(ct1.worlwide_gross_income,'[^0-9]','') AS UNSIGNED)) as peso
                    from (select distinct rm.name_id, n.date_of_birth,m.id, m.worlwide_gross_income, r.avg_rating 
                    from role_mapping rm, names n, movie m, ratings r
                    where rm.name_id = n.id and rm.movie_id = m.id and m.id = r.movie_id
                    ) ct1,
                    (select distinct rm.name_id, n.date_of_birth,m.id, m.worlwide_gross_income, r.avg_rating 
                    from role_mapping rm, names n, movie m, ratings r
                    where rm.name_id = n.id and rm.movie_id = m.id and m.id = r.movie_id
                    ) ct2
                    where ct1.id = ct2.id
                    and ct1.name_id < ct2.name_id 
                    and ct1.avg_rating between %s and %s
                    and ct1.date_of_birth is not null and ct1.date_of_birth <= CURDATE()
                    and ct2.date_of_birth is not null and ct2.date_of_birth <= CURDATE()
                    and ct1.worlwide_gross_income like '$%'
                    and ct1.worlwide_gross_income like '$%'
                    group by ct1.name_id , ct2.name_id """
        cursor.execute(query, (rmin,rmax))
        for row in cursor:
            result.append((row["nodo1"], row["nodo2"], row["peso"]))
        cursor.close()
        conn.close()
        return result
