from typing import Dict, List, Optional

from interfaces.repositorio_base import RepositorioBase
from models.profesor import Profesor


class ProfesorRepositorio(RepositorioBase[Profesor]):
    """Repositorio temporal en memoria para gestionar profesores por documento."""

    def __init__(self) -> None:
        self.__profesores: Dict[str, Profesor] = {}

    def agregar(self, entidad: Profesor) -> None:
        """Agrega un nuevo profesor al repositorio usando su documento como clave."""
        if not isinstance(entidad, Profesor):
            raise TypeError("La entidad debe ser una instancia de Profesor.")
        if entidad.documento in self.__profesores:
            raise ValueError(
                f"Ya existe un profesor registrado con el documento '{entidad.documento}'."
            )
        self.__profesores[entidad.documento] = entidad

    def obtener_por_id(self, id_entidad: str) -> Optional[Profesor]:
        """Busca y retorna un profesor por su documento, o None si no existe."""
        if not isinstance(id_entidad, str):
            raise TypeError("El documento debe ser una cadena de texto.")
        return self.__profesores.get(id_entidad.strip())

    def obtener_por_documento(self, documento: str) -> Optional[Profesor]:
        """Busca y retorna un profesor por su número de documento."""
        return self.obtener_por_id(documento)

    def listar_todos(self) -> List[Profesor]:
        """Retorna una lista con todos los profesores registrados."""
        return list(self.__profesores.values())

    def actualizar(self, entidad: Profesor) -> bool:
        """Actualiza un profesor existente identificado por su documento."""
        if not isinstance(entidad, Profesor):
            raise TypeError("La entidad debe ser una instancia de Profesor.")
        if entidad.documento not in self.__profesores:
            return False
        self.__profesores[entidad.documento] = entidad
        return True

    def eliminar(self, id_entidad: str) -> bool:
        """Elimina un profesor por su documento. Retorna True si se eliminó."""
        if not isinstance(id_entidad, str):
            raise TypeError("El documento debe ser una cadena de texto.")
        documento_limpio = id_entidad.strip()
        if documento_limpio in self.__profesores:
            del self.__profesores[documento_limpio]
            return True
        return False
