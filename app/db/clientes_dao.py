"""
Importamos connection para la conexion con la bd

"""

import sqlite3
from app.db.connection import conexion_bd


def crear_cliente(nombre,apellido,correo,telefono):
    """Creacion de cliente"""
    conn = conexion_bd()
    cursor = conn.cursor()

    try:

        cursor.execute("""

                    INSERT INTO clientes(nombre,apellido,correo,telefono) VALUES
                        (?,?,?,?)


                    """,(nombre,apellido,correo,telefono))

        conn.commit()
        return True
    except sqlite3.Error as e:
        print("No se a podido crear al cliente, error: ", e)
        return False
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def obtener_clientes():
    """Cargar datos"""
    conn = conexion_bd()
    cursor = conn.cursor()

    try:

        cursor.execute("""

                    SELECT id,nombre,apellido,correo,telefono
                    FROM clientes

                    ORDER BY id DESC



                    """)


        return cursor.fetchall()

    except sqlite3.Error as e:
        print("No se a podido cargar los daots en el treeview, error: ",e)
        return []
    finally:

        if cursor:
            cursor.close()
        if conn:
            conn.close()


def eliminar_cliente(id_cliente):
    """Eliminacion de cliente"""

    conn = conexion_bd()
    cursor = conn.cursor()

    try:
        cursor.execute("""

                        DELETE FROM clientes
                        WHERE id = ?



                    """,(id_cliente,))

        conn.commit()
        return True
    except sqlite3.Error as e:
        print("No se a podido eliminar al cliente, error: ", e)
        return False
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def actualizar_cliente(id_cliente,nombre,apellido,correo,telefono):
    """Actualizar clientes"""

    conn = conexion_bd()
    cursor = conn.cursor()

    try:
        cursor.execute("""

                        UPDATE clientes
                        SET nombre = ? , apellido = ? , correo = ? , telefono = ?
                        WHERE id = ?


                    """,(nombre,apellido,correo,telefono,id_cliente))

        conn.commit()
        return True
    except sqlite3.Error as e:
        print("No se a podido actualizar el cliente, error: ", e)
        return False
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
