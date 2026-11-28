from typing import Dict, List, Optional

from interfaces import RepositorioBase
from models import Inscripcion


class InscripcionRepositorio(RepositorioBase[Inscripcion]):
    """Repositorio en memoria para la gestión de inscripciones."""

    def __init__(self) -> None:
        self.__inscripciones: Dict[str, Inscripcion] = {}

    def agregar(self, entidad: Inscripcion) -> None:
        """Agrega una nueva inscripción validando que no exista duplicado aprendiz-curso."""
        if not isinstance(entidad, Inscripcion):
            raise TypeError("La entidad debe ser una instancia de Inscripcion.")
        if entidad.id_inscripcion in self.__inscripciones:
            raise ValueError(
                f"El aprendiz '{entidad.aprendiz.nombre}' ({entidad.aprendiz.documento}) "
                f"ya se encuentra inscrito en el curso '{entidad.curso.nombre}' ({entidad.curso.codigo})."
            )
        self.__inscripciones[entidad.id_inscripcion] = entidad

    def obtener_por_id(self, id_entidad: str) -> Optional[Inscripcion]:
        """Busca y retorna una inscripción por su id compuesto, o None si no existe."""
        if not isinstance(id_entidad, str):
            raise TypeError("El identificador debe ser una cadena de texto.")
        return self.__inscripciones.get(id_entidad.strip())

    def listar_todos(self) -> List[Inscripcion]:
        """Retorna una lista con todas las inscripciones registradas."""
        return list(self.__inscripciones.values())

    def actualizar(self, entidad: Inscripcion) -> bool:
        """Actualiza una inscripción existente. Retorna True si se actualizó."""
        if not isinstance(entidad, Inscripcion):
            raise TypeError("La entidad debe ser una instancia de Inscripcion.")
        if entidad.id_inscripcion not in self.__inscripciones:
            return False
        self.__inscripciones[entidad.id_inscripcion] = entidad
        return True

    def eliminar(self, id_entidad: str) -> bool:
        """Elimina una inscripción por su identificador. Retorna True si se eliminó."""
        if not isinstance(id_entidad, str):
            raise TypeError("El identificador debe ser una cadena de texto.")
        clave = id_entidad.strip()
        if clave not in self.__inscripciones:
            return False
        del self.__inscripciones[clave]
        return True
