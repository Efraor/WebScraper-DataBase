from database import conectar_db
import sqlite3

# ------------------------------
# Función 1: Insertar un libro en la tabla 'libros'
# ------------------------------
def insertar_libro(cursor, conn, libro_dict):
    """
    Inserta un libro en la tabla 'libros'.
    Si ya existe (por enlace), no lo inserta de nuevo.

    Parámetros:
        cursor: Cursor SQLite.
        conn: Conexión SQLite.
        libro_dict (dict): Diccionario con información del libro.

    Retorna:
        int: ID del libro insertado o existente.
    """
    cursor.execute("""
        INSERT OR IGNORE INTO libros (titulo, categoria, precio, estrellas, descripcion, enlace)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        libro_dict["Titulo"],
        libro_dict["Categoria"],
        libro_dict["Precio"],
        libro_dict["Estrellas"],
        libro_dict["Descripcion"],
        libro_dict["Enlace"]
    ))
    conn.commit()  # Guardar cambios

    # Obtener id del libro (nuevo o existente)
    cursor.execute("SELECT id FROM libros WHERE enlace=?", (libro_dict["Enlace"],))
    return cursor.fetchone()[0]


# ------------------------------
# Función 2: Insertar autores y relación libro-autor
# ------------------------------
def insertar_autores(cursor, conn, libro_id, autores):
    """
    Inserta autores en la tabla 'autores' y crea la relación libro-autor.
    Si el autor o la relación ya existe, no se duplican.

    Parámetros:
        cursor: Cursor SQLite.
        conn: Conexión SQLite.
        libro_id (int): ID del libro.
        autores (list): Lista de nombres de autores.
    """
    for autor in autores:
        # Insertar autor si no existe
        cursor.execute("INSERT OR IGNORE INTO autores (nombre) VALUES (?)", (autor,))
        conn.commit()  # Guardar cambios

        # Obtener id del autor
        cursor.execute("SELECT id FROM autores WHERE nombre=?", (autor,))
        autor_id = cursor.fetchone()[0]

        # Insertar relación libro-autor
        cursor.execute("INSERT OR IGNORE INTO libro_autor (libro_id, autor_id) VALUES (?, ?)", (libro_id, autor_id))
        conn.commit()


# ------------------------------
# Función 3: Insertar libros desde un archivo JSONL
# ------------------------------
def insertar_desde_jsonl(json_file, conn, cursor):
    """
    Lee un archivo JSONL con libros y los inserta en la base de datos.

    Parámetros:
        json_file (str): Ruta del archivo JSONL.
        conn: Conexión SQLite.
        cursor: Cursor SQLite.
    """
    import json, os

    if not os.path.exists(json_file):
        raise FileNotFoundError(f"No se encontró el archivo {json_file}")

    with open(json_file, "r", encoding="utf-8") as f:
        for linea in f:
            try:
                libro_dict = json.loads(linea.strip())
                libro_id = insertar_libro(cursor, conn, libro_dict)
                insertar_autores(cursor, conn, libro_id, libro_dict["Autores"])
            except json.JSONDecodeError:
                print("Error decodificando una línea, se saltará")
                continue

    print("✅ Todos los libros y autores han sido insertados en SQLite.")

