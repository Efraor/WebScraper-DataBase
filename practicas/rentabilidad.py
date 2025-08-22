import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

try:
    conn = sqlite3.connect("libros.db")
    print("Conexion exitosa a la base de datos")
except sqlite3.Error as e:
    print(f"Error al conectar :{e}")


query = """SELECT * 
from libros"""

df = pd.read_sql_query(query, conn)
