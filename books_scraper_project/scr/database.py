import sqlite3

#Conectar a la base de datos
def conectar_db(db_path="libros.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    return conn, cursor

def crear_tablas(cursor):
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS libros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        categoria TEXT,
        precio TEXT,
        estrellas TEXT,
        descripcion TEXT,
        enlace TEXT UNIQUE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS autores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT UNIQUE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS libro_autor (
        libro_id INTEGER,
        autor_id INTEGER,
        FOREIGN KEY (libro_id) REFERENCES libros(id),
        FOREIGN KEY (autor_id) REFERENCES autores(id),
        PRIMARY KEY (libro_id, autor_id)
    )
    """)

def cerrar_conexion(conn):
    conn.close()

