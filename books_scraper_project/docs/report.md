Report - Books Scraper Project
1. Flujo del proyecto

El proyecto se divide en tres partes principales:

1️⃣ Scraping (scraper.py)

Se recorre todo el sitio Books to Scrape
 para obtener información de libros:

    Título

    Categoría

    Precio

    Estrellas

    Descripción

    Enlace al libro

Para cada libro, se obtiene la lista de autores usando la Google Books API.

Cada libro se guarda en un archivo JSONL (libros.jsonl), donde cada línea es un diccionario con la información del libro.

2️⃣ Base de datos (database.py y insert_data.py)

Se crea una base de datos SQLite libros.db con tres tablas:

libros → información general de cada libro

autores → lista de autores

libro_autor → relación muchos a muchos entre libros y autores

Los datos del JSONL se insertan en la base de datos mediante funciones modulares:

insertar_libro()

insertar_autores()

insertar_desde_jsonl()

3️⃣ Consultas y análisis (queries.py / Notebook)

Se pueden realizar consultas SQL para obtener estadísticas o análisis del dataset.

Ejemplos de análisis posibles:

Libros por categoría

Autores con más libros

Promedio de estrellas por categoría

Precio promedio por categoría