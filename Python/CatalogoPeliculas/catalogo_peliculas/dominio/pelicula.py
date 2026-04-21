class Pelicula:
    def __init__(self, nombre: str):
        self._nombre = nombre

    def __str__(self):
        return self._nombre