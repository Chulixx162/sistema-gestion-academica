from typing import Dict, List, Optional

from interfaces.repositorio_base import RepositorioBase
from models.aprendiz import Aprendiz


class AprendizRepositorio(RepositorioBase[Aprendiz]):
    """Repositorio temporal en memoria para gestionar aprendices por documento."""

    def __init__(self) -> None:
        self.__aprendices: Dict[str, Aprendiz] = {}

    def agregar(self, entidad: Aprendiz) -> None:
        """Agrega un nuevo aprendiz al repositorio usando su documento como clave."""
        if not isinstance(entidad, Aprendiz):
            raise TypeError("La entidad debe ser una instancia de Aprendiz.")
        if entidad.documento in self.__aprendices:
            raise ValueError(
                f"Ya existe un aprendiz registrado con el documento '{entidad.documento}'."
            )
        self.__aprendices[entidad.documento] = entidad

    def obtener_por_id(self, id_entidad: str) -> Optional[Aprendiz]:
        """Busca y retorna un aprendiz por su documento, o None si no existe."""
        if not isinstance(id_entidad, str):
            raise TypeError("El documento debe ser una cadena de texto.")
        return self.__aprendices.get(id_entidad.strip())

    def obtener_por_documento(self, documento: str) -> Optional[Aprendiz]:
        """Busca y retorna un aprendiz por su número de documento."""
        return self.obtener_por_id(documento)

    def listar_todos(self) -> List[Aprendiz]:
        """Retorna una lista con todos los aprendices registrados."""
        return list(self.__aprendices.values())

    def actualizar(self, entidad: Aprendiz) -> bool:
        """Actualiza un aprendiz existente identificado por su documento."""
        if not isinstance(entidad, Aprendiz):
            raise TypeError("La entidad debe ser una instancia de Aprendiz.")
        if entidad.documento not in self.__aprendices:
            return False
        self.__aprendices[entidad.documento] = entidad
        return True

    def eliminar(self, id_entidad: str) -> bool:
        """Elimina un aprendiz por su documento. Retorna True si se eliminó."""
        if not isinstance(id_entidad, str):
            raise TypeError("El documento debe ser una cadena de texto.")
        documento_limpio = id_entidad.strip()
        if documento_limpio in self.__aprendices:
            del self.__aprendices[documento_limpio]
            return True
        return False
