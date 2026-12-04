import psycopg2
from psycopg2 import Error

# ==========================================
# CONFIGURACIÓN DE CONEXIÓN
# ==========================================
DB_CONFIG = {
    "host": "localhost",
    "port": "5432",
    "database": "inventario_db",
    "user": "postgres",
    "password": "1234"  # Cambia por tu contraseña real
}

def obtener_conexion():
    """Crea y retorna una conexión a la base de datos PostgreSQL."""
    try:
        conexion = psycopg2.connect(**DB_CONFIG)
        return conexion
    except Error as e:
        print(f"Error al conectar a PostgreSQL: {e}")
        return None

# ==========================================
# OPERACIONES CRUD - TABLA CLIENTES
# ==========================================

def obtener_clientes():
    """Retorna una lista con todos los clientes registrados."""
    conexion = obtener_conexion()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id, documento, nombre, correo, telefono, ciudad FROM clientes ORDER BY id;"
        )
        clientes = cursor.fetchall()
        return clientes
    except Error as e:
        print(f"Error al obtener clientes: {e}")
        return []
    finally:
        cursor.close()
        conexion.close()

def obtener_cliente_por_id(cliente_id):
    """Retorna un cliente específico buscado por su ID."""
    conexion = obtener_conexion()
    if conexion is None:
        return None
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id, documento, nombre, correo, telefono, ciudad FROM clientes WHERE id = %s;",
            (cliente_id,)
        )
        cliente = cursor.fetchone()
        return cliente
    except Error as e:
        print(f"Error al obtener cliente: {e}")
        return None
    finally:
        cursor.close()
        conexion.close()

def crear_cliente(documento, nombre, correo, telefono, ciudad):
    """Inserta un nuevo cliente en la base de datos. Retorna True si fue exitoso."""
    conexion = obtener_conexion()
    if conexion is None:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            INSERT INTO clientes (documento, nombre, correo, telefono, ciudad)
            VALUES (%s, %s, %s, %s, %s);
            """,
            (documento, nombre, correo, telefono, ciudad)
        )
        conexion.commit()
        return True
    except Error as e:
        print(f"Error al crear cliente: {e}")
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()

def actualizar_cliente(cliente_id, documento, nombre, correo, telefono, ciudad):
    """Actualiza los datos de un cliente existente. Retorna True si fue exitoso."""
    conexion = obtener_conexion()
    if conexion is None:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            UPDATE clientes
            SET documento = %s, nombre = %s, correo = %s, telefono = %s, ciudad = %s
            WHERE id = %s;
            """,
            (documento, nombre, correo, telefono, ciudad, cliente_id)
        )
        conexion.commit()
        return True
    except Error as e:
        print(f"Error al actualizar cliente: {e}")
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()

def eliminar_cliente(cliente_id):
    """Elimina un cliente por su ID. Retorna True si fue exitoso."""
    conexion = obtener_conexion()
    if conexion is None:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM clientes WHERE id = %s;", (cliente_id,))
        conexion.commit()
        return True
    except Error as e:
        print(f"Error al eliminar cliente: {e}")
        conexion.rollback()
        return False
    finally:
        cursor.close()
        conexion.close()

# ==========================================
# PRUEBA RÁPIDA EN CONSOLA
# ==========================================
if __name__ == "__main__":
    print("=== Prueba de conexión ===")
    conn = obtener_conexion()
    if conn:
        print("Conexión exitosa a clientes_db.")
        conn.close()
    else:
        print("No se pudo conectar. Revisa DB_CONFIG.")

    print("\n=== Listado de clientes ===")
    clientes = obtener_clientes()
    if clientes:
        for c in clientes:
            print(f" ID: {c[0]} | Doc: {c[1]} | {c[2]} | {c[3]} | Ciudad: {c[5]}")
    else:
        print(" No hay clientes o no se pudo consultar.")