"""
Importamos connection para la conexion con la bd

"""
import sqlite3
from app.db.connection import conexion_bd



def creacion_tabla():
    """Crea la tabla clientes si no existe"""
    conn = conexion_bd()
    cursor = conn.cursor()

    try:

        cursor.execute("""

                        CREATE TABLE IF NOT EXISTS clientes(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            nombre TEXT NOT NULL,
                            apellido TEXT NOT NULL,
                            correo TEXT NOT NULL,
                            telefono TEXT NOT NULL


                        )


                    """)

        conn.commit()

    except sqlite3.Error as e:
        print("No se a podido crear la tabla por el error: ",e)

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
