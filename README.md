# Resumen de noticias de México por estado

Proyecto independiente: resume las noticias más recientes del estado de México que pida el usuario. Cubre toda la República Mexicana, los 32 estados.

No depende de ningún otro proyecto.

## Cómo usarlo

```bash
python3 noticias.py
```

El programa te preguntará el estado. También puedes pasarlo directo:

```bash
python3 noticias.py --estado "Jalisco"
python3 noticias.py --estado "Yucatán" --cantidad 3
python3 noticias.py --listar
```

## Qué hace

1. Busca noticias recientes del estado elegido en Google News (RSS, en español, México).
2. Muestra un resumen con las 5 noticias principales por defecto:
   - Título
   - Fuente y fecha
   - Resumen corto
   - Enlace a la nota completa

No guarda claves ni datos personales. Solo usa la biblioteca estándar de Python, sin dependencias externas.

## Estados disponibles

Los 32 estados están en `estados.json`: Aguascalientes, Baja California, Baja California Sur, Campeche, Chiapas, Chihuahua, Ciudad de México, Coahuila, Colima, Durango, Guanajuato, Guerrero, Hidalgo, Jalisco, México, Michoacán, Morelos, Nayarit, Nuevo León, Oaxaca, Puebla, Querétaro, Quintana Roo, San Luis Potosí, Sinaloa, Sonora, Tabasco, Tamaulipas, Tlaxcala, Veracruz, Yucatán y Zacatecas.

## Archivos

- `noticias.py` — programa principal.
- `estados.json` — lista de los 32 estados.
- `requirements.txt` — sin dependencias externas.
- `.gitignore` — archivos de Python a ignorar.
