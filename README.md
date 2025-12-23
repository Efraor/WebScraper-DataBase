# Books Scraper Project

Proyecto de scraping y análisis para **Books to Scrape**. Recorre todas las categorías del sitio, enriquece los datos con autores desde Google Books y los guarda en SQLite para consultas y análisis en un notebook.

## Objetivo
- **Scraping completo** del sitio (todas las categorías, todos los libros).
- **Modelo relacional** con relación muchos-a-muchos entre libros y autores.
- **Consultas SQL** (básicas y avanzadas) + ejemplo de indexación.
- **Notebook** como entrega única con código, DDL/DML, consultas y análisis.

## Estructura del proyecto
```
books_scraper_project/
├─ NotebookScraping.ipynb   # Entregable principal
├─ README.md
├─ requirements.txt
├─ data/
│  ├─ libros.db             # Base SQLite
│  └─ raw/
│     └─ libros.jsonl        # Datos crudos (1 libro por línea)
├─ docs/
│  ├─ report.md
│  └─ uml_diagram.png
└─ scr/
   ├─ scraper.py             # Scraping + Google Books API
   ├─ database.py            # DDL (tablas)
   └─ insert_data.py         # DML (carga)
```

## Requisitos
- Python 3.9+
- Instalar dependencias:

```bash
pip install -r requirements.txt
```

### Variables de entorno
Se necesita una API key de Google Books.

**Opción 1 (shell):**
```bash
export GOOGLE_BOOKS_API_KEY="tu_api_key"
```

**Opción 2 (.env):**
Crear un archivo `.env` en la raíz del proyecto:
```env
GOOGLE_BOOKS_API_KEY=tu_api_key
```

> Sin esta clave, el scraper lanza un error al iniciar.

## Ejecución rápida
> Ejecutar desde la raíz de `books_scraper_project`.

### 1) Scraping completo a JSONL
```bash
python - <<'PY'
from scr.scraper import scrapear_libros

scrapear_libros("data/raw/libros.jsonl")
PY
```

### 2) Crear la base SQLite y cargar datos
```bash
python - <<'PY'
from scr.database import conectar_db, crear_tablas, cerrar_conexion
from scr.insert_data import insertar_desde_jsonl

conn, cursor = conectar_db("data/libros.db")
crear_tablas(cursor)
insertar_desde_jsonl("data/raw/libros.jsonl", conn, cursor)
cerrar_conexion(conn)
PY
```

## Notebook (entregable principal)
El notebook `NotebookScraping.ipynb` incluye:
- **Scraping** con BeautifulSoup.
- **Esquema SQL (DDL)** y carga de datos (DML).
- **Diagrama UML** (`docs/uml_diagram.png`).
- **5 consultas comentadas** y ejemplo de indexación.

## Esquema de base de datos (resumen)
- `libros`: id, título, categoría, precio, estrellas, descripción, enlace.
- `autores`: id, nombre.
- `libro_autor`: relación muchos-a-muchos.

## Datos generados
- `data/raw/libros.jsonl`: salida del scraper (1 JSON por línea).
- `data/libros.db`: base de datos SQLite lista para consultas.

## Documentación adicional
- Reporte del flujo del proyecto: `docs/report.md`.
- Diagrama UML: `docs/uml_diagram.png`.

---
Si querés automatizar todo en una sola corrida, podés ejecutar los pasos desde el notebook y validar resultados con las consultas.