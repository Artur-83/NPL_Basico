from auxiliar import seleccionar_archivo
from auxiliar import cargar_texto
from Reporte import generar_reporte

ruta = seleccionar_archivo()

if ruta:

    texto = cargar_texto(ruta)

    generar_reporte(texto)

else:

    print("No seleccionaste ningún archivo.")