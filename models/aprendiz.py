from typing import Dict

from .persona import Persona


class Aprendiz(Persona):
    """Clase que representa a un aprendiz en el sistema académico."""

    def __init__(
        self,
        nombre: str,
        documento: str,
        edad: int,
        correo: str,
        telefono: str,
        direccion: str,
    ) -> None:
        super().__init__(nombre, documento, edad)
        self.__correo: str = ""
        self.__telefono: str = ""
        self.__direccion: str = ""

        self.correo = correo
        self.telefono = telefono
        self.direccion = direccion

    @property
    def correo(self) -> str:
        """Retorna el correo electrónico de contacto del aprendiz."""
        return self.__correo

    @correo.setter
    def correo(self, valor: str) -> None:
        """Valida y asigna el correo electrónico del aprendiz."""
        if not isinstance(valor, str):
            raise TypeError("El correo debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("El correo no puede estar vacío.")
        parte_local, separador, dominio = valor_limpio.partition("@")
        if (
            not separador
            or not parte_local
            or not dominio
            or "." not in dominio
            or " " in valor_limpio
        ):
            raise ValueError("El formato del correo electrónico no es válido.")
        self.__correo = valor_limpio

    @property
    def telefono(self) -> str:
        """Retorna el número de teléfono de contacto del aprendiz."""
        return self.__telefono

    @telefono.setter
    def telefono(self, valor: str) -> None:
        """Valida y asigna el número de teléfono del aprendiz."""
        if not isinstance(valor, str):
            raise TypeError("El teléfono debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("El teléfono no puede estar vacío.")
        caracteres_validos = set("0123456789+-() ")
        if not all(c in caracteres_validos for c in valor_limpio) or not any(
            c.isdigit() for c in valor_limpio
        ):
            raise ValueError("El teléfono contiene caracteres no válidos.")
        self.__telefono = valor_limpio

    @property
    def direccion(self) -> str:
        """Retorna la dirección de residencia del aprendiz."""
        return self.__direccion

    @direccion.setter
    def direccion(self, valor: str) -> None:
        """Valida y asigna la dirección de residencia del aprendiz."""
        if not isinstance(valor, str):
            raise TypeError("La dirección debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("La dirección no puede estar vacía.")
        self.__direccion = valor_limpio

    @property
    def datos_contacto(self) -> Dict[str, str]:
        """Retorna un diccionario con los datos de contacto del aprendiz."""
        return {
            "correo": self.__correo,
            "telefono": self.__telefono,
            "direccion": self.__direccion,
        }

    def obtener_rol(self) -> str:
        """Retorna el rol del aprendiz en el sistema."""
        return "Aprendiz"

    def mostrar_informacion(self) -> str:
        """Retorna la información completa formateada del aprendiz."""
        return (
            f"[{self.obtener_rol()}] "
            f"Nombre: {self.nombre} | "
            f"Documento: {self.documento} | "
            f"Edad: {self.edad} | "
            f"Correo: {self.correo} | "
            f"Teléfono: {self.telefono} | "
            f"Dirección: {self.direccion}"
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()

    def __repr__(self) -> str:
        return (
            f"Aprendiz(nombre={self.nombre!r}, documento={self.documento!r}, "
            f"edad={self.edad!r}, correo={self.correo!r}, "
            f"telefono={self.telefono!r}, direccion={self.direccion!r})"
        )
