"""

Importamos sqlite3 para la base de datos

"""

import sqlite3 as sql
import os



def conexion_bd():
    """Conexion a la base de datos"""

    if not os.path.exists("data/"):
        os.makedirs("data")

    """Hace la conexion a la base de datos"""
    try:

        return sql.connect("data/clientes.db")
    except sql.Error as e:
        print("No se ha podido conectar a la base de datos: ",e)
