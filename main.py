from auxiliar import seleccionar_archivo
from auxiliar import cargar_texto
from Reporte import generar_reporte

def principal():

    ruta = seleccionar_archivo(titulo="Seleccione un archivo",tipos_archivo=[("Archivos de texto", "*.txt")])

    if ruta:
        texto = cargar_texto(ruta)
        generar_reporte(texto)

    else:

        print("No seleccionaste ningún archivo.")

if __name__ == "__main__":
    principal()
