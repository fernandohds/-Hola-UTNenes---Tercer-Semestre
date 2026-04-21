import os
from catalogo_peliculas.dominio.pelicula import Pelicula


class CatalogoPeliculas:
    ruta_archivo = "peliculas.txt"

    @staticmethod
    def agregar_pelicula(pelicula: Pelicula):
        with open(CatalogoPeliculas.ruta_archivo, "a", encoding="utf-8") as archivo:
            archivo.write(pelicula._nombre + "\n")

    @staticmethod
    def listar_peliculas():
        if not os.path.exists(CatalogoPeliculas.ruta_archivo):
            print("\nNo hay peliculas cargadas.\n")
            return

        with open(CatalogoPeliculas.ruta_archivo, "r", encoding="utf-8") as archivo:
            print("\nListado de peliculas:")
            print("----------------------")
            for linea in archivo:
                print(linea.strip())

    @staticmethod
    def eliminar():
        if os.path.exists(CatalogoPeliculas.ruta_archivo):
            os.remove(CatalogoPeliculas.ruta_archivo)
            print("\nArchivo eliminado.\n")
        else:
            print("\nEl archivo no existe.\n")