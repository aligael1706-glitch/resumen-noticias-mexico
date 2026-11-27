"""Resumen de noticias de México por estado.

Proyecto independiente: no usa código ni datos de ningún otro proyecto.
Cubre toda la República Mexicana (los 32 estados de estados.json).

Fuente: Google News RSS, en español y para México. Sin claves ni dependencias.

Uso:
    python3 noticias.py
    python3 noticias.py --estado "Jalisco"
    python3 noticias.py --estado "Yucatán" --cantidad 3
    python3 noticias.py --listar
"""

import argparse
import html
import json
import re
import unicodedata
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path


def cargar_estados():
    """Lee los 32 estados desde estados.json."""
    ruta = Path(__file__).with_name("estados.json")
    with open(ruta, encoding="utf-8") as archivo:
        return json.load(archivo)


def normalizar(texto):
    """Quita acentos y pasa a minúsculas para comparar nombres de estados."""
    texto = unicodedata.normalize("NFD", texto.lower().strip())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


def buscar_estado(pedido, estados):
    """Busca un estado por nombre, con o sin acentos, o por coincidencia parcial."""
    pedido_norm = normalizar(pedido)
    # Alias: "Estado de México" es el nombre oficial del estado "México".
    if pedido_norm == "estado de mexico":
        return "México"
    for estado in estados:
        if normalizar(estado) == pedido_norm:
            return estado
    for estado in estados:
        if pedido_norm in normalizar(estado):
            return estado
    return None


def limpiar_texto(texto):
    """Quita etiquetas HTML y deja el texto limpio."""
    texto = re.sub(r"<[^>]+>", " ", texto or "")
    return html.unescape(" ".join(texto.split()))


def buscar_noticias(estado, cantidad=5):
    """Busca noticias recientes del estado en Google News RSS."""
    # "México" es el estado, no el país: buscar "Estado de México" evita
    # que Google News devuelva noticias nacionales.
    termino = "Estado de México" if estado == "México" else estado
    consulta = urllib.parse.quote(f"{termino} México noticias")
    url = (
        "https://news.google.com/rss/search"
        f"?q={consulta}&hl=es-419&gl=MX&ceid=MX:es-419"
    )
    peticion = urllib.request.Request(url, headers={"User-Agent": "resumen-noticias-mexico"})
    with urllib.request.urlopen(peticion, timeout=20) as respuesta:
        raiz = ET.fromstring(respuesta.read())

    noticias = []
    for item in raiz.findall("./channel/item"):
        titulo = limpiar_texto(item.findtext("title", ""))
        # En Google News el título viene como "Título - Fuente".
        fuente = ""
        if " - " in titulo:
            titulo, fuente = titulo.rsplit(" - ", 1)
        descripcion = limpiar_texto(item.findtext("description", ""))
        noticias.append(
            {
                "titulo": titulo,
                "fuente": fuente or limpiar_texto(item.findtext("source", "")),
                "fecha": item.findtext("pubDate", ""),
                "resumen": descripcion,
                "enlace": item.findtext("link", ""),
            }
        )
        if len(noticias) >= cantidad:
            break
    return noticias


def mostrar_resumen(estado, noticias):
    """Imprime el resumen de noticias del estado."""
    print(f"\nResumen de noticias: {estado}\n")
    if not noticias:
        print("No encontré noticias recientes para ese estado. Intenta con otro nombre.")
        return
    for i, noticia in enumerate(noticias, 1):
        print(f"{i}. {noticia['titulo']}")
        if noticia["fuente"] or noticia["fecha"]:
            print(f"   {noticia['fuente']} — {noticia['fecha']}")
        if noticia["resumen"]:
            print(f"   {noticia['resumen']}")
        if noticia["enlace"]:
            print(f"   {noticia['enlace']}")
        print()


def main():
    parser = argparse.ArgumentParser(description="Resumen de noticias de México por estado.")
    parser.add_argument("--estado", help='Estado, por ejemplo: --estado "Jalisco"')
    parser.add_argument("--cantidad", type=int, default=5, help="Número de noticias (por defecto: 5)")
    parser.add_argument("--listar", action="store_true", help="Muestra los 32 estados disponibles")
    args = parser.parse_args()

    estados = cargar_estados()

    if args.listar:
        print("Estados de México:")
        for estado in estados:
            print(f"- {estado}")
        return

    estado = args.estado
    if not estado:
        print("Estados disponibles (escribe el nombre exacto o parte de él):")
        for nombre in estados:
            print(f"- {nombre}")
        estado = input("\n¿De qué estado quieres el resumen? ")

    estado_valido = buscar_estado(estado, estados)
    if not estado_valido:
        print(f"No encontré el estado '{estado}'. Usa --listar para ver los 32 estados.")
        return

    try:
        noticias = buscar_noticias(estado_valido, cantidad=args.cantidad)
    except Exception:
        print("No pude consultar las noticias en este momento. Inténtalo de nuevo.")
        return

    mostrar_resumen(estado_valido, noticias)


if __name__ == "__main__":
    main()
