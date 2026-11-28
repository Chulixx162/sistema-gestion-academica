from abc import ABC, abstractmethod


class Modalidad(ABC):
    """Estrategia base abstracta para las modalidades de formación de un curso."""

    @abstractmethod
    def obtener_tipo(self) -> str:
        """Retorna el nombre de la modalidad."""

    @abstractmethod
    def obtener_descripcion(self) -> str:
        """Retorna los detalles y características de la modalidad."""

    def validar_duracion(self, duracion_horas: int) -> None:
        """Valida si la duración en horas es compatible con la modalidad."""
        if isinstance(duracion_horas, bool) or not isinstance(duracion_horas, int):
            raise TypeError("La duración en horas debe ser un número entero.")
        if duracion_horas <= 0:
            raise ValueError("La duración en horas debe ser mayor a cero.")


class FormacionTitulada(Modalidad):
    """Modalidad orientada a programas de formación titulada (técnico, tecnólogo, etc.)."""

    def __init__(self, nivel: str = "Tecnólogo") -> None:
        if not isinstance(nivel, str) or not nivel.strip():
            raise ValueError("El nivel de formación titulada no puede estar vacío.")
        self.__nivel = nivel.strip()

    @property
    def nivel(self) -> str:
        """Retorna el nivel de la formación titulada."""
        return self.__nivel

    def obtener_tipo(self) -> str:
        return "Formación Titulada"

    def obtener_descripcion(self) -> str:
        return f"Programa de formación titulada de nivel {self.__nivel}."


class FormacionComplementaria(Modalidad):
    """Modalidad orientada a cursos cortos de actualización o capacitación específica."""

    def __init__(self, certificacion: str = "Certificado de aprobación") -> None:
        if not isinstance(certificacion, str) or not certificacion.strip():
            raise ValueError("El tipo de certificación no puede estar vacío.")
        self.__certificacion = certificacion.strip()

    @property
    def certificacion(self) -> str:
        """Retorna el tipo de certificación otorgada."""
        return self.__certificacion

    def obtener_tipo(self) -> str:
        return "Formación Complementaria"

    def obtener_descripcion(self) -> str:
        return f"Curso de formación complementaria ({self.__certificacion})."
