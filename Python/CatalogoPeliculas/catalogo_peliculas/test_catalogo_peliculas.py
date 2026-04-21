from catalogo_peliculas.dominio.pelicula import Pelicula
from catalogo_peliculas.servicio.catalogo_peliculas import CatalogoPeliculas


def mostrar_menu():
    print("\nCatalogo de Peliculas")
    print("1. Agregar pelicula")
    print("2. Listar peliculas")
    print("3. Eliminar archivo de peliculas")
    print("4. Salir")


def ejecutar_app():
    opcion = None

    while opcion != 4:
        mostrar_menu()

        try:
            opcion = int(input("Elige una opcion: "))
        except ValueError:
            print("Ingresa un numero valido.")
            continue

        if opcion == 1:
            nombre = input("Ingresa el nombre de la pelicula: ")
            pelicula = Pelicula(nombre)
            CatalogoPeliculas.agregar_pelicula(pelicula)

        elif opcion == 2:
            CatalogoPeliculas.listar_peliculas()

        elif opcion == 3:
            CatalogoPeliculas.eliminar()

        elif opcion == 4:
            print("Saliendo del programa.")

        else:
            print("Opcion  no valida.")


if __name__ == "__main__":
    ejecutar_app()