import math
from typing import List, Optional, Protocol, Sequence, Union, runtime_checkable

from .aprendiz import Aprendiz
from .curso import Curso


@runtime_checkable
class InscripcionProtocol(Protocol):
    """Contrato estructural para desacoplar Calificacion de la clase Inscripcion."""

    @property
    def curso(self) -> Curso: ...

    @property
    def aprendiz(self) -> Aprendiz: ...


class Calificacion:
    """Representa el registro de calificaciones de una inscripción (curso y aprendiz)."""

    NOTA_MINIMA: float = 0.0
    NOTA_MAXIMA: float = 5.0
    NOTA_APROBACION: float = 3.0
    MINIMO_CALIFICACIONES: int = 3

    def __init__(
        self,
        curso: Curso,
        aprendiz: Aprendiz,
        notas: Optional[Sequence[Union[int, float]]] = None,
        inscripcion: Optional[InscripcionProtocol] = None,
    ) -> None:
        if not isinstance(curso, Curso):
            raise TypeError("El curso debe ser una instancia de Curso.")
        if not isinstance(aprendiz, Aprendiz):
            raise TypeError("El aprendiz debe ser una instancia de Aprendiz.")
        if inscripcion is not None:
            if not isinstance(inscripcion, InscripcionProtocol):
                raise TypeError(
                    "La inscripción debe exponer los atributos 'curso' y 'aprendiz'."
                )
            if (
                inscripcion.curso.codigo != curso.codigo
                or inscripcion.aprendiz.documento != aprendiz.documento
            ):
                raise ValueError(
                    "La inscripción no coincide con el curso y aprendiz indicados."
                )

        self.__curso: Curso = curso
        self.__aprendiz: Aprendiz = aprendiz
        self.__inscripcion: Optional[InscripcionProtocol] = inscripcion
        self.__notas: List[float] = []

        if notas is not None:
            if isinstance(notas, (str, bytes)):
                raise TypeError("Las notas deben enviarse en una secuencia numérica.")
            for nota in notas:
                self.agregar_nota(nota)

    @classmethod
    def desde_inscripcion(
        cls,
        inscripcion: InscripcionProtocol,
        notas: Optional[Sequence[Union[int, float]]] = None,
    ) -> "Calificacion":
        """Crea una calificación directamente a partir de un objeto inscripción."""
        if not isinstance(inscripcion, InscripcionProtocol):
            raise TypeError(
                "La inscripción debe exponer los atributos 'curso' y 'aprendiz'."
            )
        return cls(
            curso=inscripcion.curso,
            aprendiz=inscripcion.aprendiz,
            notas=notas,
            inscripcion=inscripcion,
        )

    @staticmethod
    def generar_id_inscripcion(codigo_curso: str, documento_aprendiz: str) -> str:
        """Genera el identificador único compuesto de una inscripción."""
        if not isinstance(codigo_curso, str) or not codigo_curso.strip():
            raise ValueError("El código del curso no puede estar vacío.")
        if not isinstance(documento_aprendiz, str) or not documento_aprendiz.strip():
            raise ValueError("El documento del aprendiz no puede estar vacío.")
        return f"{codigo_curso.strip()}:{documento_aprendiz.strip()}"

    @classmethod
    def validar_nota(cls, valor: Union[int, float]) -> float:
        """Valida que una nota sea numérica y esté estrictamente entre 0.0 y 5.0."""
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("La nota debe ser un valor numérico.")
        nota = float(valor)
        if not math.isfinite(nota):
            raise ValueError("La nota debe ser un número finito.")
        if nota < cls.NOTA_MINIMA or nota > cls.NOTA_MAXIMA:
            raise ValueError(
                f"La nota debe estar entre {cls.NOTA_MINIMA} y {cls.NOTA_MAXIMA}."
            )
        return nota

    @property
    def id_inscripcion(self) -> str:
        """Retorna el identificador único de la inscripción vinculada."""
        return self.generar_id_inscripcion(
            self.__curso.codigo, self.__aprendiz.documento
        )

    @property
    def curso(self) -> Curso:
        """Retorna el curso vinculado a la inscripción."""
        return self.__curso

    @property
    def aprendiz(self) -> Aprendiz:
        """Retorna el aprendiz vinculado a la inscripción."""
        return self.__aprendiz

    @property
    def inscripcion(self) -> Optional[InscripcionProtocol]:
        """Retorna la referencia al objeto inscripción si fue suministrado."""
        return self.__inscripcion

    @property
    def notas(self) -> List[float]:
        """Retorna una copia de la lista de calificaciones registradas."""
        return list(self.__notas)

    @property
    def cantidad_notas(self) -> int:
        """Retorna la cantidad de calificaciones registradas."""
        return len(self.__notas)

    def tiene_minimo_notas(self) -> bool:
        """Indica si ya cuenta con al menos 3 calificaciones registradas."""
        return len(self.__notas) >= self.MINIMO_CALIFICACIONES

    def agregar_nota(self, nota: Union[int, float]) -> None:
        """Agrega una nueva nota validada a la inscripción."""
        nota_valida = self.validar_nota(nota)
        self.__notas.append(nota_valida)

    def modificar_nota(self, indice: int, nueva_nota: Union[int, float]) -> None:
        """Modifica una nota existente por su índice (base 0)."""
        if isinstance(indice, bool) or not isinstance(indice, int):
            raise TypeError("El índice de la nota debe ser un número entero.")
        if indice < 0 or indice >= len(self.__notas):
            raise IndexError(
                f"Índice de calificación fuera de rango (0 a {len(self.__notas) - 1})."
            )
        self.__notas[indice] = self.validar_nota(nueva_nota)

    def calcular_promedio(self) -> float:
        """Calcula el promedio redondeado a 2 decimales (requiere mínimo 3 notas)."""
        if not self.tiene_minimo_notas():
            raise ValueError(
                f"Se requieren al menos {self.MINIMO_CALIFICACIONES} calificaciones "
                "para calcular el promedio."
            )
        return round(sum(self.__notas) / len(self.__notas), 2)

    def determinar_estado(self) -> str:
        """Determina si el aprendiz está Aprobado (>= 3.0) o Reprobado (< 3.0)."""
        promedio = self.calcular_promedio()
        return "Aprobado" if promedio >= self.NOTA_APROBACION else "Reprobado"

    def mostrar_informacion(self) -> str:
        """Retorna un resumen legible de las calificaciones, promedio y estado."""
        notas_str = ", ".join(f"{n:.2f}" for n in self.__notas) if self.__notas else "Sin notas"
        if self.tiene_minimo_notas():
            promedio_str = f"{self.calcular_promedio():.2f}"
            estado_str = self.determinar_estado()
        else:
            promedio_str = "Pendiente"
            estado_str = (
                f"Pendiente ({self.cantidad_notas}/{self.MINIMO_CALIFICACIONES} notas)"
            )
        return (
            f"Curso: [{self.__curso.codigo}] {self.__curso.nombre} | "
            f"Aprendiz: {self.__aprendiz.nombre} ({self.__aprendiz.documento}) | "
            f"Notas: [{notas_str}] | "
            f"Promedio: {promedio_str} | "
            f"Estado: {estado_str}"
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()

    def __repr__(self) -> str:
        return (
            f"Calificacion(curso={self.__curso.codigo!r}, "
            f"aprendiz={self.__aprendiz.documento!r}, notas={self.__notas!r})"
        )
