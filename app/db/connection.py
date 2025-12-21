"""

Importamos sqlite3 para la base de datos

"""

import sqlite3 as sql




def conexion_bd():
    """Hace la conexion a la base de datos"""
    try:

        return sql.connect("data/clientes.db")
    except sql.Error as e:
        print("No se ha podido conectar a la base de datos: ",e)
