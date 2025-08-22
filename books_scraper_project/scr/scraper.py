# 1. Importar todas las librerias correspondientes
#Scraping
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote
import time

import json # Procesamiento de datos
from dotenv import load_dotenv # Configuración / Seguridad
import os # Sistema / Archivos


# 2. Cargar clave de Google Books API desde .env
load_dotenv()
API_KEY = os.getenv("GOOGLE_BOOKS_API_KEY")

if not API_KEY:
    raise ValueError("⚠️ No se encontró GOOGLE_BOOKS_API_KEY en el archivo .env")

# 3. Busca autores de un libro a partir del título usando la API de Google Books.
def obtener_autor_por_titulo(titulo):
    try:
        titulo_codificado = quote(titulo)
        url_libro = f"https://www.googleapis.com/books/v1/volumes?q=intitle:{titulo_codificado}&key={API_KEY}"
        url_request = requests.get(url_libro)
        respuesta = url_request.json()

        if "items" in respuesta and respuesta["items"]:
            autores = respuesta["items"][0]["volumeInfo"].get("authors", [])
            return autores
        else:
            return ["Desconocido"]
    except Exception as e:
        return [str(e)]


# 4. Cargar libros ya guardados
def cargar_libros_existentes(output_file="libros.jsonl"):
    libros_existentes = set()
    if os.path.exists(output_file):
        with open(output_file, "r", encoding="utf-8") as f:
            for linea in f:
                try:
                    libro = json.loads(linea)
                    libros_existentes.add(libro["Enlace"])
                except json.JSONDecodeError:
                    continue
    return libros_existentes


# 5- Scraper principal
def scrapear_libros(output_file="libros.jsonl"):
    libros_existentes = cargar_libros_existentes(output_file)
    print(f"📚 Libros ya guardados: {len(libros_existentes)}")

        
    url_base = "https://books.toscrape.com"
    url_catalogue = "https://books.toscrape.com/catalogue/"

    # Abrir archivo de salida en modo append
    with open(output_file, "a", encoding="utf-8") as f:

        # Obtener lista de categorías
        response = requests.get(url_base)
        soup = BeautifulSoup(response.text, "html.parser")
        categorias = soup.find('div', class_="side_categories").find_all("a")
        categorias = [cat for cat in categorias if cat.get_text(strip=True) != 'Books']

        # Recorrer todas las categorías
        for categoria in categorias:
            categoria_nombre = categoria.get_text(strip=True)
            categoria_url = url_base + '/' + categoria['href']

            while True:
                response_cat = requests.get(categoria_url)
                soup_cat = BeautifulSoup(response_cat.content, "html.parser")

                libros = soup_cat.find_all('article', class_='product_pod')

                for libro in libros:
                    libro_url = libro.h3.a['href'].replace("../../../", '')
                    libro_url = url_catalogue + libro_url

                    # Saltar si ya está guardado
                    if libro_url in libros_existentes:
                        continue

                    titulo = libro.h3.a['title']
                    precio = libro.find('p', class_='price_color').get_text(strip=True)
                    estrellas = libro.find('p', class_='star-rating').get('class')[1]

                    response_book = requests.get(libro_url)
                    soup_book = BeautifulSoup(response_book.content, "html.parser")

                    tag = soup_book.find('div', id='product_description')
                    descripcion = tag.find_next_sibling('p').get_text(strip=True) if tag else "Sin descripcion"

                    # Obtener autores desde Google Books
                    autores = obtener_autor_por_titulo(titulo)
                    time.sleep(1)  # Evitar bloqueos al hacer un request

                    libro_dict = {
                        "Categoria": categoria_nombre,
                        "Titulo": titulo,
                        "Autores": autores,
                        "Precio": precio,
                        "Estrellas": estrellas,
                        "Descripcion": descripcion,
                        "Enlace": libro_url
                    }

                    # guarda un libro en el archivo, en formato JSON, y cada libro queda en su propia línea.
                    f.write(json.dumps(libro_dict, ensure_ascii=False) + "\n")
                    libros_existentes.add(libro_url)

                # Verificar si existe una siguente pagina
                next_button = soup_cat.find('li', class_='next')
                if next_button:
                    next_page = next_button.a['href']
                    categoria_url = "/".join(categoria_url.split("/")[:-1]) + "/" + next_page
                else:
                    print(f"✅ Categoría completada: {categoria_nombre}")
                    break
