from typing import Optional

from .modalidad import Modalidad
from .persona import Persona


class Curso:
    """Representa un curso académico con modalidad extensible y profesor responsable."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        descripcion: str,
        duracion_horas: int,
        modalidad: Modalidad,
        profesor_responsable: Optional[Persona] = None,
    ) -> None:
        self.__codigo: str = ""
        self.__nombre: str = ""
        self.__descripcion: str = ""
        self.__duracion_horas: int = 0
        self.__modalidad: Modalidad
        self.__profesor_responsable: Optional[Persona] = None

        self.codigo = codigo
        self.nombre = nombre
        self.descripcion = descripcion
        self.modalidad = modalidad
        self.duracion_horas = duracion_horas
        self.profesor_responsable = profesor_responsable

    @property
    def codigo(self) -> str:
        """Retorna el código identificador del curso."""
        return self.__codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("El código del curso debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("El código del curso no puede estar vacío.")
        self.__codigo = valor_limpio

    @property
    def nombre(self) -> str:
        """Retorna el nombre del curso."""
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("El nombre del curso debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("El nombre del curso no puede estar vacío.")
        self.__nombre = valor_limpio

    @property
    def descripcion(self) -> str:
        """Retorna la descripción del curso."""
        return self.__descripcion

    @descripcion.setter
    def descripcion(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("La descripción del curso debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("La descripción del curso no puede estar vacía.")
        self.__descripcion = valor_limpio

    @property
    def duracion_horas(self) -> int:
        """Retorna la duración en horas del curso."""
        return self.__duracion_horas

    @duracion_horas.setter
    def duracion_horas(self, valor: int) -> None:
        self.__modalidad.validar_duracion(valor)
        self.__duracion_horas = valor

    @property
    def modalidad(self) -> Modalidad:
        """Retorna la estrategia de modalidad del curso."""
        return self.__modalidad

    @modalidad.setter
    def modalidad(self, valor: Modalidad) -> None:
        if not isinstance(valor, Modalidad):
            raise TypeError("La modalidad debe ser una instancia de Modalidad.")
        self.__modalidad = valor

    @property
    def profesor_responsable(self) -> Optional[Persona]:
        """Retorna el profesor responsable asignado al curso, o None si no tiene."""
        return self.__profesor_responsable

    @profesor_responsable.setter
    def profesor_responsable(self, valor: Optional[Persona]) -> None:
        if valor is not None and not isinstance(valor, Persona):
            raise TypeError("El profesor responsable debe ser una instancia de Persona o None.")
        self.__profesor_responsable = valor

    def asignar_profesor(self, profesor: Persona) -> None:
        """Asigna un profesor responsable al curso."""
        if not isinstance(profesor, Persona):
            raise TypeError("El profesor debe ser una instancia de Persona.")
        self.__profesor_responsable = profesor

    def mostrar_informacion(self) -> str:
        """Retorna una representación legible de la información del curso."""
        profesor = (
            self.__profesor_responsable.nombre
            if self.__profesor_responsable is not None
            else "Sin asignar"
        )
        return (
            f"[{self.__codigo}] {self.__nombre} | "
            f"Modalidad: {self.__modalidad.obtener_tipo()} | "
            f"Duración: {self.__duracion_horas}h | "
            f"Profesor: {profesor}"
        )
