from datetime import date, datetime
from enum import Enum
from typing import Optional, Union

from .aprendiz import Aprendiz
from .curso import Curso


class EstadoInscripcion(str, Enum):
    """Estados posibles de una inscripción en el sistema académico."""

    ACTIVA = "Activa"
    COMPLETADA = "Completada"
    CANCELADA = "Cancelada"


class Inscripcion:
    """Representa la inscripción de un aprendiz en un curso académico."""

    def __init__(
        self,
        aprendiz: Aprendiz,
        curso: Curso,
        fecha: Optional[date] = None,
        estado: Union[EstadoInscripcion, str] = EstadoInscripcion.ACTIVA,
    ) -> None:
        self.__aprendiz: Aprendiz
        self.__curso: Curso
        self.__fecha: date
        self.__estado: EstadoInscripcion

        self.aprendiz = aprendiz
        self.curso = curso
        self.fecha = date.today() if fecha is None else fecha
        self.estado = estado

    @property
    def id_inscripcion(self) -> str:
        """Retorna el identificador único compuesto por documento del aprendiz y código del curso."""
        return f"{self.__aprendiz.documento}_{self.__curso.codigo}"

    @property
    def aprendiz(self) -> Aprendiz:
        """Retorna el aprendiz asociado a la inscripción."""
        return self.__aprendiz

    @aprendiz.setter
    def aprendiz(self, valor: Aprendiz) -> None:
        if not isinstance(valor, Aprendiz):
            raise TypeError("El aprendiz debe ser una instancia de Aprendiz.")
        self.__aprendiz = valor

    @property
    def curso(self) -> Curso:
        """Retorna el curso asociado a la inscripción."""
        return self.__curso

    @curso.setter
    def curso(self, valor: Curso) -> None:
        if not isinstance(valor, Curso):
            raise TypeError("El curso debe ser una instancia de Curso.")
        self.__curso = valor

    @property
    def fecha(self) -> date:
        """Retorna la fecha de la inscripción."""
        return self.__fecha

    @fecha.setter
    def fecha(self, valor: date) -> None:
        if isinstance(valor, datetime):
            valor = valor.date()
        elif not isinstance(valor, date):
            raise TypeError("La fecha debe ser una instancia de datetime.date.")
        self.__fecha = valor

    @property
    def estado(self) -> EstadoInscripcion:
        """Retorna el estado actual de la inscripción."""
        return self.__estado

    @estado.setter
    def estado(self, valor: Union[EstadoInscripcion, str]) -> None:
        if isinstance(valor, EstadoInscripcion):
            self.__estado = valor
            return
        if isinstance(valor, str):
            valor_limpio = valor.strip().lower()
            for miembro in EstadoInscripcion:
                if miembro.value.lower() == valor_limpio or miembro.name.lower() == valor_limpio:
                    self.__estado = miembro
                    return
            estados_validos = ", ".join(e.value for e in EstadoInscripcion)
            raise ValueError(f"Estado inválido. Estados permitidos: {estados_validos}.")
        raise TypeError("El estado debe ser una instancia de EstadoInscripcion o str.")

    def mostrar_informacion(self) -> str:
        """Retorna una representación legible de la inscripción."""
        return (
            f"Inscripción [{self.id_inscripcion}] | "
            f"Aprendiz: {self.__aprendiz.nombre} ({self.__aprendiz.documento}) | "
            f"Curso: {self.__curso.nombre} ({self.__curso.codigo}) | "
            f"Fecha: {self.__fecha.isoformat()} | "
            f"Estado: {self.__estado.value}"
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()
