# Procesamiento del Lenguaje Natural
## Proyecto Final : Programación
## José Arturo Amaro Casillas 
## Ingeniería en Inteligencia Artificial

### Descripción
Un código de Python que mediante la realización de funciones poder calcular estadísticas acerca del análisis de un archivo txt y extraer estadísticas básicas de el mismo, como cantidad de palabras, sentimiento, cantidad de oraciones,etc.

## Estructura del Proyecto
```text
NPL basico/
│
├── main.py
├── auxiliar.py
├── procesamiento.py
├── analisis.py
└── Reporte.py
```

## ¿Cómo funciona?
- El usuario selecciona un archivo de texto (.txt).
- El programa lee y carga su contenido.
- El texto se limpia eliminando signos de puntuación y convirtiéndolo a minúsculas.
- Se tokeniza el texto y se eliminan las stop words.
- Se calculan estadísticas básicas como palabras, caracteres y oraciones.
- Se obtiene la diversidad léxica (TTR) y las 5 palabras más frecuentes.
- Se realiza un análisis de sentimiento utilizando diccionarios de palabras positivas y negativas.
- Finalmente, se genera un reporte con todos los resultados obtenidos.

## Estructura
| Archivo | Función |
|----------|-----------|
| `main.py` | Punto de entrada del programa. |
| `auxiliar.py` | Selección y lectura de archivos. |
| `procesamiento.py` | Limpieza, tokenización y eliminación de stop words. |
| `analisis.py` | Cálculo de métricas, frecuencias y sentimiento. |
| `Reporte.py` | Generación y presentación del reporte final. |

Autor: José Arturo Amaro Casillas
Programación
