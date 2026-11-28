from typing import List, Optional, Sequence, Union

from interfaces.repositorio_base import RepositorioBase
from interfaces.servicio_base import ServicioBase
from models.aprendiz import Aprendiz
from models.calificacion import Calificacion, InscripcionProtocol
from models.curso import Curso
from repositories.calificacion_repositorio import CalificacionRepositorio


class CalificacionServicio(ServicioBase[Calificacion]):
    """Servicio de lógica de negocio para gestionar calificaciones por inscripción."""

    def __init__(
        self, repositorio: Optional[RepositorioBase[Calificacion]] = None
    ) -> None:
        if repositorio is None:
            self.__repositorio: RepositorioBase[Calificacion] = (
                CalificacionRepositorio()
            )
        elif isinstance(repositorio, RepositorioBase):
            self.__repositorio = repositorio
        else:
            raise TypeError(
                "El repositorio debe ser una instancia de RepositorioBase."
            )

    def registrar(self, entidad: Calificacion) -> None:
        """Registra un objeto Calificacion validando que no exista duplicado."""
        if not isinstance(entidad, Calificacion):
            raise TypeError("La entidad debe ser una instancia de Calificacion.")
        if self.__repositorio.obtener_por_id(entidad.id_inscripcion) is not None:
            raise ValueError(
                "Ya existe un registro de calificaciones para la inscripción "
                f"'{entidad.id_inscripcion}'."
            )
        self.__repositorio.agregar(entidad)

    def registrar_calificaciones(
        self,
        curso: Curso,
        aprendiz: Aprendiz,
        notas: Sequence[Union[int, float]],
        inscripcion: Optional[InscripcionProtocol] = None,
    ) -> Calificacion:
        """Registra un conjunto de 3 o más calificaciones para una inscripción."""
        if isinstance(notas, (str, bytes)) or not isinstance(notas, Sequence):
            raise TypeError("Las notas deben enviarse en una secuencia numérica.")
        if len(notas) < Calificacion.MINIMO_CALIFICACIONES:
            raise ValueError(
                f"Debe registrar al menos {Calificacion.MINIMO_CALIFICACIONES} "
                "calificaciones por inscripción."
            )
        calificacion = Calificacion(
            curso=curso,
            aprendiz=aprendiz,
            notas=notas,
            inscripcion=inscripcion,
        )
        self.registrar(calificacion)
        return calificacion

    def registrar_nota(
        self,
        curso: Curso,
        aprendiz: Aprendiz,
        nota: Union[int, float],
        inscripcion: Optional[InscripcionProtocol] = None,
    ) -> Calificacion:
        """Registra una calificación individual en la inscripción (creándola si no existe)."""
        if not isinstance(curso, Curso):
            raise TypeError("El curso debe ser una instancia de Curso.")
        if not isinstance(aprendiz, Aprendiz):
            raise TypeError("El aprendiz debe ser una instancia de Aprendiz.")

        id_inscripcion = Calificacion.generar_id_inscripcion(
            curso.codigo, aprendiz.documento
        )
        calificacion = self.__repositorio.obtener_por_id(id_inscripcion)

        if calificacion is None:
            calificacion = Calificacion(
                curso=curso,
                aprendiz=aprendiz,
                notas=[nota],
                inscripcion=inscripcion,
            )
            self.__repositorio.agregar(calificacion)
        else:
            calificacion.agregar_nota(nota)
            self.__repositorio.actualizar(calificacion)

        return calificacion

    def modificar_nota(
        self,
        codigo_curso: str,
        documento_aprendiz: str,
        indice: int,
        nueva_nota: Union[int, float],
    ) -> Calificacion:
        """Modifica una nota existente de una inscripción según su índice (base 0)."""
        calificacion = self.consultar_por_inscripcion(codigo_curso, documento_aprendiz)
        if calificacion is None:
            raise ValueError(
                "No existen calificaciones registradas para el curso "
                f"'{codigo_curso}' y el aprendiz '{documento_aprendiz}'."
            )
        calificacion.modificar_nota(indice, nueva_nota)
        self.__repositorio.actualizar(calificacion)
        return calificacion

    def buscar_por_id(self, id_entidad: str) -> Optional[Calificacion]:
        """Busca un registro de calificaciones por identificador de inscripción."""
        if not isinstance(id_entidad, str):
            raise TypeError("El identificador debe ser una cadena de texto.")
        id_limpio = id_entidad.strip()
        if not id_limpio:
            raise ValueError("El identificador no puede estar vacío.")
        return self.__repositorio.obtener_por_id(id_limpio)

    def consultar_por_inscripcion(
        self, codigo_curso: str, documento_aprendiz: str
    ) -> Optional[Calificacion]:
        """Consulta el registro de calificaciones por curso y documento del aprendiz."""
        id_inscripcion = Calificacion.generar_id_inscripcion(
            codigo_curso, documento_aprendiz
        )
        return self.__repositorio.obtener_por_id(id_inscripcion)

    def consultar_por_curso(self, codigo_curso: str) -> List[Calificacion]:
        """Retorna todas las calificaciones registradas en un curso."""
        if not isinstance(codigo_curso, str) or not codigo_curso.strip():
            raise ValueError("El código del curso no puede estar vacío.")
        codigo_limpio = codigo_curso.strip()
        return [
            cal
            for cal in self.__repositorio.listar_todos()
            if cal.curso.codigo == codigo_limpio
        ]

    def consultar_por_aprendiz(self, documento_aprendiz: str) -> List[Calificacion]:
        """Retorna todas las calificaciones registradas para un aprendiz."""
        if not isinstance(documento_aprendiz, str) or not documento_aprendiz.strip():
            raise ValueError("El documento del aprendiz no puede estar vacío.")
        doc_limpio = documento_aprendiz.strip()
        return [
            cal
            for cal in self.__repositorio.listar_todos()
            if cal.aprendiz.documento == doc_limpio
        ]

    def calcular_promedio(self, codigo_curso: str, documento_aprendiz: str) -> float:
        """Calcula el promedio (2 decimales) de un aprendiz en un curso."""
        calificacion = self.consultar_por_inscripcion(codigo_curso, documento_aprendiz)
        if calificacion is None:
            raise ValueError(
                "No existen calificaciones registradas para el curso "
                f"'{codigo_curso}' y el aprendiz '{documento_aprendiz}'."
            )
        return calificacion.calcular_promedio()

    def obtener_estado(self, codigo_curso: str, documento_aprendiz: str) -> str:
        """Determina el estado académico (Aprobado/Reprobado) de una inscripción."""
        calificacion = self.consultar_por_inscripcion(codigo_curso, documento_aprendiz)
        if calificacion is None:
            raise ValueError(
                "No existen calificaciones registradas para el curso "
                f"'{codigo_curso}' y el aprendiz '{documento_aprendiz}'."
            )
        return calificacion.determinar_estado()

    def obtener_todos(self) -> List[Calificacion]:
        """Retorna todos los registros de calificaciones."""
        return self.__repositorio.listar_todos()

    def actualizar(self, entidad: Calificacion) -> bool:
        """Actualiza un registro de calificaciones existente."""
        if not isinstance(entidad, Calificacion):
            raise TypeError("La entidad debe ser una instancia de Calificacion.")
        return self.__repositorio.actualizar(entidad)

    def eliminar(self, id_entidad: str) -> bool:
        """Elimina un registro de calificaciones por su identificador de inscripción."""
        if not isinstance(id_entidad, str):
            raise TypeError("El identificador debe ser una cadena de texto.")
        id_limpio = id_entidad.strip()
        if not id_limpio:
            raise ValueError("El identificador no puede estar vacío.")
        return self.__repositorio.eliminar(id_limpio)
