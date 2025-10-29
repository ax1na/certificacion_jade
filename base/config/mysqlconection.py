# Importamos la librería pymysql para interactuar con MySQL
import pymysql.cursors

# Esta clase proporciona una instancia para conectarse a la base de datos MySQL


class MySQLConnection:
    def __init__(self, db):
        # Configuración de la conexión, se pueden ajustar el usuario, la contraseña y otros parámetros según sea necesario
        connection = pymysql.connect(host='localhost', 
                                    user='root',      
                                    password='root',  
                                    db='certificacion_jade_rojas',           
                                    charset='utf8mb4',  
                                    cursorclass=pymysql.cursors.DictCursor,
                                    autocommit=True)  
        self.connection = connection

    def query_db(self, query, data=None):
        with self.connection.cursor() as cursor:
            try:
                if data:
                    print("Running Query:", cursor.mogrify(query, data))
                cursor.execute(query, data)

                if query.lower().find("insert") >= 0:
                    self.connection.commit()
                    return cursor.lastrowid

                elif query.lower().find("select") >= 0:
                    result = cursor.fetchall()
                    return result

                else:
                    self.connection.commit()
            except Exception as e:
                print("Something went wrong", e)
                return False
            finally:
                pass

def connectToMySQL(db):
    return MySQLConnection(db)
