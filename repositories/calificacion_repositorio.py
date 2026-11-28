from typing import Dict, List, Optional

from interfaces.repositorio_base import RepositorioBase
from models.calificacion import Calificacion


class CalificacionRepositorio(RepositorioBase[Calificacion]):
    """Repositorio temporal en memoria para gestionar calificaciones por inscripción."""

    def __init__(self) -> None:
        self.__calificaciones: Dict[str, Calificacion] = {}

    def agregar(self, entidad: Calificacion) -> None:
        """Agrega un registro de calificaciones vinculado a una inscripción."""
        if not isinstance(entidad, Calificacion):
            raise TypeError("La entidad debe ser una instancia de Calificacion.")
        if entidad.id_inscripcion in self.__calificaciones:
            raise ValueError(
                "Ya existe un registro de calificaciones para la inscripción "
                f"'{entidad.id_inscripcion}'."
            )
        self.__calificaciones[entidad.id_inscripcion] = entidad

    def obtener_por_id(self, id_entidad: str) -> Optional[Calificacion]:
        """Busca un registro de calificaciones por el identificador de inscripción."""
        if not isinstance(id_entidad, str):
            raise TypeError("El identificador de inscripción debe ser una cadena de texto.")
        return self.__calificaciones.get(id_entidad.strip())

    def obtener_por_inscripcion(
        self, codigo_curso: str, documento_aprendiz: str
    ) -> Optional[Calificacion]:
        """Busca el registro de calificaciones por código de curso y documento del aprendiz."""
        id_inscripcion = Calificacion.generar_id_inscripcion(
            codigo_curso, documento_aprendiz
        )
        return self.obtener_por_id(id_inscripcion)

    def listar_por_curso(self, codigo_curso: str) -> List[Calificacion]:
        """Retorna todas las calificaciones registradas en un curso específico."""
        if not isinstance(codigo_curso, str) or not codigo_curso.strip():
            raise ValueError("El código del curso no puede estar vacío.")
        codigo_limpio = codigo_curso.strip()
        return [
            cal
            for cal in self.__calificaciones.values()
            if cal.curso.codigo == codigo_limpio
        ]

    def listar_por_aprendiz(self, documento_aprendiz: str) -> List[Calificacion]:
        """Retorna todas las calificaciones registradas para un aprendiz específico."""
        if not isinstance(documento_aprendiz, str) or not documento_aprendiz.strip():
            raise ValueError("El documento del aprendiz no puede estar vacío.")
        doc_limpio = documento_aprendiz.strip()
        return [
            cal
            for cal in self.__calificaciones.values()
            if cal.aprendiz.documento == doc_limpio
        ]

    def listar_todos(self) -> List[Calificacion]:
        """Retorna todos los registros de calificaciones almacenados."""
        return list(self.__calificaciones.values())

    def actualizar(self, entidad: Calificacion) -> bool:
        """Actualiza un registro de calificaciones existente."""
        if not isinstance(entidad, Calificacion):
            raise TypeError("La entidad debe ser una instancia de Calificacion.")
        if entidad.id_inscripcion not in self.__calificaciones:
            return False
        self.__calificaciones[entidad.id_inscripcion] = entidad
        return True

    def eliminar(self, id_entidad: str) -> bool:
        """Elimina un registro de calificaciones por identificador de inscripción."""
        if not isinstance(id_entidad, str):
            raise TypeError("El identificador de inscripción debe ser una cadena de texto.")
        id_limpio = id_entidad.strip()
        if id_limpio in self.__calificaciones:
            del self.__calificaciones[id_limpio]
            return True
        return False
