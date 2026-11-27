from abc import ABC, abstractmethod


class Persona(ABC):
    """Clase abstracta base que representa una persona en el sistema académico."""

    def __init__(self, nombre: str, documento: str, edad: int) -> None:
        self.__nombre: str = ""
        self.__documento: str = ""
        self.__edad: int = 0

        self.nombre = nombre
        self.documento = documento
        self.edad = edad

    @property
    def nombre(self) -> str:
        """Retorna el nombre de la persona."""
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Valida y asigna el nombre de la persona."""
        if not isinstance(valor, str):
            raise TypeError("El nombre debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = valor_limpio

    @property
    def documento(self) -> str:
        """Retorna el documento de identidad de la persona."""
        return self.__documento

    @documento.setter
    def documento(self, valor: str) -> None:
        """Valida y asigna el documento de identidad."""
        if not isinstance(valor, str):
            raise TypeError("El documento debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("El documento no puede estar vacío.")
        self.__documento = valor_limpio

    @property
    def edad(self) -> int:
        """Retorna la edad de la persona."""
        return self.__edad

    @edad.setter
    def edad(self, valor: int) -> None:
        """Valida y asigna la edad de la persona."""
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError("La edad debe ser un número entero.")
        if valor < 0 or valor > 120:
            raise ValueError("La edad debe estar entre 0 y 120 años.")
        self.__edad = valor

    @abstractmethod
    def mostrar_informacion(self) -> str:
        """Retorna la información formateada de la persona."""

    @abstractmethod
    def obtener_rol(self) -> str:
        """Retorna el rol que desempeña la persona en el sistema."""
